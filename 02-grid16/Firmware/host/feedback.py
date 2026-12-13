"""Bench MIDI loop with host-owned mute states. No audio processing."""
import argparse
import time

class Host:
    def __init__(self):
        self.muted=set()
        self.down=set()

    def event(self, status, note, velocity):
        """Return a MIDI feedback packet or None. Zero-based channel 0 = channel 1."""
        if status not in (0x80,0x90) or not 36<=note<=51 or not 0<=velocity<=127:
            return None
        if status==0x80 or velocity==0:
            self.down.discard(note)
            return None
        if note in self.down:
            return None
        self.down.add(note)
        self.muted.symmetric_difference_update({note})
        return self.report(note)

    def report(self,note):
        return [0x90,note,127] if note in self.muted else [0x80,note,0]

def test():
    h=Host()
    for note in range(36,52):
        assert h.event(0x90,note,127)==[0x90,note,127]
        assert h.event(0x90,note,127) is None
        assert h.event(0x80,note,1) is None
    assert len(h.muted)==16
    for note in range(36,52):
        assert h.event(0x90,note,64)==[0x80,note,0]
        assert h.event(0x90,note,0) is None
    assert not h.down and not h.muted
    for bad in [(0x91,42,127),(0x90,35,127),(0x90,52,127),(0xb0,42,64)]:
        assert h.event(*bad) is None
    print('PASS: 16 host latches, release filtering and duplicate suppression. MIDI ports were not opened.')

def drive(mido, source, destination):
    host=Host()
    def send(data):destination.send(mido.Message.from_bytes(data))
    def sync():
        for note in range(36,52):
            send(host.report(note))
    print('Grid16 feedback test. Press a key twice to toggle its LED. Ctrl+C clears the panel.')
    try:
        sync()
        next_sync=time.monotonic()+2
        while True:
            for msg in source.iter_pending():
                if msg.type not in ('note_on','note_off'):continue
                reply=host.event(*msg.bytes())
                if reply is not None:
                    send(reply)
                    print('Key %02d   Note %02d   %s' % (reply[1]-35,reply[1],'MUTED' if reply[2] else 'OPEN'),flush=True)
            # Restore the host state if USB resumes after a short suspension.
            if time.monotonic()>=next_sync:
                sync()
                next_sync=time.monotonic()+2
            time.sleep(0.002)
    except KeyboardInterrupt:
        print('Stopping')
    finally:
        host.muted.clear()
        sync()

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    group=ap.add_mutually_exclusive_group(required=True)
    group.add_argument('--self-test',action='store_true',help='No hardware or dependencies needed')
    group.add_argument('--list',action='store_true',help='List MIDI ports and exit')
    group.add_argument('--run',action='store_true',help='Drive the selected Grid16 LEDs')
    ap.add_argument('--input',help='Exact input port from --list')
    ap.add_argument('--output',help='Exact output port from --list')
    args=ap.parse_args()
    if args.self_test:
        test()
        return
    try:
        import mido
        import rtmidi
    except ImportError:
        ap.error('Install host/requirements.txt in your Python environment')
    mido.set_backend('mido.backends.rtmidi')
    ins,outs=mido.get_input_names(),mido.get_output_names()
    if args.list:
        print('INPUT',*ins,sep='\n  ')
        print('OUTPUT',*outs,sep='\n  ')
        return
    def select(names,explicit,kind):
        matches=[n for n in names if (n==explicit if explicit else 'grid16' in n.lower())]
        if len(matches)!=1:ap.error('Need one matching '+kind+' port. Use --list then --'+kind+' with its exact name.')
        return matches[0]
    source=select(ins,args.input,'input')
    target=select(outs,args.output,'output')
    with mido.open_output(target) as out,mido.open_input(source) as inp:
        drive(mido,inp,out)

if __name__=='__main__':
    main()
