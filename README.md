# Fiverr PCB Design Portfolio

I design circuits, draw schematics, route PCBs and prepare files for fabrication and assembly. These two four-layer designs show how those decisions affect the way someone uses a product. The third view follows the USB data path on the controller.

[Three-page portfolio](Fiverr-PCB-Portfolio.pdf) · [Assembly animation](02-grid16/Preview/Grid16-USB-MIDI.mp4) · [Interactive model](02-grid16/Preview/Grid16-USB-MIDI.html)

| [Grid16 Rev B](02-grid16/) | [Field04 Rev A](01-field04/) | [Grid16 routing](03-routing/) |
|:--|:--|:--|
| [![Exploded view of the controller](02-grid16/preview.png)](02-grid16/) | [![Four analog terminals on Field04](01-field04/preview.png)](01-field04/) | [![USB-C routing detail](03-routing/preview.png)](03-routing/) |
| Map 16 keys to a mixer and display its state with green LEDs. | Sample four analog inputs on a lab bench. | Follow D+ and D− from the rear connector to the STM32. |

## Two independent USB devices

Grid16 Rev B replaces the old vertical I²C panel connector with a rear-facing USB-C receptacle and an onboard microcontroller. Its [bench firmware and MIDI demo](02-grid16/Firmware/) use notes 36–51. Field04 uses the Pico H Micro-USB port. Its J5 header is reserved for an internal accessory. **Do not connect J5 to Grid16 Rev B.** See the [Field04 enclosure review](01-field04/Field04-access.md) for cable, screwdriver and mounting clearance.

## Files and verification

Open either .kicad_pro file in KiCad 10 with the official libraries installed. Each Exports folder contains a schematic PDF, copper plots, Gerbers, drill files, an engineering BOM, placement data and an assembly map. The board and schematic files are editable. To use the interactive model, download the HTML file and open it locally in a WebGL browser.

Both boards are **unbuilt CAD studies**. KiCad 10.0.8 reported zero ERC and DRC violations in the recorded checks, no disconnected items and no schematic-to-board differences. Each board includes the reports, net audit and manufacturing file checks. The Grid16 firmware was exercised in software. Field04 has no application firmware here.

The manufacturing exports are drafts. Confirm parts, rotations, stack-up, protection and mechanical fit before ordering. The enclosure, indicator behavior and desktop sequence are design illustrations. No physical testing, certification or client deployment is claimed. AI tools assisted with design and documentation. Claude Fable 5.2 separately reviewed the Grid16 electrical design, gallery images and PDF for portfolio use. The KiCad preview now includes a simplified J1 display model.

## References

The functional briefs drew on the [Kiwikit Pico Baseboard](https://github.com/kiwih/kiwikit-pico-baseboard) and [Adafruit Trellis](https://github.com/adafruit/Adafruit_Trellis). The original schematics, board outlines, placements and traces here were drawn for this portfolio. No upstream project files or product photos are redistributed. Additional reading included the [ADS1X15](https://github.com/adafruit/Adafruit_ADS1X15) and [PCA9685](https://github.com/adafruit/Adafruit-16-Channel-PWM-Servo-Driver-PCB) project descriptions. Component symbols, footprints and 3D models come from the [KiCad libraries](https://www.kicad.org/libraries/license/).

Fiverr is referenced to identify the purpose of this independent portfolio. The designs are not endorsed by Fiverr or any component vendor.
