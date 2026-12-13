# Field04 Rev A · Access and enclosure review

**Scope.** This is a CAD review of the 83 × 62 mm bench acquisition board. Dimensions are nominal, measured from the KiCad assembly with a directly soldered Pico H. No enclosure, cable fit or assembled unit has been tested. Coordinates are in millimetres from the upper-left board corner in top view. X increases rightward, Y toward the terminal blocks. Heights are above the PCB top face.

| User action | Measured geometry and design guidance |
| --- | --- |
| Connect USB power and data | The Pico H Micro‑USB receptacle faces the rear edge, centred at X 25.79 and height 4.77. Its face sits 0.63 inside the board edge. Recess the enclosure wall to clear the cable's moulded grip and check full insertion with the intended cable. Adding module sockets changes the port height. |
| Connect four signals | The front faces of J1–J4 span X 38.44–75.31 and sit 1.40 behind the front board edge. Leave a continuous front wire opening and vertical screwdriver access to all eight screws. The terminal bodies reach 8.50 high. Repeat the IN0–IN3 and G markings on any cover. |
| Secure the PCB | The nearest J4 wall is 3.69 from the H4 mounting centre. A centred 6 mm washer leaves 0.69 nominal clearance. An 8 mm washer interferes. Use insulated M2.5 hardware and check the actual head and driver. Pico H tails extend about 4.75 below the PCB underside. Allow at least 6 mm of clear space underneath and check solder joints. |
| Operate and read the panel | MODE and MARK are at X 8, Y 29.5 and 43.5. Their modelled stems reach 4.30 high. Use guided plungers without preload. OK, REC and PWR are at X 73.7, Y 14, 19 and 24. Use separate windows or light pipes above the 1.10-high LEDs. |
| Update firmware or service the unit | Keep BOOTSEL at X 22.29, Y 13.93 reachable while plugging in USB. Allow top access to the Pico H debug connector at X 25.79, Y 50.43. J6 is a vertical 3.3 V UART header, 8.54 high before mating. Its pin order is TX, RX, GND. |

**Signal limits.** Each terminal pair provides one signal and common ground. It supplies no sensor power. Use low-impedance, ground-referenced signals from 0 to 3.0 V only while Field04 is powered. Disconnect signal sources before removing USB power. The RC filters provide no isolation or dedicated overvoltage protection.

**Internal expansion.** J5 is marked **I2C** on the board. Its schematic value is PANEL. Pins 1–4 are GND, 3.3 V output, SDA and SCL. Reserve it for a compatible internal 3.3 V accessory. Leave room above the 7 mm vertical header for its mating plug and wire bend. Verify the pin order and current budget before connecting with power off. **Do not wire J5 to Grid16 Rev B.** That controller connects to a USB host independently.

The existing silkscreen can stay for this bench configuration. Verify final connector dimensions against the selected [Phoenix Contact terminal block](https://www.phoenixcontact.com/assets/2018/interactive_ed/101_977104/epaper/CAT_8_2024_EN_LoRes.pdf#page=18), [E-Switch switch variant](https://www.e-switch.com/wp-content/uploads/2024/09/TL3301-2.pdf) and [Pico module](https://datasheets.raspberrypi.com/pico/pico-datasheet.pdf) before cutting an enclosure.
