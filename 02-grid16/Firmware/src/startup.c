#include <stdint.h>
extern uint32_t _sidata, _sdata, _edata, _sbss, _ebss, _estack;
int main(void);
void SysTick_Handler(void);
void USB_IRQHandler(void);
static void trap(void) { for (;;) {} }

void Reset_Handler(void) {
    uint32_t *src=&_sidata;
    for (uint32_t *dst=&_sdata;dst<&_edata;) *dst++=*src++;
    for (uint32_t *dst=&_sbss;dst<&_ebss;) *dst++=0;
    main();
    trap();
}

typedef void (*vector)(void);
__attribute__((used,section(".isr_vector")))
const vector table[48]={
    [0]=(vector)&_estack, [1]=Reset_Handler, [2]=trap, [3]=trap,
    [11]=trap, [14]=trap, [15]=SysTick_Handler, [16 ... 46]=trap,
    [47]=USB_IRQHandler
};
