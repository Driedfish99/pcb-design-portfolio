"""Build from the bundled source snapshots with Python 3 and GNU Arm."""
import argparse, hashlib, os, pathlib, shutil, subprocess, struct

ROOT=pathlib.Path(__file__).resolve().parent
os.chdir(ROOT)
ap=argparse.ArgumentParser()
ap.add_argument('--bench',action='store_true',help='Example IDs for an isolated bench only')
ap.add_argument('--vid',type=lambda s:int(s,0))
ap.add_argument('--pid',type=lambda s:int(s,0))
ap.add_argument('--out',type=pathlib.Path,default=pathlib.Path('build'))
ap.add_argument('--tool-bin',type=pathlib.Path,help='Directory containing arm-none-eabi-gcc')
args=ap.parse_args()
if args.bench:
    if args.vid is not None or args.pid is not None: ap.error('Choose bench or your assigned USB ID pair.')
    vid,pid=0xcafe,0x4008
elif all(v and 0<v<65535 for v in (args.vid,args.pid)) and args.vid!=0xcafe:
    vid,pid=args.vid,args.pid
else:
    ap.error('Use --bench for isolated tests, or supply authorized --vid 0x.... --pid 0x....')
if args.tool_bin: os.environ['PATH']=str(args.tool_bin.resolve())+os.pathsep+os.environ['PATH']
def run(tool,*argv):
    cmd=shutil.which('arm-none-eabi-'+tool)
    if not cmd: raise SystemExit('Install GNU Arm Embedded toolchain and add bin to PATH')
    subprocess.run([cmd,*map(str,argv)],check=True)
out=args.out
out.mkdir(exist_ok=True,parents=True)
name='Grid16-bench-UNTESTED' if args.bench else 'Grid16-custom-UNTESTED'
fp=out/name
usb='vendor/tiny/src/'
flags=['-mcpu=cortex-m0','-mthumb','-Os','-ffunction-sections','-fdata-sections','-fno-common','-ffreestanding',
       '-std=gnu11','-Wall','-Wextra','-DSTM32F042x6','-Isrc','-I'+usb,
       '-Ivendor/device/Include','-Ivendor/core/CMSIS/Core/Include',
       '-DGRID_USB_VID='+str(vid),'-DGRID_USB_PID='+str(pid)]
if args.bench: flags.append('-DGRID_BENCH')
src=['src/'+n+'.c' for n in ('startup','main','matrix','usb','memory')]
src.extend(usb+n+'.c' for n in ['tusb','common/tusb_fifo','device/usbd','device/usbd_control',
           'class/midi/midi_device','portable/st/stm32_fsdev/dcd_stm32_fsdev'])
run('gcc',*flags,*src,'-nostartfiles','-nostdlib','-Tstm32f042k6.ld','-Wl,--gc-sections',
    '-Wl,-Map='+str(fp)+'.map','-lgcc','-o',fp.with_suffix('.elf'))
run('size',fp.with_suffix('.elf'))
run('objcopy','-O','binary',fp.with_suffix('.elf'),fp.with_suffix('.bin'))
buf=fp.with_suffix('.bin').read_bytes()
vec=struct.unpack_from('<48I',buf)
assert vec[0]==0x20001800 and len(buf)<=32768
assert all(0x080000c0<v<0x08000000+len(buf) and v&1 for v in [vec[1],vec[15],vec[47]])
assert len({vec[1],vec[3],vec[15],vec[47]})==4
assert struct.pack('<HHH',vid,pid,0x0200) in buf
print('Image, vectors, USB IDs checked:',len(buf),'bytes, SHA256',hashlib.sha256(buf).hexdigest())
