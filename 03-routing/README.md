# Grid16 · Four-layer routing study

![Front and back copper with assembly detail](preview.png)

**Product concept** — The same Grid16 panel could serve as a programmable shortcut pad for editing software. A companion microcontroller would map keys to USB shortcuts. The panel itself communicates over I²C. This is a layout study of the second board, not a third fabricated device.

The routing example shows the fan-out near the input expander. Orange marks front traces and blue marks back traces. The original trace coordinates and widths are in the editable board, with two continuous internal reference planes.

| Copper | Function | Plot |
|---|---|---|
| L1 and L4 | Signals and local power connections | [Outer routing](../02-grid16/Exports/Routing.svg) |
| L2 | Ground | [GND plane](../02-grid16/Exports/In1.Cu-Plane.svg) |
| L3 | 3.3 V | [3V3 plane](../02-grid16/Exports/In2.Cu-Plane.svg) |

The current draft uses 157 plated vias and 2,520.5 mm of traces, excluding via barrels. P04 changes layers ten times. Review that run, the parallel PWM and key traces, and the SCL clearance near C3 before a prototype. The artwork is a visualization, not a controlled-impedance or signal-integrity result.

[Review the board](../02-grid16/Grid16.kicad_pcb) · [Read the net audit](../02-grid16/net-audit.txt) · [Portfolio](../)
