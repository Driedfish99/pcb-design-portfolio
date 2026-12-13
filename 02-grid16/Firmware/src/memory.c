// Freestanding byte copies also work on unaligned USB buffers on Cortex-M0.
#include <stddef.h>
void *memcpy(void *restrict dst, const void *restrict src, size_t n) {
    unsigned char *d=dst;
    const unsigned char *s=src;
    while (n--) *d++=*s++;
    return dst;
}
void *memset(void *dst, int value, size_t n) {
    unsigned char *d=dst;
    while (n--) *d++=(unsigned char)value;
    return dst;
}
