# Coordinates and placement

Assembly-map.csv and CPL-SMD.csv use millimetres from the lower-left board corner. X increases to the right and Y increases upwards. The 104 fitted positions comprise 103 SMD components and J1. J1 has surface contacts and plated shield slots. It is included in the 104-row placement list. Confirm its process and rotation with the assembler. Four mounting holes and six bare test pads are excluded from the parts count.

In pads.json, routing.json and net-audit.txt, the origin is the upper-left board corner, X increases to the right and Y increases downwards. The routing array contains track segments followed by vias. A segment has net, signal layer (0 front, 1 back), x0, y0, x1, y1 and width. Each via has net, x and y. Dimensions are in millimeters. Pad entries are reference, number, net, x, y, width, height and through-hole flag. Some pad dimensions are conservative routing bounds. The KiCad board is the source of exact geometry.
