"""Run selected compiled Cortex-M0 routines and inspect the descriptor bytes.
Requires arm-none-eabi-nm on PATH and the Python package unicorn==2.1.4.
Run build.py --bench first. No device is flashed or accessed.
"""
import sys, subprocess, struct, pathlib
import unicorn
from unicorn.arm_const import UC_ARM_REG_R0, UC_ARM_REG_R1, UC_ARM_REG_R2, UC_ARM_REG_LR, UC_ARM_REG_SP, UC_ARM_REG_PC

folder=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else pathlib.Path(__file__).parent/'build'
stem=folder/'Grid16-bench-UNTESTED'
symbols={}
for line in subprocess.check_output(['arm-none-eabi-nm',str(stem)+'.elf'],text=True).splitlines():
    args=line.split()
    if len(args)==3: symbols[args[2]]=int(args[0],16)

arm=unicorn.Uc(unicorn.UC_ARCH_ARM,unicorn.UC_MODE_MCLASS | unicorn.UC_MODE_THUMB)
rom,ram=0x08000000,0x20000000
arm.mem_map(rom,32768)
arm.mem_map(ram,8192)
arm.mem_write(rom,stem.with_suffix('.bin').read_bytes())
arm.mem_write(ram,bytes(arm.mem_read(symbols['_sidata'],symbols['_edata']-symbols['_sdata'])))
arm.mem_map(0x1ffff000,4096)
arm.mem_write(0x1ffff7ac,struct.pack('<III',0xabcd1234,0x12345678,0xef012345))
state=ram+0x800
buf=ram+0x880
def call(symbol,*args):
    for reg,arg in zip([UC_ARM_REG_R0,UC_ARM_REG_R1,UC_ARM_REG_R2],args):arm.reg_write(reg,arg)
    arm.reg_write(UC_ARM_REG_SP,ram+6144)
    arm.reg_write(UC_ARM_REG_LR,rom+0x7f01)
    arm.emu_start(symbols[symbol]|1,rom+0x7f00,count=50000)
    assert arm.reg_read(UC_ARM_REG_PC)==rom+0x7f00
    return arm.reg_read(UC_ARM_REG_R0)
def four():return bytes(arm.mem_read(buf,4))
def led_mask():return int.from_bytes(arm.mem_read(state+20,2),'little')
def send(*p):arm.mem_write(buf,bytes(p));call('feedback_packet',state,buf)
def scan(raw,n=1):
    for _ in range(n):call('sample_keys',state,raw)
def expect_event(i,on):
    assert call('next_packet',state,buf)==1
    assert four()==bytes([9,144,36+i,127] if on else [8,128,36+i,0])
    # No commit simulates a full transport TX buffer.
    expected=four()
    assert call('next_packet',state,buf)==1 and four()==expected
    call('transmitted',state,buf)

device=bytes(arm.mem_read(call('tud_descriptor_device_cb'),18))
assert device[:2]==bytes([18,1]) and device[7]==64 and device[8:12]==bytes.fromhex('feca0840')
assert call('tud_descriptor_configuration_cb',1)==0
p=call('tud_descriptor_configuration_cb',0)
length=int.from_bytes(arm.mem_read(p+2,2),'little')
config=bytes(arm.mem_read(p,length))
assert config[4]==2 and config[8]==50
elements=[]
while config:
    n=config[0]
    assert 2<=n<=len(config)
    elements.append(config[:n])
    config=config[n:]
assert [(e[5],e[6]) for e in elements if e[1]==4]==[(1,1),(1,3)]
assert sorted((e[2],e[3],e[4]) for e in elements if e[1]==5)==[(1,2,64),(129,2,64)]
for i,value in [(1,'Grid16'),(2,'Grid16 MIDI Bench'),(3,'ABCD123412345678EF012345')]:
    p=call('tud_descriptor_string_cb',i,0x409)
    assert arm.mem_read(p+2,arm.mem_read(p,1)[0]-2).decode('utf-16-le')==value
print('PASS: USB device, strings, serial, AudioControl, MIDIStreaming, 64-byte bulk IN + OUT')
for i in range(16):
    down=0xffff^(1<<i)
    scan(down,5);scan(0xffff);scan(down,5)
    assert call('next_packet',state,buf)==0
    scan(down)
    expect_event(i,True)
    scan(down,16)
    assert call('next_packet',state,buf)==0 and led_mask()==0
    scan(0xffff,6)
    expect_event(i,False)
    assert led_mask()==0
scan(0,6)
for i in range(16):expect_event(i,True)
scan(0xffff,6)
for i in range(16):expect_event(i,False)
print('PASS: 16 key assignments, debounce, release, no retrigger, simultaneous keys, TX retry, no local echo')
for i in range(16):
    send(9,144,36+i,1)
    assert led_mask()==1<<i
    send(9,144,36+i,0)
    assert led_mask()==0
    send(9,144,36+i,127)
    send(8,128,36+i,63)
    assert led_mask()==0
