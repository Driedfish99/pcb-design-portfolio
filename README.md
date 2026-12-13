# Fiverr PCB Design Portfolio

Two four-layer KiCad designs and a closer look at the routing of one of them. These are original pre-prototype CAD studies for my Fiverr PCB design service. They have not been fabricated or bench-tested.

| [01 · Field04](01-field04/) | [02 · Grid16](02-grid16/) | [03 · Routing detail](03-routing/) |
|:--|:--|:--|
| [![Blue data acquisition carrier](01-field04/preview.png)](01-field04/) | [![Illuminated control panel](02-grid16/preview.png)](02-grid16/) | [![Signal layer detail](03-routing/preview.png)](03-routing/) |
| A four-input sensor logger for a lab bench | A 16-key panel for a desktop controller | How the same panel could fit a programmable shortcut pad |

[View the three-page Fiverr portfolio (PDF)](Fiverr-PCB-Portfolio.pdf)

## What's included

Open the Field04.kicad_pro or Grid16.kicad_pro project in KiCad 10 with the official symbol, footprint and 3D libraries installed. The editable schematics and board files are alongside the project files. Each Exports directory contains:

- A schematic PDF, outer routing view and two inner plane plots
- Gerbers with separate plated and non-plated Excellon drill files
- Engineering BOM, surface-mount placement list and full assembly map

The manufacturing exports are **drafts for review**. Finalize part numbers, factory rotations, the stack-up, protection and mechanical fit before ordering. The Pico is a purchased module. There is no application firmware in this repository. The views use representative library models and illustrative solder mask colors.

## How the boards fit together

Field04 supplies 3.3 V and I²C to Grid16. The four contacts on Field04 J5 and Grid16 J1 are numbered identically: GND, 3V3, SDA, SCL. The short 1:1 cable is intended for a powered-down connection. A combined prototype could use the keys to select a sensor channel or mark a sample, with LEDs showing the active selection.

## Review scope

KiCad 10.0.8 reported zero ERC and DRC errors or warnings, no disconnected items and no schematic-to-board discrepancies. See each project's erc.json, final.json, net-audit.txt and cam-check.txt. These are static design checks. AI assistance was used for design generation and review. A separate Claude Fable 5.2 review covered the CAD samples and their presentation. No physical performance, certification or client deployment is claimed.

## References

The functional briefs drew on the [Kiwikit Pico Baseboard](https://github.com/kiwih/kiwikit-pico-baseboard) and [Adafruit Trellis](https://github.com/adafruit/Adafruit_Trellis). The original schematics, board outlines, placements and traces here were drawn for this portfolio. No upstream project files or product photos are redistributed. Additional reading included the [ADS1X15](https://github.com/adafruit/Adafruit_ADS1X15) and [PCA9685](https://github.com/adafruit/Adafruit-16-Channel-PWM-Servo-Driver-PCB) project descriptions. Component symbols, footprints and 3D models come from the [KiCad libraries](https://www.kicad.org/libraries/license/).

Fiverr is referenced to identify the purpose of this independent portfolio. The designs are not endorsed by Fiverr or any component vendor.
