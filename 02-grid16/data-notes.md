# Coordinate conventions

Assembly-map.csv and CPL-SMD.csv use millimeters from the lower-left board corner. X increases to the right and Y increases upwards. The engineering BOM excludes non-plated mounting holes. Use the assembly map for manual through-hole placement.

In pads.json, routing.json and net-audit.txt, the origin is the upper-left board corner, X increases to the right and Y increases downwards. The routing array contains track segments followed by vias. A segment has net, signal layer (0 front, 1 back), x0, y0, x1, y1 and width. Each via has net, x and y. Dimensions are in millimeters. Pad entries are reference, number, net, x, y, width, height and through-hole flag. Some pad dimensions are conservative routing bounds. The KiCad board is the source of exact geometry.