for p in [(9,145,36,1),(0x19,144,36,1),(8,144,36,1),(9,144,35,1),(9,144,52,1),(9,144,36,130)]:
    send(*p)
    assert led_mask()==0
for i in range(16):send(9,144,36+i,127)
assert led_mask()==0xffff
send(8,128,42,0)
assert led_mask()==0xffbf
call('pwm_payload',buf,1)
assert four()==bytes([0,0,0,4])
call('pwm_payload',buf,0)
assert four()==bytes([0,0,0,16])
print('PASS: all 16 feedback bits, Note Off and zero velocity, filter invalid input, 25% PWM and full-off')

# Execute the actual linked reset vector and application loop, replacing the
# USB transport and I2C transactions at their call boundaries. We emulate
# ready bits and milliseconds, not the PHY, physical bus or clock timing.
from unicorn.arm_const import UC_ARM_REG_R3
arm.mem_map(0x40000000,0x30000)
arm.mem_map(0x48000000,0x2000)
arm.mem_map(0xe000e000,0x1000)
def word(a):return int.from_bytes(arm.mem_read(a,4),'little')
def wr(a,v):arm.mem_write(a,v.to_bytes(4,'little'))
def before_read(machine,access,a,size,value,user):
    if a==symbols['ms']:wr(a,word(a)+1)
    elif a==0x40021034:wr(a,word(a)|(1<<17))
    elif a==0x40021004:wr(a,word(a)|12)
for a in [symbols['ms'],0x40021034,0x40021004]:
    arm.hook_add(unicorn.UC_HOOK_MEM_READ,before_read,begin=a,end=a+3)
frame=0
events=[]
writes=[]
received=set()
def mock(machine,address,size,name):
    global frame
    a,b,c,d=[arm.reg_read(r) for r in [UC_ARM_REG_R0,UC_ARM_REG_R1,UC_ARM_REG_R2,UC_ARM_REG_R3]]
    result=1
    if name=='tud_task_ext':
        frame+=1
        if frame==30:arm.emu_stop()
    if name=='tud_mounted':result=int(frame<27)
    if name=='tud_suspended':result=0
    if name=='tud_midi_n_packet_write':events.append((frame,bytes(arm.mem_read(b,4))))
    if name=='tud_midi_n_packet_read':
        result=0
        if frame in (11,19,23) and frame not in received:
            received.add(frame)
            arm.mem_write(b,bytes([9,144,42,0 if frame==19 else 110]))
            result=1
    if name=='transfer':
        if word(arm.reg_read(UC_ARM_REG_SP)) & 255:
            assert (a,b,d)==(0x20,0,2)
            arm.mem_write(c,(0xffbf if 3<=frame<12 else 0xffff).to_bytes(2,'little'))
        else:writes.append((frame,a,b,bytes(arm.mem_read(c,d))))
    arm.reg_write(UC_ARM_REG_R0,result)
    arm.reg_write(UC_ARM_REG_PC,arm.reg_read(UC_ARM_REG_LR))
for name in ['tusb_rhport_init','transfer','tud_mounted','tud_suspended','tud_midi_n_mounted',
             'tud_task_ext','tud_midi_n_packet_read','tud_midi_n_packet_write']:
    arm.hook_add(unicorn.UC_HOOK_CODE,mock,name,begin=symbols[name],end=symbols[name])
arm.reg_write(UC_ARM_REG_SP,word(rom))
arm.emu_start(word(rom+4),rom+0x7f00,count=500000)
assert frame==30
assert word(0x48000424) == 0 # PB6/PB7 use AFRL
assert word(0x48000420)>>24==0x11 and word(0x48000404)&0xc0==0xc0
assert word(0x40005410)==0x50922526
assert word(0x40006c04)==(2<<28)|(34<<16)|47999
assert events==[(9,bytes.fromhex('09902a7f')),(18,bytes.fromhex('08802a00'))],events
off=bytes.fromhex('00000010')
on=bytes.fromhex('00000004')
assert writes==[(1,64,0,b'\x20'),(1,64,1,b'\x04'),(1,64,250,off),
               (1,32,6,b'\xff\xff'),(1,32,4,b'\0\0'),
               (11,64,30,on),(19,64,30,off),(23,64,30,on),(27,64,250,off)],writes
print('PASS: reset, pin and timing registers, panel setup, key 07, host feedback only, disconnect blanking with USB/I2C mocks')
print('No hardware, USB host, physical I2C bus, oscillator or analog performance was tested.')
