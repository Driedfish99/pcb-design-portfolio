# Grid16 Rev B · USB MIDI controller

![Keycaps, faceplate, PCB and case](preview.png)

A 100 × 84 mm controller for a desktop mixer. The 16 switches sit on an 18 mm grid. Each switch has its own green indicator. A USB-C data cable plugs into the rear edge, parallel to the PCB. J1 carries power and MIDI data directly to the board.

[Interactive assembly](Preview/Grid16-USB-MIDI.html) · [Animation](Preview/Grid16-USB-MIDI.mp4) · [Firmware and test procedure](Firmware/) · [Routing detail](../03-routing/)

Download the HTML file and open it locally to inspect the assembly. The case, keys and animation illustrate the design intent. The PCB has not been assembled or connected to a computer.

## How a key controls the mixer

1. Press key 07. The input expander reads the switch and the STM32 sends MIDI note 42 on channel 1. Releasing the key sends Note Off.
2. The mixer interprets the press using a configured mapping, for example to mute a channel. Audio stays in the mixer.
3. The host sends note 42 back to light the green LED, or Note Off to clear it. Configure MIDI return messages or a control script for persistent feedback. The supplied demo simulates a mute state.

## Hardware

| Function | Design |
|---|---|
| Rear port | J1, HRO TYPE-C-31-M-12, two separate 5.1 kΩ CC pull-downs and USBLC6-2SC6 protection on the data pair |
| USB and power | STM32F042K6T6 with HSI48 and CRS, AP2112K 3.3 V regulator |
| Keys | TCA9535 at 0x20, active-low inputs, software debounce |
| Indicators | PCA9685 at 0x40, 16 green LEDs, 1 kΩ series resistors, 25% PWM when lit by the bench firmware |
| Service | TP1–TP6 in order are VTREF, GND, SWDIO, SWCLK, NRST and BOOT0. Leave access for a pogo fixture. |

## Connector orientation

| KiCad assembly | Rear view of J1 |
|---|---|
| ![J1 positioned near the rear left corner](Preview/PCB.png) | ![USB-C mouth faces away from the board](Preview/Rear-port.png) |

## Before prototyping

- Centre the rear cutout 14 mm from the left PCB edge in top view. The receptacle mouth projects about 0.65 mm beyond the board. Recess the enclosure for the cable grip and verify full insertion in both orientations. Check plunger travel, LED windows and mounting hardware with the chosen parts.
- Confirm the manufacturer's USB-C drawing, four plated shield slots, peg holes, assembly process and placement rotations. The project-local J1 footprint in Grid16.pretty is adapted from the [KiCad Connector_USB library](https://gitlab.com/kicad/libraries/kicad-footprints/-/tree/master/Connector_USB.pretty) under [CC BY-SA 4.0 with the KiCad exception](https://www.kicad.org/libraries/license/). Three silkscreen strokes were omitted for edge clearance. The copper and holes are unchanged. The included 3D representation of J1 is a visual approximation. Use the manufacturer's mechanical drawing for final dimensions.
- Select a high-efficiency green LED characterized at low current. With a 2.1 V forward drop, a 3.3 V output and 1 kΩ, ideal peak current is 1.2 mA before driver losses. Verify visibility through the selected light pipe at 25% duty.
- Check the stack-up, USB signal quality, ESD performance, inrush, power budget, suspend current and LED brightness on hardware. The included bench build uses demonstration USB identifiers. Obtain authorized identifiers before product distribution.

[Editable board](Grid16.kicad_pcb) · [Schematic](Exports/Grid16-Schematic.pdf) · [Draft manufacturing files](Exports/) · [Coordinates](data-notes.md) · [Portfolio](../)
