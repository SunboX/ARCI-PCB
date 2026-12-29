# Fit and cost review ("fit"), 28 Dec 2026

Scope: how KeyL rev E, KeyR rev D and the knob board (ENC3 V30 rev C) fit the main board, and what the four boards cost.
Sources of truth: netlists read from the .kicad_pcb files, and the ARCI firmware. README pin tables were not trusted.
"BUILD" and "bom.csv" are the build guide and parts list on branch `rev4-proposal` of the enclosure project.

## 1. Verdict

| Board | Verdict | Why |
|---|---|---|
| KeyL rev E | Order the bare board after the LED test (BUILD 0.7). Do not send the JLC assembly list as it is | Wiring is right. LED D11 is "Standard Only" at JLCPCB, so the list does not fit Economic assembly |
| KeyR rev D | Order as is | Every wire, key code and diode direction agrees with the main board and the firmware |
| Knob board rev C | Order as is, after the planned paper and shaft tests (BUILD 0.2 and 0.4) | Wiring is right. No board change found |
| Mic rev C | No objection on cost: bare board only | No fitted surface-mount parts. Its cable was not part of this review |

No Critical finding. No wiring error between the boards.

## 2. Findings

### Major

**M1. KeyL cannot be ordered with Economic assembly as drafted.**
- Evidence: D11 = C52941386 in `KeyL_revE_DRAFT_BOM_for_JLC.csv`. The [JLCPCB part page](https://jlcpcb.com/partdetail/C52941386) says PCBA type "Standard Only". The [capability page](https://jlcpcb.com/capabilities/pcb-assembly-capabilities) says Standard takes single boards from 70 x 70 mm and needs edge rails and fiducials. KeyL is 29.95 x 62.15 mm and its files have none of these.
- Effect: with D11 in the list, the order is refused or moves to Standard, on a panel that does not exist. Cost for 2 boards is then about 70 to 79 USD instead of 23 USD. The 25.32 USD in bom.csv line 162 is for rev C, without the LED.
- Fix: take D11 out of the JLC list and solder it by hand, or solder the whole board by hand (the base plan). Correct bom.csv line 162 and BUILD line 238. No board change.
- Confidence: part status and size limit verified. The refusal is likely, not tried on the quote page.

### Minor

**m1. One wrong plug is missing from the table in BUILD 4.2: knob ribbon J4 on J6.**
- Evidence: netlists. J6 pin 2 (3.3 V) meets ENC1_A2 behind its 1 k resistor. ENC2 lines meet ROW2 to ROW4 of U7.
- Effect: at most 3.3 mA, no damage. Turning AF/RF or SHIFT/WIDTH gives false right-hand keys (NTCH to ENT). It cannot send SEND, but it can change split, band or frequency.
- Fix: add one row to the table. Confidence: verified by netlist and calculation.

**m2. Make the 330 ohm resistor in the J14 to J7 wire a must, not "recommended".**
- Evidence: `MAIN_BOARD_WIRE.md` line 9. On the main board GPIO8 goes through R8 = 0 ohm to D4 and J14 pin 2. KeyL R4 (330 ohm) is at the LED end, where it does not damp the ribbon. If ribbon J4 is plugged into J7, GPIO8 also drives C24 (10 nF) on ENC1_B2 with nothing in between.
- Effect: without it, GPIO8 drives the ribbon undamped, and the wrong-plug case is only limited by the ESP32 pin. No damage is expected.
- Fix: change the word in the text. The part costs cents and is already in the parts list. Confidence: circuit verified; ringing not measured.

**m3. LED D11 is sensitive to moisture (MSL 5a).**
- Evidence: JLCPCB part data for C52941386.
- Effect: a loose LED that has been in open air for days can fail in reflow or hot-air soldering. Risk with a soldering iron is lower.
- Fix: solder with an iron, and buy 2 or 3 (0.11 USD each). Confidence: rating verified, effect likely.

**m4. Ribbon drawing J7 still says "(rev C)"; KeyL is rev E.** The pin order is the same in the drawing. Fix the title only. Verified.

### Questions

- **Q1. Bought ribbons.** All ribbons are right if the red wire is at pin 1 at both ends. The plug direction of the ready-made ones is not known. Do the beep test, pin 1 to pin 1, before power.
- **Q2. Which shaft is A1/B1 on the double encoder?** The inner shaft, see Q1 in knobs.md: the firmware comment that said otherwise was wrong. BUILD test 0.4 still confirms it before the order. It changes only firmware.
- **Q3. RF on the knob cables.** J4 and J17 have no ground wire; all current returns through the one GND wire in J5. This comes from the main board and cannot be changed on the new board. The 1 k + 10 nF filters are the right answer. Only if a transmitter disturbs the knobs: add one wire from a knob-board screw (GND) to a main-board screw (GND). Do not add it now.

Known points that I confirm, already in the owner's TODO: `LED_MODEL_SK6812` in `StatusLed.cpp` line 25; D4 on the main board needs to be turned 180 degrees; RIT on J17 needs new firmware.

## 3. Cost

### What it really costs (USD, no shipping or tax)

Bare boards, 5 of each, prices read on the JLCPCB quote page on 25 Dec (bom.csv). First price is HASL with lead, second is lead-free. Fees from the [JLCPCB fee page](https://jlcpcb.com/help/article/pcb-assembly-price); part prices from JLCPCB part data today.

| Item | Cost |
|---|---|
| KeyL bare | 2.1 to 3.2 |
| KeyR bare | 2.0 to 3.2 |
| Knob bare | 5.2 to 6.4 |
| Mic bare | 2.1 to 3.2 |
| Knob board, 48 small parts fitted by JLCPCB on 2 boards | 10.7 |
| **Base plan: keys and mic by hand** | **about 22 to 27, plus loose parts** |
| Option: KeyR fitted, 2 boards, Economic | about 26 |
| Option: KeyL fitted without D11, 2 boards, Economic | about 23 |
| KeyL fitted as drafted, with D11, 2 boards, Standard | about 70 (79 with storage fees), plus the panel |

How: Economic = 8.18 set-up + 1.53 stencil + 0.45 placement check + 3.07 per extended part + 0.0016 per joint. The only extended part on KeyR is the switch C273530 (0.51 at 10 to 29 pieces). Standard = 25.56 + 8.21 + 16.42 fixtures + 6 x 1.53 feeders + 0.45. The Standard figure is calculated, not quoted.

### Savings, ranked

1. **Keep D11 out of the JLC list: about 47 to 56 USD** if KeyL is assembled at all.
2. **Solder both key boards by hand: about 26 USD in fees** (12.78 + 0.45 for each design), and you buy 21 switches, not 42. 142 joints for one set, all large (0805, SOD-123, 6 mm switches). This is already the base plan. Keep it.
3. **Leave the mic board unassembled.** It has nothing for a machine to fit.
4. **Order all four designs in one shipment.** Saves postage; amount not verified.

### Not worth the effort or the risk

- Hand-soldering the knob board: saves about 10.7 USD, but costs 96 small joints per board on 0603 parts.
- Shorter knob board (103.7 to 100 mm): about 3 USD once. It moves holes and cable positions in a checked front.
- One panel for several designs: assembly adds 8.18 for each extra design, the same as a new set-up. It saves about 5 USD at most (one stencil, one switch feeder).
- Several designs in one outline, cut by hand: allowed up to 5 designs, saves a few USD, and you must saw rounded boards with exact edges.
- HASL with lead in place of lead-free: about 4.5 USD for all four. Either is good for hand soldering.
- C28233 (100 V) to C49678 (50 V): one cent. One header number for all (C5665): tidy, no real saving.
- 0805 to 0603 on the key boards: no saving, both are basic parts, and harder to solder by hand.
- 4 layers, ENIG or impedance control: no need. 2 layers, 1.6 mm, HASL is right.

### Is anything over-engineered?

| Feature | Opinion |
|---|---|
| Status LED on KeyL (D11, C1, R4, wire, firmware change, bench test) | The only feature that costs more than it looks: cents in parts, but a test, a wire on the main board and the assembly problem M1. Keep it only if the light is really wanted. The board works with D11, C1, R4 and the wire left out, so no new layout is needed |
| R4 on KeyL | Not needed when the 330 ohm is in the wire. Costs 0.3 cent; leave it |
| 10 k pull-ups on the key boards | Double the pull-ups inside U7, but are stronger against RF. Basic parts, cents; keep |
| R4 (1 k) on KeyR | Earns its place: it limits a wrong plug to 2.6 mA |
| 1 k + 10 nF + 2.2 k per encoder line | Earns its place: main board has only weak pull-ups and no filters. All basic, no feeder fee |
| J17 cable | Carries only RIT, which the firmware does not read yet. Fit the header; the cable can wait |

## 4. Placement and signal integrity

- All signals are slow (keys, knobs) except the LED data at 800 kbit/s. 2 layers with ground fill are enough. No impedance need.
- Header side and pin 1 are right for all ribbons. Pin tables and "ONLY TO MAIN BOARD J6 / J7" are printed on the backs.
- C1 is directly beside the LED on KeyL. Diodes sit beside their switches. Nothing to move.
- LED data has GND, 3.3 V and key lines next to it in the ribbon. With the 330 ohm at the J14 end this is sound.

## 5. Checked and right

- **J7 to KeyL J1, all 10 wires:** 1 GND, 2 Row5, 3 Row4, 4 LED data (open on the main board, needs the wire), 5 Row3, 6 3.3 V, 7 Row2, 8 Col2, 9 Row1, 10 Col1.
- **J6 to KeyR J2, all 10 wires:** 1 GND, 2 3.3 V, 3 Row4, 4 open, 5 Row3, 6 Col3, 7 Row2, 8 Col2, 9 Row1, 10 Col1.
- **All 21 key codes** agree with the firmware and with the names on the boards. Diode direction is right.
- **J4, all 10 wires:** pins 1 to 5 = AF/RF on P00 to P04, pins 6 to 10 = SHIFT/WIDTH on P14 to P10. Same as the firmware.
- **J5:** 1 GND, 2 push on GPIO15, 3 CLK on GPIO13, 4 open, 5 DT on GPIO14, 6 3.3 V. **J17:** 4 and 5 = RIT on P05 and P06.
- **Wire J14.2 to J7.4:** right pads, 41.1 mm. J7.4 has no other connection on the main board.
- **Levels:** all 3.3 V. Low level through a key diode is about 0.6 V; the limit of the key chip is 0.3 x VCC, 0.93 V at 3.1 V ([TI, E version](https://ti.com/document-viewer/lit/html/SCPS222C/specifications)).
- **Encoder contacts:** 1.5 mA, rating 10 mA at 5 V DC (Alps EC11 series sheet; hand soldering at most 350 C, 3 s).
- **Load on the 3.3 V regulator:** about 25 to 30 mA more at worst, about 50 mW of heat. Fine at the present LED brightness.
- **Swapped plugs:** no combination of J4, J5, J6, J7, J8 and J17 does damage. KeyR on J7, or knob J4 on J7, can make the radio transmit, as BUILD says.
- **ERC and DRC (KiCad 10, with schematic match):** 0 errors, 0 warnings, 0 open connections on KeyL, KeyR, knob and mic.

## 6. Not checked

- Data sheet of the exact LED (Mini-V6) could not be downloaded. The sister type 2020-V6 has VIH = 0.55 x VDD, so 3.3 V data is fine. Behaviour at 3.1 V supply needs test 0.7: the rated minimum is 3.3 V.
- TCA8418 limits were read from the E version, not from the exact sheet.
- Shipping, tax and a live quote with uploaded files. No file was sent to JLCPCB.
- Gerbers against boards, and part rotation in the JLCPCB preview.
- Real ribbons, real encoder shafts and RF behaviour.
