# To do: next version of the main board (ARCI-SMT)

Collect changes here. They are not worth a new board on their own.

- [ ] **4-pin USB plugs.** Add two JST XH 4-pin headers beside the USB-C sockets J1 (UART, through the CH340C) and J2 (native USB of the ESP32-S3), so that the leads from the Rev 4 rear board (H1, H2) need no USB-C plugs.
  - Same pin order as on the rear board: 1 = 5 V, 2 = D-, 3 = D+, 4 = GND.
  - Keep J1 and J2 for work on the bench. Header and socket share one USB line, so never connect both at the same time. Decide how to prevent this: a choice of fitted parts, or a clear marking.
  - Keep the ESD parts U3 and U4 in the line. Route D+ and D- as a pair with no long branch to the unused connector.
  - Rear board H2 has no 5 V on purpose. H1 feeds the main board.
- [ ] **Status light.** Make the track from J14 pin 2 (GPIO8) to J7 pin 4 on the board. Today it is a wire, see [rev4/KeyL/MAIN_BOARD_WIRE.md](rev4/KeyL/MAIN_BOARD_WIRE.md).
- [x] **D4.** Done 29 Dec 2026. The part is now an SK6812-B (C5380881), which has the same pin numbers as the drawing. The old part C2874885 was sold out. The LED runs from 5 V and gets its data through the buffer U13. No firmware change.
- [x] **J11 names.** Done 29 Dec 2026. The net names now agree with the firmware. The pins did not move.
- [ ] **Protection against wrong connections (J3, J11, J13).** Noted 28 Dec 2026, after a VFO encoder (Nidec RMS20-250-201-1) got warm on J3, probably from a wrong pin order in the plug. Today these connectors go straight to the ESP32-S3 and the 3.3 V supply, with no part in between. The Molex KK housings only stop a plug from being turned around, not a plug that is wired wrongly. Ideas, values to be checked:
  - **J3 supply:** feed 3.3 V to the connector through a current-limited switch (about 50 mA; the encoder uses 15 mA at most). A normal resettable fuse is slow and may not save the encoder. A series diode is no answer: it lowers the voltage, and it does not help if plus and minus are swapped in the plug.
  - **J3 pin order:** consider 5 pins, `GND - A - 3.3 V - B - GND`. If the order is reversed, only A and B are swapped, and the knob just turns the other way.
  - **J3 signals:** a series resistor and ESD protection on A and B.
  - **UARTs, J11 (radio) and J13 (display):** a series resistor on each RX and TX (330 ohm to 1 kohm is no problem at 57600 baud), and clamping to 3.3 V and GND. This is for two outputs connected together, 5 V signals, and a board without power being fed through its signal pins. **J11 is done, 29 Dec 2026:** the radio is connected only through 5 V TTL, so J11 has a 5 V output buffer (U11, 220 ohm in series) and an input buffer that accepts 5 V (U12, 1 kohm in series). It does not survive RS-232. `RX`, `TX`, `GND` and `5V TTL` are printed at J11. J13 is still open.
  - **Print on the board:** signal name at every pin (for example `GND`, `3V3`, `A`, `B`, `RX IN`, `TX OUT`) and a clear pin 1 mark. This costs nothing and prevents most mistakes.
  - Check the other plugs that carry 3.3 V (J5, J7, J8 and others) and the ARCI-P4 board for the same problem.
- [ ] **README pin tables.** J3, J11 and J13 were corrected from the ARCI-SMT layout on 28 Dec 2026. The other tables come from an older schematic and J4 and J5 do not match the layout: check all of them before anybody wires from them.

# To do later: firmware for the Rev 4 boards (ARCI repository)

Noted 27 Dec 2026. The owner decided: no firmware changes now. Ask before you make them.

- [ ] **Status LED setting.** In `main/StatusLed.cpp`, line 25, change `LED_MODEL_WS2812` to `LED_MODEL_SK6812`. The new LED on KeyL rev E asks for a low time of 0.58 to 1 us in a "1" bit, and the present setting gives 0.3 us. It may work without the change. Do this before LED test 0.7 in the build guide: otherwise a wrong colour does not tell you if the cause is the 3.3 V supply or the timing.
- [ ] **Knob push filter.** Add a debounce of about 20 ms to the push switches of AF/RF and SHIFT/WIDTH. MULTI already has it. Without it, one push can count as two. This matters more with knob board rev B, because its filter is faster than on the older board.

# To do: before the next push to GitHub

The owner has agreed to remove the maker's 3D models of the keys. Not done yet.

- [ ] Remove `ARCI/Library.pretty/TL1105SPF160Q.step` and `TL3301SPF260QG.step`. Both are public today.
- [ ] Remove `TL3301SPFxxxxG.stp` from `rev4/KeyL` and `rev4/KeyR`. Check `EC11EBB24C03.stp` in `rev4/old/encoders_V30` and `rev4/encoders_V37` too: it looks like a maker's file.
- [ ] Put own simple models in their place. The owner has remade the key switches somewhere, probably in the Fusion project: find them first. Then correct the model links in the footprints and the boards. `SW_TL3301SPF260QG_With_button.kicad_mod` has a link to a file on drive D.
- [ ] Export the 3D models that contain them again: `rev4/*/step`, `docs/arci-smt.step`, `docs/arci-smt.glb`, and `rev4/cad/step/4_boards` in ARCI-Enclosure.
- [ ] The rev4 branches are not pushed: clean their history as well. For the old public history on `master`, ask the owner first.
