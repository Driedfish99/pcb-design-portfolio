# Grid16 Rev B · USB-C routing detail

![USB D+ and D− on the front layer](preview.png)

This view magnifies the rear connector on [Grid16](../02-grid16/). Follow the lime D+ and mint D− traces from J1 through D17 to U3. The duplicated USB contacts allow the plug to be flipped. Both nets stay on the front layer over the inner ground plane with zero signal vias.

Each data net contains 10.30 mm of total track, including the branches to the duplicated contacts. These totals do not establish equal electrical delay or controlled impedance. Check the fabricator's stack-up, the reference plane and the differential geometry before fabrication.

| Copper | Function | Plot |
|---|---|---|
| L1 and L4 | Signals and local power connections | [Outer routing](../02-grid16/Exports/Routing.svg) |
| L2 | Ground | [GND plane](../02-grid16/Exports/In1.Cu-Plane.svg) |
| L3 | 3.3 V | [3V3 plane](../02-grid16/Exports/In2.Cu-Plane.svg) |

The board uses 227 plated vias and 2,829.5 mm of tracks, excluding via barrels. Review P03 and the parallel LED and key traces during prototype testing.

[Editable layout](../02-grid16/Grid16.kicad_pcb) · [Net audit](../02-grid16/net-audit.txt) · [Coordinates](../02-grid16/data-notes.md) · [Portfolio](../)
