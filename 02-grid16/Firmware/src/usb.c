#include "stm32f0xx.h"
#include "tusb.h"

#if !defined(GRID_USB_VID) || !defined(GRID_USB_PID)
#error "Use build.py with --bench or --vid and --pid"
#endif

static const tusb_desc_device_t device={
    .bLength=sizeof(tusb_desc_device_t), .bDescriptorType=TUSB_DESC_DEVICE,
    .bcdUSB=0x0200, .bDeviceClass=0, .bMaxPacketSize0=64,
    .idVendor=GRID_USB_VID, .idProduct=GRID_USB_PID, .bcdDevice=0x0200,
    .iManufacturer=1, .iProduct=2, .iSerialNumber=3, .bNumConfigurations=1
};

static const uint8_t configuration[]={
    TUD_CONFIG_DESCRIPTOR(1, 2, 0, TUD_CONFIG_DESC_LEN+TUD_MIDI_DESC_LEN, 0, 100),
    TUD_MIDI_DESCRIPTOR(0, 0, 0x01, 0x81, 64)
};
uint8_t const *tud_descriptor_device_cb(void) { return (const uint8_t*)&device; }
uint8_t const *tud_descriptor_configuration_cb(uint8_t index) {
    return index==0 ? configuration : NULL;
}
uint16_t const *tud_descriptor_string_cb(uint8_t index, uint16_t lang) {
    (void)lang;
    static uint16_t result[32];
    unsigned count=0;
    if (!index) result[++count]=0x0409;
    else if (index==3) {
        volatile const uint32_t *uid=(volatile const uint32_t *)UID_BASE;
        for (int i=0;i<3;++i) {
            uint32_t word=uid[i];
            for(int j=28;j>=0;j-=4) result[++count]="0123456789ABCDEF"[(word>>j)&15];
        }
    } else if(index==1 || index==2) {
        const char *s=index==1 ? "Grid16" :
#ifdef GRID_BENCH
            "Grid16 MIDI Bench";
#else
            "Grid16 MIDI";
#endif
        while (*s && count<31) result[++count]=(uint8_t)*s++;
    } else return NULL;
    result[0]=(TUSB_DESC_STRING<<8)|(2*count+2);
    return result;
}
