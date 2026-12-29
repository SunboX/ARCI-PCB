# Knob board (rev4/encoders_V30, rev C draft): review by "knobs"

> **This review is about the old board with three encoders.** It is replaced by `rev4/encoders_V37` (two encoders, 37 apart). The encoder circuits and values are the same, so those findings still count. The layout (part places, tracks, outline, J4, J5) and R301 to R303 are new and are not covered here.

The review changed no design files.

## 1. Verdict

**Order after small fixes.** The circuit, footprint, filter values and factory files are right. No Critical or Major fault was found. Before the order:

1. Move the 3.3 V track out from under the encoders' grounded metal clamps (M1, no cost).
2. Move the three "1" marks on the back (M2, no cost).
3. Do the two tests BUILD.md already requires: the paper test (0.2) and the shaft test with a meter (0.4).

## 2. Findings

### Critical / Major
None.

### Minor

**M1. The 3.3 V track runs under the grounded encoder clamps.** Confidence: likely.
- Evidence: F.Cu, net +3.3V, 0.3 mm wide, horizontal tracks at y = 66.2 (U1), 89.8 (U2) and 126.2 (U3), x = 103.9 to 118.1. Each is 3.2 mm from its encoder centre. In the maker's 3D model, four bent metal clamps cover 2.98 to 4.48 mm from centre in y and 3.5 to 5.85 mm in x, about 0.15 mm above the board. The frame is on GND through the tabs.
- Effect: only solder mask and that small gap separate 3.3 V from GND at six places. A burr, a scratch or an encoder pressed down hard could short the main board's 3.3 V.
- Limit: the clamp position and height come from the 3D model, not a measured part. The Alps drawing marks no keep-out here for EC11E.
- Fix, by hand: keep the end vias and the middle of each track. On each side, step the track out to 4.85 mm from the encoder centre (y = 67.85, 88.15, 127.85) while |x| from centre is about 3.2 to 6.6 mm, then step back. I tried this on a scratch copy: DRC 0, 0 unconnected, and the front ground stays in one piece. Renew the gerbers afterwards.

**M2. The "1" marks on the back do not sit at pin 1.** Confidence: verified by coordinates and in the render.
- J4: "1" is at (116.6, 72.3), beside the pin 2 row (pin 2 at 116.08, 76.73). Pin 1 is at (116.08, 79.27), on the other row.
- J5: "1" is at x = 116.0, between pin 1 (117.27) and pin 2 (114.73). J17: "1" is at x = 106.0, between 107.27 and 104.73.
- The square pads and the printed key notches are correct and show the right way round. So this can only mislead someone who reads the "1" alone.
- Effect: these headers are soldered by hand and fit both ways. A reversed J5 swaps GND and 3.3 V. The board is passive, so I expect no damage, but it will not work and is hard to unsolder.
- Fix: put a small triangle or the "1" beyond the pin 1 corner, or delete the "1" marks and rely on the notch.

**M3. No debounce on two of the push switches (firmware).** Confidence: verified in the code.
- Evidence: `MultiEncoderHandler.cpp`, `processI2CEncoder`, has a 50 ms rotation lockout but no push debounce for AF/RF and SHIFT/WIDTH. MULTI has 20 ms. Alps allows 3 ms chatter and 2 ms bounce. The push filter is about 0.06 ms falling and 0.17 ms rising, so it cannot hide that.
- Effect: one press may toggle mute or the filter width twice.
- Fix: 20 ms in firmware. It is already in TODO.md line 27. Do not fix it with bigger capacitors: 1 uF still gives only 3.8 ms and feeds slow edges to the PCF8575.

**M4. J4 and J17 carry no ground wire.** Confidence: layout verified, effect not measured.
- Evidence: J4 has 10 signals. J17 has only pins 4 and 5 in use. All return current goes through J5 pin 1.
- Effect: the J4 ribbon (253 mm) and the J5 ribbon form a loop that can pick up the transmitter. Encoder signals are slow, so normal use is not affected.
- Fix: none on this board, because the finished main board sets the pinout. Tie the three ribbons together along their length (free). Add a clip-on ferrite only if RF trouble shows. The GND pads around the screw holes can take a ground lead if one is ever needed.

### Questions

**Q1. Which shaft is A1/B1?** The inner shaft, as the board assumes. Answered 2026-12-28, still to be confirmed with the meter test.
- On the present unit the owner finds SHIFT/high cut (and AF) on the inner, tall shaft. The firmware reads these from the pins it calls A1/B1. This relies on the firmware's A1/B1 labels, not on a drawing of the present encoder board.
- What the datasheet settles: A-C-B is the row 7.5 mm from centre; A'-C'-B' is the row at 9.5 mm. Both are encoders with 30 detents and 15 pulses. The footprint matches this.
- What it does not settle: no sentence or circuit diagram says which row belongs to which shaft.
- Mechanical evidence supports the board. A'-C'-B' leaves the body at the upper deck, next to the bushing where the ring shaft ends. A-C-B leaves at the bottom deck together with the push switch pins D/E, which the inner shaft operates.
- Evidence against: a comment in `MultiEncoderHandler.h` (commit 70b892a) calls A1/B1 the outer shaft and the wiring "non-standard". That comment was wrong and is being corrected in ARCI.
- If the board is wrong, only the MULTI encoder (U3) swaps shafts, and firmware pin numbers can correct it. The meter test settles it in a minute.

