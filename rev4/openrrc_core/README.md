# OpenRRC core board for ARCI (rev A, not released)

![Top](pictures/openrrc_core_top.png)
![3D view](pictures/openrrc_core_3d.png)

**Rev A of 29 Dec 2026, not released for order yet: see [Not verified](#not-verified). Nobody has built or powered it.** The board itself prints "REV A", so nothing on it has to change at release. All numbers are from data sheets and calculation. Nothing is measured.

This small board goes inside the ARCI case. It takes the hand mic, PTT, UP and DOWN from the front mic board, and PTT and the key from the rear board. It joins them to a bought ESP32-P4 board (Waveshare ESP32-P4-WIFI6 or ESP32-P4-ETH, "the P4"). It has its own ES8311 audio codec for the mic.

53 x 25 x 1.6 mm, 2 layers, two M2.5 holes. All small parts are on the top and are fitted by the factory. You solder three plugs.

The circuit is section A of [openrrc_interface](../openrrc_interface/README.md): same part names, values, plugs, holes and positions of plugs. Two differences: the wire links LK1 to LK10 are missing, so nothing has to be sawn, and this board has [small filters](#filters-on-the-lead-to-the-p4) on the clock and I2C lines. The big README explains the circuit, and this one only what is special here. **The big board is parked and not for ARCI. Make changes to the core here only.**

## Plugs

The names are printed on the board: where the lead goes on both sides, and each pin on the back.

| Plug | Printed name | Lead goes to | Type |
|---|---|---|---|
| J1 | FRONT MIC | front mic board | JST PHD 2x5, 2.0 mm |
| J2 | P4 BOARD | ESP32-P4 board | JST PHD 2x10, 2.0 mm |
| J3 | REAR BOARD H11 | H11 on `rear_io_simple` | JST PH 5-pin, 2.0 mm |

**J1**, Kenwood order, counted as on a normal RJ45 plug:

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9, 10 |
|---|---|---|---|---|---|---|---|---|
| DOWN | open (test point TP4) | MIC | MIC GND | PTT | GND | +8 V, switched | UP | GND, shield |

Kenwood's own manuals count from the other end: their number is 9 minus the number here.

**J2**:

| Pin | Name | Pin | Name |
|---|---|---|---|
| 1 | DASH | 2 | DOT |
| 3 | UP | 4 | PTT |
| 5 | GND | 6 | DOWN |
| 7 | WS | 8 | DOUT, codec to P4 |
| 9 | GND | 10 | BCLK |
| 11 | MCLK | 12 | 3.3 V from the P4 |
| 13 | GND | 14 | SCL |
| 15 | SDA | 16 | BIAS, low = mic voltage on |
| 17 | GND | 18 | 8V EN, high = 8 V on |
| 19 | GND | 20 | 5 V from the P4 |

Which holes on the P4: see [Suggested P4 pins](../openrrc_interface/README.md#suggested-p4-pins). Solder the wires into the holes, no pin rows. Lead 200 mm or shorter.

**J3**: 1 open, 2 PTT, 3 DOT, 4 DASH, 5 GND. **The lead must go 1 to 1. Turned round, DASH works as PTT, and the pull-up on the rear board holds DASH at about 1.2 V, so it can key by itself.** The plugs are different: PH 5-pin, 2.0 mm, here and XH 5-pin, 2.5 mm, at H11. Check it with a meter before you connect power. Do the same with all 20 wires of J2: in reverse order they short the 3.3 V of the P4 to ground.

**R19 and R20 (SCL, SDA) stay EMPTY** with GPIO 7 and 8 of the Waveshare boards, which have pull-ups. Fit both (2.2k, 0603, LCSC C4190) only when the two I2C pins you use have no pull-ups.

## Filters on the lead to the P4

The [ES8311 user guide](https://files.waveshare.com/wiki/common/ES8311.user.Guide.pdf) asks for 30 pF from the I2S clocks to ground when they are longer than 10 cm, and strongly suggests an R-C filter on both I2C lines. The lead here can be 20 cm. All of these parts are fitted by the factory.

| Line | In series | To ground, on the codec side |
|---|---|---|
| MCLK | R7, 100 ohm | C27, 30 pF |
| BCLK | R8, 100 ohm | C28, 30 pF |
| WS | R9, 100 ohm | C29, 30 pF |
| SCL | R25, 33 ohm | C30, 22 pF |
| SDA | R26, 33 ohm | C31, 22 pF |

By calculation the clock edges at the codec take about 7 ns (100 ohm, 30 pF). At 12.288 MHz half a period is 41 ns. If a scope shows a poor MCLK, take off C27 first.

## Levels and faults

All contacts close to GND, low = active. Voltages, broken wires and start-up are in the big README: [PTT, DOT and DASH](../openrrc_interface/README.md#ptt-dot-and-dash). Those numbers are for the same circuit and apply here.

**Do not add a clamp to 3.3 V on PTT, DOT, DASH or UP.** DOWN has one (D10), these lines do not, on purpose. If the 3.3 V wire (J2 pin 12) breaks, the 3.3 V on this board falls. A clamp diode would then pull PTT low, and that keys the remote transmitter. D11 to D13 keep the pull-ups apart for the same reason. By calculation, 8 V on the PTT wire gives only about 4.5 mA through R16 (1k) into the P4 pin.

**If the 3.3 V wire (J2 pin 12) is open, the P4 board can lose its own sound too.** U1 then has no digital supply, and its inputs may not go more than 0.3 V above that supply. So it can pull SDA and SCL low. The codec on the P4 board (0x18) is on the same two wires. R25 and R26 are too small to prevent this. This comes from the data sheet limits and is not measured. If both codecs are missing on I2C, look at this wire first.

## Screws

Two M2.5. No copper except ground is closer than 3.5 mm to the centre of a hole, so a round metal washer or spacer up to 6 mm wide touches no signal track.

## Firmware needs

- Set BIAS high and 8V EN low before anything else. Then turn on the pull-ups for PTT, DOT, DASH, UP and DOWN.
- See PTT, DOT and DASH open for 50 ms after start, before transmit is allowed. Contact filter 5 ms. Stop transmit when the link is lost and after a longest time.
- Codec ES8311 at address 0x19, only for recording. The codec on the P4 board stays at 0x18.
- **Use the lowest drive strength for the I2S clocks MCLK, BCLK and WS.** Softer edges put less noise into the mic part. C27 to C29 are behind the resistors on this board, so they do not calm the lead itself.
- 8V EN on only for a mic that needs it (MC-59).

Nothing in the firmware has been changed.

**If the MC-59 sound whines:** U5 skips pulses at light load, and that can fall in the audible range. Take off FB5 (marked, near FRONT MIC) and fit a 22 to 47 ohm resistor, 0603, in its place. The 8 V then drops a little.

## What changed in the layout against section A

"Section A" is draft B of `openrrc_interface`, the version this board was made from.

No high-power transmitter is near ARCI. The aims are: noise from the own 8 V step-up and from WiFi, static, and no false PTT.

| | Section A | This board |
|---|---|---|
| Feedback track of the 8 V step-up (U5) | 10.0 mm | 3.9 mm |
| Divider to the feedback pin | 8.2 mm | 3.8 mm |
| Fast current loop of U5 | 19.2 mm, 10.9 mm² | 13.7 mm, 9.7 mm² |
| Track from J1 to the static clamp: PTT / DOWN / UP | 30.5 / 17.7 / 35.7 mm | 7.7 / 3.7 / 9.8 mm |
| Clamps D1, D4, D5, D6: ground pad to ground via | D1: 2 mm | 0.75 to 0.9 mm |
| Dead ends of MIC / MIC GND / 8 V | 21.4 / 20.8 / 33.4 mm | none |
| Gap MCLK to SCL | 0.17 mm | 0.47 mm (0.22 mm for the last 2 mm at U1) |

U5 itself is now 8.4 mm from the codec U1 (before: 10.1 mm). Its fast loop is shorter, and ground stays whole on the back below it.

## Assembly at JLCPCB

From their public pages, read on 29 Dec 2026. Nothing was uploaded or asked.

- Economic assembly takes [single boards from 10 x 10 mm](https://jlcpcb.com/capabilities/pcb-assembly-capabilities), and rails and fiducials are not required. So **53 x 25 mm needs no rails and no panel.** Standard assembly starts at 70 x 70 mm and needs rails.
- JLCPCB [joins Economic boards itself and separates them afterwards](https://jlcpcb.com/help/article/pcb-assembly-faqs-part-2), with about 0.2 mm tolerance. It asks for more than 0.3 mm from tracks and parts to the edge. Here: copper 0.35 mm, nearest part body 0.55 mm.
- **Open:** their [assembly terms](https://jlcpcb.com/help/article/terms-and-conditions-of-jlcpcb-assembly-service) ask for 2.5 mm from part body to edge and do not say for which type. 12 parts are closer: D12, C24, R23, D6, L1, U4, R13, C23, FB3, C16, R24, D11. Ask JLCPCB before an order. If they insist, rails would be the answer.
- No extra charge for a small board is named on the pages read. Only a real quote shows the price.

## Cost

Calculated from prices of 28 Dec 2026, not quoted. USD, before shipping and tax, with 5 bare boards and the three plugs, without cables: **about 41 for 2 assembled (20 each), about 50 for 5 (10 each).** The filter parts C27 to C31, R25 and R26 came later and are not in these numbers. They are Basic parts for about 0.03 per board, plus their solder joints. Of the price, 31.20 is fixed: setup 8.18, stencil 1.53 and 7 Extended part types at 3.07 each. Stock: see the [big README](../openrrc_interface/README.md#cost).

## Checks done

- Schematic check (ERC) 0 errors, 0 warnings. Board check with schematic parity (DRC) 0 errors, 0 warnings, nothing unconnected.
- The two ground vias under U1 (ES8311) are 0.5 mm above and below the centre of the chip, between its four solder paste windows: the holes are 0.125 mm clear of the paste. Under a window, an open hole can drain solder away in the oven.
- Before the filters were added: pin list written from the plug tables and data sheets, against schematic and board, and against section A of `openrrc_interface`: 210 pins, 0 differences in nets, values and part numbers. Only LK1 to LK10 are missing.
- After the filters were added: the pin list differs from the one before only at the five filtered lines and the ground pins of C27 to C31. J1, J2, J3 and both holes are in the same places.
- Gerbers in the zip are equal to a fresh export after the ground copper was filled again. The copper in them agrees with the netlist: 282 pads and vias, 0 open, 0 short.
- Part and placement lists: 74 parts, 32 kinds, agree with schematic and board. R19 and R20 are not in them.
- The layer build-up of JLCPCB (1.6 mm, 1 oz, FR-4 with 4.5) is in the board file.

## Not verified

- Everything that needs a built board: voltages, hiss and whine in the mic sound, heat, static, false keying.
- **Condition for release: the angle of U1 (ES8311) in the placement preview.** Pin 1 must be top right with J2 at the left. See `preview_check.csv` for all parts.
- The filters on the clock and I2C lines: look at MCLK, BCLK and SCL at U1 with a scope.
- On the back, the 3.3 V track of the codec still crosses under BCLK, WS and DOUT (gap in the ground about 1.2 mm). It was not moved: every other way crosses these lines or the mic lines too.
- 8 V start with the real mic: the supply may not start if the mic draws more than about 20 mA while it starts. Test it with the MC-59. If it hangs, R22 must be lower.
- PTT, DOT and DASH: measure each to GND before you connect the P4 the first time. With no contact closed there must be no short.
- Which JLCPCB edge rule applies, see above.
- The case: no holder is drawn for the board, and the leads are not drawn. Print the board 1:1 and try real plugs before an order.
- An independent review on 29 Dec 2026 found nothing to change in the circuit or the copper. It was a paper review. A second review on the same day found the two vias under the solder paste of U1. They are moved, see above. Later the same day the filters were added, and R7, R8, C10, C21, FB4, TP1, TP2 and one via of BIAS were moved for them. Those reviews did not see this change.
- D11, D12, D13 and Q1 have no room for a printed name at readable size. They and all R, C and L are in `pdf/openrrc_core_assembly_top.pdf`.

## Files

- `kicad/`: KiCad 10 project with its own symbols
- `pdf/`: schematic, both copper layers, assembly drawing (2:1)
- `pictures/`: top, bottom, 3D, both copper layers, schematic
- `step/`: 3D model. Not in git: it contains part models from others.
- `fab/DRAFT_NOT_FOR_ORDER/`: gerbers and drill files, part list, placement list, hand-solder list, preview list. Do not upload them before the board is released.
