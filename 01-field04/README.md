# Field04 · Four-channel sensor logger

![Field04 rendered assembly](preview.png)

**Product concept** — A USB-powered bench instrument that could log four analog sensors, for example four light sensors in an electronics teaching kit. The host firmware would select the channel, sample it and record readings or calibration values.

A Pico H carrier holds an ADS1115, a 24LC64 EEPROM, two local keys, status LEDs and an I²C panel connector. The RP2040 sits on the Pico module. The 83 × 62 mm carrier has 34 fitted positions, including 27 surface-mount parts. The four ADC input traces remain on the front copper with no vias.

- J1–J4 each have a signal input and a shared ground. Only consider low-impedance signals from 0 to 3.0 V while the board is powered. The four 1 kΩ / 100 nF filters have a nominal time constant of 100 µs.
- USB on the Pico is the only intended supply. J5 supplies the panel. J6 exposes 3.3 V TX, RX and GND. The host has 3.3 kΩ I²C pull-ups.
- Check input protection before connecting real sensors. There are no clamps or isolation. Never drive the analog inputs when unpowered. Verify the USB plug, J4 spacing and H4 mounting hardware before fabrication.

[Editable board](Field04.kicad_pcb) · [Schematic](Exports/Field04-Schematic.pdf) · [Draft manufacturing data](Exports/) · [Portfolio](../)
