# To do: next version of the main board (ARCI-SMT)

Collect changes here. They are not worth a new board on their own.

- [ ] **4-pin USB plugs.** Add two JST XH 4-pin headers beside the USB-C sockets J1 (UART, through the CH340C) and J2 (native USB of the ESP32-S3), so that the leads from the Rev 4 rear board (H1, H2) need no USB-C plugs.
  - Same pin order as on the rear board: 1 = 5 V, 2 = D-, 3 = D+, 4 = GND.
  - Keep J1 and J2 for work on the bench. Header and socket share one USB line, so never connect both at the same time. Decide how to prevent this: a choice of fitted parts, or a clear marking.
  - Keep the ESD parts U3 and U4 in the line. Route D+ and D- as a pair with no long branch to the unused connector.
  - Rear board H2 has no 5 V on purpose. H1 feeds the main board.
- [ ] **Status light.** Make the track from J14 pin 2 (GPIO8) to J7 pin 4 on the board. Today it is a wire, see [rev4/KeyL/MAIN_BOARD_WIRE.md](rev4/KeyL/MAIN_BOARD_WIRE.md).
- [ ] **D4.** Check the direction of the status LED: the footprint and the ordered part agree only if D4 is fitted turned 180 degrees.
- [ ] **J11 names.** The net names `UART1 RX` and `UART1 TX` at J11 are swapped compared with the firmware. Correct the names, not the pins.

# To do: before the next push to GitHub

The owner has agreed to remove the maker's 3D models of the keys. Not done yet.

- [ ] Remove `ARCI/Library.pretty/TL1105SPF160Q.step` and `TL3301SPF260QG.step`. Both are public today.
- [ ] Remove `TL3301SPFxxxxG.stp` from `rev4/KeyL` and `rev4/KeyR`. Check `EC11EBB24C03.stp` in `rev4/encoders_V30` too: it looks like a maker's file.
- [ ] Put own simple models in their place. The owner has remade the key switches somewhere, probably in the Fusion project: find them first. Then correct the model links in the footprints and the boards. `SW_TL3301SPF260QG_With_button.kicad_mod` has a link to a file on drive D.
- [ ] Export the 3D models that contain them again: `rev4/*/step`, `docs/arci-smt.step`, `docs/arci-smt.glb`, and `rev4/cad/step/4_boards` in ARCI-Enclosure.
- [ ] The rev4 branches are not pushed: clean their history as well. For the old public history on `master`, ask the owner first.
