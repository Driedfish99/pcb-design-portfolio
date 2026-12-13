#include "matrix.h"

void sample_keys(Matrix *m, uint16_t active_low) {
    uint16_t changed = (~active_low ^ m->stable) & 0xffffu;
    for (unsigned i=0; i<KEY_COUNT; ++i) {
        if (!(changed & (1u<<i))) m->elapsed[i]=0;
        else if (++m->elapsed[i]>=DEBOUNCE_SAMPLES) {
            m->stable ^= (1u<<i);
            m->elapsed[i]=0;
        }
    }
}

// One USB-MIDI 1.0 event packet. Cable 0, channel 1, no local LED echo.
void feedback_packet(Matrix *m, const uint8_t p[4]) {
    if ((p[0]!=0x08 || p[1]!=0x80) && (p[0]!=0x09 || p[1]!=0x90)) return;
    if (p[2]<NOTE_BASE || p[2]>=NOTE_BASE+KEY_COUNT || p[3]>127) return;
    uint16_t bit=1u<<(p[2]-NOTE_BASE);
    if (p[1]==0x90 && p[3]) m->feedback |= bit;
    else m->feedback &= ~bit;
}

// Only mark a change sent after TinyUSB accepts it. If backlogged, reconcile
// against the present key state so a failed enqueue cannot leave a stuck note.
bool next_packet(const Matrix *m, uint8_t p[4]) {
    uint16_t pending=m->stable ^ m->sent;
    if (!pending) return false;
    unsigned i=0;
    while (!(pending & (1u<<i))) ++i;
    bool on=(m->stable & (1u<<i)) != 0;
    p[0]=on ? 0x09 : 0x08;
    p[1]=on ? 0x90 : 0x80;
    p[2]=NOTE_BASE+i;
    p[3]=on ? 127 : 0;
    return true;
}
void transmitted(Matrix *m,const uint8_t p[4]) {
    uint16_t bit=1u<<(p[2]-NOTE_BASE);
    if (p[1]==0x90) m->sent|=bit;
    else m->sent&=~bit;
}

void pwm_payload(uint8_t data[4], bool on) {
    data[0]=0; data[1]=0;           // ON counter at zero
    data[2]=on ? (LED_PWM & 255u) : 0;
    data[3]=on ? LED_PWM>>8 : 0x10; // OFF counter, or full-off override
}
