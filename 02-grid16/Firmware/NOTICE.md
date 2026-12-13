# Firmware source snapshots and notices

This directory bundles selected source files and headers from the following projects. Their original notices and per-file license terms remain in place. Keep these notices with the firmware.

| Dependency | Included material | Notice |
| --- | --- | --- |
| [TinyUSB 0.18.0](https://github.com/hathach/tinyusb/tree/0.18.0) | Device stack, common utilities, MIDI class and STM32 FSDEV driver | [MIT license](vendor/tiny/LICENSE) and file-specific notices including [fsdev_stm32.h](vendor/tiny/src/portable/st/stm32_fsdev/fsdev_stm32.h) |
| [STMicroelectronics CMSIS Device F0 v2.3.7](https://github.com/STMicroelectronics/cmsis-device-f0/tree/v2.3.7) | STM32F0 device headers | [Apache 2.0](vendor/device/LICENSE.md) |
| [Arm CMSIS 6 v6.1.0](https://github.com/ARM-software/CMSIS_6/tree/v6.1.0) | Cortex-M0 and GCC headers | [Apache 2.0](vendor/core/LICENSE) |
| [GNU Arm GCC 13.3.1](https://github.com/xpack-dev-tools/arm-none-eabi-gcc-xpack/releases/tag/v13.3.1-1.1) | The binary links compiler runtime helpers from libgcc. The toolchain itself is installed separately. | [GPLv3](vendor/gcc/COPYING3) with [GCC Runtime Library Exception](vendor/gcc/COPYING.RUNTIME) |

The bench descriptor uses the same example IDs as [TinyUSB's MIDI device example](https://github.com/hathach/tinyusb/blob/0.18.0/examples/device/midi_test/src/usb_descriptors.c). No USB identifier allocation is included.

The Python host demo uses separately installed [Mido](https://github.com/mido/mido) and [python-rtmidi](https://github.com/SpotlightKid/python-rtmidi). The optional emulator test uses [Unicorn](https://github.com/unicorn-engine/unicorn). They are not part of the MCU image.

## Archive SHA-256 checksums

```text
2a0b7229b0b7e9e67663c92df4579158f3a6386818bd16708a0cecfd8596644f  tinyusb-0.18.0.zip
82104982c0536c14b2af3e334a12755aeecc35d55c30087c07044beb2785ce0c  cmsis-device-f0-2.3.7.zip
d3c2efc817da176d917437288b967f67815de15eca7644b4d9bb4d234ed4a208  CMSIS_6-6.1.0.zip
49cda1bf01215f3df0613972d21f9fec3eb79dca82506365e7da2ff74b921733  xpack-arm-none-eabi-gcc-13.3.1-1.1-win32-x64.zip
```