**Q2. Which encoder is in stock?** ARCI-Enclosure BOM.md names `EC11EBB24C03` or `EC110701N2B`. The board was checked only against EC11EBB24C03. I found no datasheet for EC110701N2B, so its footprint, pin order and detents are unknown. Use three equal, identified parts for the paper test.

## 3. Over-engineering and cost

The board is not over-engineered.

- **30 resistors and 18 capacitors:** they earn their place. The main board has no pull-ups, series resistors or capacitors on these nets, so nothing is duplicated. There are only four part numbers.
- **2.2k pull-ups:** needed. Alps gives 1 mA as the minimum contact current; 2.2k gives 1.5 mA. The earlier 10k gave 0.33 mA.
- **C16, C26, C36 (47 nF on 3.3 V):** the only parts not strictly needed, as the board has no chip. They give RF on the supply a short path to ground. Removing them saves cents and no order line, since 47 nF is also used on the push lines. Leave them.
- **J17 and its ribbon:** used only for RIT, which has no firmware yet. J5 has one spare pin and RIT needs two, so the header is justified. It and its cable can be left out until RIT works.
- **Board length of 103.7 mm:** the owner's price list puts going over 100 mm at about $3. The screw spacing is 97.5 mm, so a shorter board needs new posts and new header places. Not worth it.
- **Assembly price:** by the owner's list ($10.46 to 10.93 for assembly) most of the cost is fixed set-up and stencil. Removing parts saves almost nothing. I did not check these fees again.
- **No extra protection needed:** the grounded encoder frames take a discharge from the metal knobs, and each line has 1k plus a capacitor. No TVS diodes.

## 4. Placement and signal integrity

**Good.**

- **Filter:** pull-up at the contact, 1k in series, capacitor on the ribbon side. That is the right order for noise coming in on the ribbon.
- **Timing:** A/B reaches the high level in 36 to 38 us and the low level in 13 to 15 us. Edges are 16.7 ms apart at 1 turn/s and 1.7 ms at 10 turns/s. The filter does not limit rotation speed.
- **Levels:** worst low at the PCF8575 is 0.30 V against a 0.99 V limit. At the ESP32-S3 it is about 0.07 V.
- **Bounce:** the A/B filter is about 100 times shorter than contact bounce, so it is a noise filter and not a debounce. Quadrature decoding tolerates bounce on A/B.
- **Crosstalk:** not a concern. Each line leaves on 10 nF; an estimated 12 pF of ribbon coupling gives a few mV. This is a calculation, not a simulation.
- **Ground:** the front pour is one piece. The back pour has 16 pieces, all tied to GND. There is no floating copper.
- **Tracks:** contact-side tracks are 4.5 to 7 mm. The longest filtered track is 44 mm (ENC3_B2). Supply tracks are 0.3 mm for at most 22.5 mA.
- **Placement:** the same layout for all three encoders, small parts on one side only, headers near their encoders.
- **Hand soldering:** tight but possible. The J4 box is 2.2 mm and the J5/J17 boxes 0.9 mm from encoder pads. BUILD.md's order (encoders first, headers last) is right.
- **Screws:** the closest non-ground copper on the back is 1.15 mm from a 5.0 mm head at H1/H2. The J5 and J17 outlines are 0.19 mm from a 5.0 mm head at H5/H6, so the "head at most 5.0 mm" limit is real. No washers there.

## 5. Checked

**Found right**
- ERC 0, DRC 0 with the project's JLCPCB rules, 0 unconnected, schematic and board agree.
- Gerbers and drill files in the zip equal a fresh export. The CPL agrees for all 48 parts. The BOM has 48 parts. The schematic PDF text equals a fresh export. The STEP body geometry equals a fresh export; only colour entries and names differ.
- LCSC numbers C57112, C1622, C4190, C21190, C5665, C11214 and C470790 match their values. LCSC stock on 28 Dec: at least 39,000 of each part except the encoder, which has 505 at $10.61.
- Encoder footprint against the Alps drawing; 2.54 mm header pitch and key side against both header datasheets.
- The board fits JLCPCB Economic assembly: single side, size, thickness, no rails needed.
- Ground symbols point down and power symbols up. No breach.

**Not checked**
- Clamp height and position on a real encoder.
- The EC110701N2B part.
- Screw posts and case fit in the CAD model.
- RF immunity, which can only be tested on the built unit.
- JLCPCB's current fees, its own stock, and the "Basic" class of the four small parts (taken from the owner's bom.csv).
- Pin order against the main board in detail (reviewer "fit"). Pin names match the net names on J4, J5 and J17.
