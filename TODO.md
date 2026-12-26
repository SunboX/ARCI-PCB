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
