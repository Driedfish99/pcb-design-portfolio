# Grid16 Rev B | USB MIDI firmware

**Prototype for bench evaluation.** Compiled for the STM32F042K6T6 in LQFP32. The ARM code passed the software checks below. USB enumeration, switch operation, LED brightness and electrical behavior still need a physical board. The earlier Rev A I²C panel has no USB MCU and cannot run this firmware.

## What to expect

The controller sends USB MIDI 1.0 notes when you press and release keys. The computer decides which LEDs stay lit. The supplied [feedback utility](host/feedback.py) demonstrates that round trip using a software mute state. The utility does not process audio. For actual channel muting, configure the mixer's MIDI input mapping and output feedback, or connect an appropriate DAW control script.

| Signal | Behavior |
| --- | --- |
| Keys 01–04 | MIDI notes 36–39 |
| Keys 05–08 | MIDI notes 40–43 |
| Keys 09–12 | MIDI notes 44–47 |
| Keys 13–16 | MIDI notes 48–51 |
| Controller → computer | Cable 0, channel 1. Note On velocity 127 on press, Note Off on release. Six consecutive samples debounce each edge. |
| Computer → controller | Note On velocity 1–127 lights the corresponding LED at 25% PWM. Note Off or Note On with zero velocity clears it. Other channels and notes are ignored. |
| Disconnect, suspend or reset | Feedback state clears. Disconnecting bus power also shuts off the panel. The host should resend its state after resume. |

For example, press key 07 to send note 42. A host command of `90 2A 7F` turns its LED on. The release message from the panel does not extinguish the lamp. The host sends `80 2A 00` to clear it. These are three-byte MIDI messages. USB packets prepend a code index byte.

## Try the host feedback demo

Run these from the Firmware directory. The first check uses the Python standard library and does not touch any ports.

```sh
python host/feedback.py --self-test
```

For a programmed board, use a USB-C data cable and an isolated Python 3.12 environment. Close the DAW first to avoid competing for the same MIDI port.

```sh
python -m pip install -r host/requirements.txt
python host/feedback.py --list
python host/feedback.py --run
```

The utility selects a single input and output containing “Grid16”. If names differ or several units are connected, add `--input "exact input name" --output "exact output name"` to the last command. When started, it clears all LEDs. Press key 07 twice and expect MUTED then OPEN in the terminal, with its green lamp following the software state. Ctrl+C clears the LEDs and exits. The demo refreshes all 16 states every two seconds. After reconnecting a cable, restart the utility.

## Build and verify

The source snapshots required for compilation are in [vendor](vendor). Put [xPack Arm GCC 13.3.1-1.1](https://github.com/xpack-dev-tools/arm-none-eabi-gcc-xpack/releases/tag/v13.3.1-1.1) on PATH. Python 3 drives the compiler, linker, size report and binary checks.

```sh
python build.py --bench
python -m pip install unicorn==2.1.4
python verify.py
```

The first command can also take `--tool-bin "path/to/bin"`. Verification uses `arm-none-eabi-nm` from PATH. Output goes to `build/`. The bundled [bench image](bench/Grid16-bench-UNTESTED.bin) uses the TinyUSB example identifiers `CAFE:4008` and the product name **Grid16 MIDI Bench**. Use it only in an isolated development setup. These IDs are not assigned to this product. For distribution, obtain authorization for a VID/PID pair and rebuild with `python build.py --vid YOUR_VID --pid YOUR_PID` using decimal or 0x-prefixed numbers. Never ship the bench image.

| Check | Result for the included image |
| --- | --- |
| Linked image | 10,232 bytes of 32 KiB flash. Static data plus BSS uses 1,176 bytes of 6 KiB RAM. Stack usage has not been measured. |
| Two separate builds | Identical SHA-256 digest, recorded below |
| Reset and interrupt vectors | Stack pointer, reset, SysTick and USB vector addresses checked |
| Emulated ARM functions | USB device and string descriptors, 64-byte MIDI endpoints, 16 key assignments, debounce, chords, queue retry, independent feedback, invalid input and PWM byte values passed |
| Emulated ARM application | A mock USB and I²C loop ran from the reset vector through key 07, host feedback and disconnect blanking |
| Host code | Sixteen software latches and duplicate suppression passed. Mocked Mido events for key 07 returned the expected messages. |

```text
a6f652475427365417717e54cd1be13c90b8fc63c5719cb9b528884abcb87362  Grid16-bench-UNTESTED.bin
```

## Board assumptions and first bring-up

1. Use the Rev B schematic to check rail isolation, 3.3 V regulation and the connector pinout before programming. Use a current-limited setup for initial power. SWD uses TP1 for voltage reference only, TP2 ground, TP3 SWDIO, TP4 SWCLK and TP5 reset. Leave BOOT0 low. Avoid feeding the target from two supplies.
2. On an unprogrammed prototype, write the bench binary with an SWD probe to internal flash at `0x08000000` and verify the contents. Programming replaces the existing application. Keep a backup if one is present.
3. Connect the USB device to a computer and check that it enumerates with MIDI IN and OUT. Check both USB-C plug orientations. The descriptor declares a 100 mA bus-power budget. Measure actual operating, startup and suspend current. The prototype clears lamps on suspend but does not enter a validated low-power USB suspend mode.
4. Inspect I²C traffic and verify external pull-ups. PB6 and PB7 use AF1 at a nominal 100 kHz, with PB5 reserved for IRQ. The firmware polls the TCA9535 at 0x20. Inputs are active low. The PCA9685 at 0x40 uses non-inverted, push-pull outputs, auto-increment enabled and ALLCALL disabled. Verify LED polarity, fitted resistors, peak current and brightness on the assembly.
5. Run the host demo across all 16 keys, then test simultaneous presses, unplug, suspend and resume. If communication fails, check the pull-ups, SCL waveform and 7-bit addresses. The controller retries failed transfers by reinitializing the panel. A physically stuck bus may need a power cycle.

The MCU derives its system and USB clock from HSI48 and trims against USB start-of-frame through CRS. PA11 and PA12 are the dedicated D− and D+ pins on LQFP32. No remap is used. PA13 and PA14 stay available for SWD.

## Technical references

- [STM32F042x4/x6 pinout and electrical data](https://www.st.com/resource/en/datasheet/stm32f042k6.pdf) and [RM0091 register descriptions](https://www.st.com/web/en/resource/technical/document/reference_manual/DM00031936.pdf)
- [TCA9535 register map](https://www.ti.com/lit/ds/symlink/tca9535.pdf) and [PCA9685 mode and PWM registers](https://www.nxp.com/docs/en/data-sheet/PCA9685.pdf)
- [USB MIDI Devices 1.0 packet format and descriptors](https://www.usb.org/sites/default/files/midi10.pdf)
- [Dependencies and licenses](NOTICE.md)
