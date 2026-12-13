#pragma once
#include <stdint.h>
#include <stdbool.h>

enum { NOTE_BASE=36, KEY_COUNT=16, DEBOUNCE_SAMPLES=6, LED_PWM=1024 };
typedef struct {
    uint8_t elapsed[KEY_COUNT];
    uint16_t stable, sent, feedback;
} Matrix;
void sample_keys(Matrix *m, uint16_t active_low);
void feedback_packet(Matrix *m, const uint8_t packet[4]);
bool next_packet(const Matrix *m, uint8_t packet[4]);
void transmitted(Matrix *m, const uint8_t packet[4]);
void pwm_payload(uint8_t data[4], bool on);
