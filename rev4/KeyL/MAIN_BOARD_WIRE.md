# Wire link on the main board

26 Dec 2026. For KeyL rev D and rev E, the wire is the same. Checked against the file `ARCI-SMT.kicad_pcb`, not on a real board.

**One wire: J14 pin 2 to J7 pin 4.** It takes the signal of the status LED (GPIO8) to the ribbon of the left keys. Without it the keys work, but the LED on KeyL stays dark.

![Wire on the solder side](pics/main_board_wire.png)

You need: insulated wire AWG 28 to 30, about 50 mm (the way is 41 mm), and tape. **Also needed: a small leaded 330 ohm resistor** in this wire, **near the J14 end**. Its body (up to 10 x 3 mm) starts at least 5 mm after J14 pin 2. Put heat-shrink over the body **and both legs**, because it lies over bare solder points. Then a solder bridge at J7 gives at most 10 mA and does not overload the ESP32. R4 on KeyL stays, but it cannot do this job: it sits after J7. In the 3D model this resistor fits on the side without parts, between the main board and the display. This is not tried on a real unit. All plugs out, no power.

1. Turn the main board so that you see the side **without parts**. This side looks to the front of the case.
2. Find **J14**: six empty holes in a row. Pin 1 is the square pad (GND). **Pin 2 is the next hole.**
3. Find **J7** ("Left Switch Matrix"): two rows of five solder points near the lower edge. Pin 1 is the square pad (GND). Pin 3 is beside it in the same row. **Pin 4 is directly below pin 3.** Pin 2 is below pin 1.
4. Before you solder, beep test: J7 pin 4 has no contact to any other pin of J7. J14 pin 2 has no contact to J14 pin 1.
5. Solder one end in the hole of J14 pin 2 and the other end on the solder point of J7 pin 4. Cut the ends short.
6. Lay the wire as in the picture: from J14 pin 2 slanting down, **round the outside of J7 pins 1 and 2**, along below J7, and up to pin 4 **from below**. Do not lead it between the pins of J7: only 0.84 mm is free between the pads there.
7. Lay it flat and tape it down. It stays about 1 mm away from every other solder point of J7.
8. Beep test again:
   - J14 pin 2 to J7 pin 4: contact. Measure about 330 ohm: the meter may not beep.
   - J7 pin 4 to pin 1 (GND), pin 2, pin 3 and **pin 6 (3.3 V)**: no contact. A bridge to pin 1 or pin 6 can damage the ESP32.
9. Power on without the key ribbons. The status LED on the main board must work as before.

| Pad | Place in the board file, mm | Net today |
|---|---|---|
| J14 pin 2 | 72.325, 74.775 | GPIO8, goes to the ESP32 and through R8 (0 ohm) to LED D4 |
| J7 pin 4 | 82.208, 101.096 | none. No track and no copper area on any of the 4 layers, 0.5 mm free all round |

Way of the wire in the board file, mm: (72.33, 74.78), (87.14, 94.69), (87.14, 103.59), (82.21, 103.59), (82.21, 101.10). It crosses two small GND holes (vias) that are covered with solder mask. An insulated wire may lie on them. No other hole, pad or test point is under it.

Free space in the CAD: at least 7 mm to the display. Not checked: the loose cables there.
