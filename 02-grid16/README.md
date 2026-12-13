# Grid16 · Illuminated keypad

![Grid16 rendered assembly](preview.png)

**Product concept** — A physical control panel for a desktop audio mixer. Each of the 16 keys could toggle a channel mute while the adjacent LED shows its state. A host would interpret button events and control the mixer. Audio signals stay off this panel.

This 100 × 84 mm board has 16 separate switch inputs and 16 independent indicator outputs. A TCA9535 reads the switches at 0x20. A PCA9685 at 0x40 controls LED brightness. Its default group address is 0x70. The board has 88 fitted positions, including 86 surface-mount parts.

- J1 accepts 3.3 V from the host, plus GND, SDA and SCL. The host supplies the pull-ups. J2 exposes an optional interrupt and ground.
- Key N maps to input bit N−1 and PWM channel N−1. The intended host configuration uses input mode, software debounce and active-high push-pull LED outputs.
- Select the final switches and LEDs, verify polarity and brightness, and evaluate ESD protection and interference during prototype testing.

[Editable board](Grid16.kicad_pcb) · [Schematic](Exports/Grid16-Schematic.pdf) · [Draft manufacturing data](Exports/) · [Routing study](../03-routing/)
