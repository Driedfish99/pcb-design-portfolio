#include "stm32f0xx.h"
#include "tusb.h"
#include "matrix.h"

enum { TCA=0x20, PCA=0x40 };
static volatile uint32_t ms;
static bool session_end, blank;
static Matrix panel;

void SysTick_Handler(void) { ++ms; }
uint32_t tusb_time_millis_api(void) { return ms; }
void USB_IRQHandler(void) { tud_int_handler(0); }
void tud_umount_cb(void) { session_end=true; }
void tud_suspend_cb(bool remote_wakeup) { (void)remote_wakeup; blank=true; }

static void hardware(void) {
    // Cold start on HSI. Switch to HSI48 with one flash wait state.
    FLASH->ACR=FLASH_ACR_PRFTBE | FLASH_ACR_LATENCY;
    RCC->CR2 |= RCC_CR2_HSI48ON;
    while (!(RCC->CR2 & RCC_CR2_HSI48RDY)) {}
    RCC->CFGR = RCC_CFGR_SW_HSI48;
    while ((RCC->CFGR & RCC_CFGR_SWS) != RCC_CFGR_SWS_HSI48) {}
    RCC->CFGR3=(RCC->CFGR3 & ~RCC_CFGR3_USBSW) | RCC_CFGR3_I2C1SW_SYSCLK;
    RCC->AHBENR |= RCC_AHBENR_GPIOAEN | RCC_AHBENR_GPIOBEN;
    RCC->APB1ENR |= RCC_APB1ENR_CRSEN | RCC_APB1ENR_USBEN | RCC_APB1ENR_I2C1EN;
    (void)RCC->APB1ENR;
    // USB SOF every millisecond, 48 MHz reference, factory trim on startup.
    CRS->CFGR=CRS_CFGR_SYNCSRC_1 | (34u<<CRS_CFGR_FELIM_Pos) | 47999u;
    CRS->CR |= CRS_CR_AUTOTRIMEN | CRS_CR_CEN;
    SysTick_Config(48000);
    NVIC_SetPriority(USB_IRQn,1);
    // PA11/12 use dedicated USB on LQFP32. Keep PA13/14 for SWD.
    GPIOA->MODER &= ~(15u<<22);
    GPIOA->PUPDR &= ~(15u<<22);
    // PB6=SCL and PB7=SDA, AF1, open-drain. External pull-ups to 3V3.
    GPIOB->OTYPER |= (3u<<6);
    GPIOB->AFR[0]=(GPIOB->AFR[0]&0x00ffffffu)|0x11000000u;
    GPIOB->PUPDR &= ~(15u<<12);
    GPIOB->MODER=(GPIOB->MODER&~(15u<<12)) | (10u<<12);
}
static void bus_init(void) {
    RCC->APB1RSTR |= RCC_APB1RSTR_I2C1RST;
    RCC->APB1RSTR &= ~RCC_APB1RSTR_I2C1RST;
    // 48 MHz SYSCLK, 125 ns prescaled. Verify SCL rise time on fitted board.
    I2C1->TIMINGR=0x50922526;
    I2C1->CR1=I2C_CR1_PE;
}
static bool wait_bus(uint32_t mask, bool set) {
    uint32_t start=ms;
    for (;;) {
        uint32_t s=I2C1->ISR;
        if ((s & (I2C_ISR_NACKF|I2C_ISR_BERR|I2C_ISR_ARLO|I2C_ISR_OVR)) ||
            (uint32_t)(ms-start)>=3) return false;
        if (!!(s&mask)==set) return true;
    }
}
static bool transfer(uint8_t addr, uint8_t reg, uint8_t *p, unsigned n, bool read) {
    if (!wait_bus(I2C_ISR_BUSY,false)) return false;
    I2C1->CR2=(addr<<1) | I2C_CR2_START |
        (read ? (1u<<16) : ((n+1u)<<16)|I2C_CR2_AUTOEND);
    if (!wait_bus(I2C_ISR_TXIS,true)) return false;
    I2C1->TXDR=reg;
    if (read) {
        if (!wait_bus(I2C_ISR_TC,true)) return false;
        I2C1->CR2=(addr<<1) | I2C_CR2_START | I2C_CR2_RD_WRN |
                  (n<<16) | I2C_CR2_AUTOEND;
    }
    for (unsigned i=0;i<n;++i) {
        if (!wait_bus(read?I2C_ISR_RXNE:I2C_ISR_TXIS,true)) return false;
        if (read) p[i]=I2C1->RXDR;
        else I2C1->TXDR=p[i];
    }
    if (!wait_bus(I2C_ISR_STOPF,true)) return false;
    I2C1->ICR=I2C_ICR_STOPCF;
    return true;
}
static bool all_off(void) {
    uint8_t v[4];
    pwm_payload(v,false);
    return transfer(PCA,0xfa,v,4,false);
}
static bool panel_init(void) {
    bus_init();
    uint8_t mode[]={0x20,0x04}; // AI=1, SLEEP=0, ALLCALL=0, non-inverted push-pull
    uint8_t input[]={0xff,0xff}, polarity[]={0,0};
    if (!transfer(PCA,0x00,mode,1,false) || !transfer(PCA,0x01,mode+1,1,false)) return false;
    uint32_t start=ms;
    while((uint32_t)(ms-start)<2) {} // oscillator startup >500 us, no tick phase assumption
    return all_off() && transfer(TCA,6,input,2,false) && transfer(TCA,4,polarity,2,false);
}

int main(void) {
    hardware();
    if (!tusb_init()) for (;;) {}
    bool mounted=false,ok=false;
    uint32_t retry=0,last=0;
    uint16_t shown=0;
    for (;;) {
        tud_task();
        bool connected=tud_mounted();
        if ((mounted && !connected) || session_end || blank) {
            // Suspension preserves sent keys so releases during sleep are
            // reconciled when polling resumes. A new USB session starts fresh.
            if (!connected || session_end) panel=(Matrix){0};
            panel.feedback=0;
            if (ok) ok=all_off();
            shown=0;
            blank=false; session_end=false;
        }
        mounted=connected;
        bool online=tud_ready() && tud_midi_mounted();
        if (online) {
            uint8_t packet[4];
            for (int i=0;i<32 && tud_midi_packet_read(packet);++i) feedback_packet(&panel,packet);
            while (next_packet(&panel,packet) && tud_midi_packet_write(packet)) transmitted(&panel,packet);
        }
        if (!ok) {
            if ((int32_t)(ms-retry)<0) continue;
            ok=panel_init();
            retry=ms+50;
            shown=0;
            // Release notes on a scan fault, retaining host LED state to restore.
            if (!ok) {
                panel.stable=0;
                for(unsigned i=0;i<KEY_COUNT;++i) panel.elapsed[i]=0;
            }
            continue;
        }
        if (!online) continue;
        if (ms!=last) {
            uint8_t x[2];
            last=ms;
            ok=transfer(TCA,0,x,2,true);
            if (!ok) continue;
            sample_keys(&panel,x[0] | (x[1]<<8));
        }
        // Spread large LED updates over multiple passes to service USB between writes.
        if (shown!=panel.feedback) {
            unsigned i=0;
            while(!((shown^panel.feedback)&(1u<<i))) ++i;
            uint8_t data[4];
            pwm_payload(data,!!(panel.feedback & (1u<<i)));
            ok=transfer(PCA,6+4*i,data,4,false);
            if (ok) shown ^= 1u<<i;
        }
    }
}
