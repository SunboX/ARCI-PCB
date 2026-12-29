# Review "keys": KeyL rev E draft, KeyR rev D draft

Snapshot files, KiCad 10.0.6. No design file was changed. Working files: `work/keys/`.

## 1. Verdict

| Board | Verdict | Why |
|---|---|---|
| KeyL rev E | Order after small fixes | Circuit, footprints, layout and factory files are right. The LED is the only open point, and it does not have to hold up the bare board (K1). |
| KeyR rev D | Order after small fixes | No electrical or layout fault found. Remove the DRAFT text, do the paper print, then order. |

No Critical and no Major findings.

## 2. Findings

### Minor

**K1. KeyL: the LED test decides whether D11 is fitted, not whether the board can be ordered.**
- Evidence: the WS2812B-Mini-V6 datasheet (V1.1, page 2) gives VDD 3.3 to 5.3 V. The build guide estimates that the main board supply can fall to about 3.1 V. BUILD.md 0.7 and the KeyL fab note say not to order KeyL before the LED has passed the test. D11, R4 and C1 share only +3.3V and GND with the key matrix; /LED data goes only to J1 pin 4 and R4 (netlist).
- Effect: the order waits for a test that cannot make the bare board useless. Without D11, R4, C1 and the wire on the main board, all nine keys still work.
- Fix: change the gate to "do not fit D11 before the test". Keep the gate if JLCPCB solders the board. If the LED fails and a different LED footprint is wanted, KeyL needs a new version (bare boards 2.10 to 3.20 USD for 5 in bom.csv, price not checked again).
- Confidence: verified for the circuit. LED behaviour at 3.1 V: not verified, only the bench test can show it.

**K2. LED timing: the proposed SK6812 setting is better, but not fully inside the datasheet.**
- Evidence: datasheet page 3 asks for T0H 220-380 ns, T1H, T0L and T1L 580 ns-1 us, and a bit period TDATA of at least 1.25 us. In the installed led_strip 3.0.3 (`led_strip_rmt_encoder.c`), WS2812 gives T1L = 0.3 us, which is outside. SK6812 gives 0.3/0.9 and 0.6/0.6 us: all four pulse widths are inside, but the period is 1.20 us, 4 % short. The WS2816 setting has the right period, but T1L = 0.5 us is too short.
- Effect: probably none with one LED. The TODO and BUILD.md 0.7 mention only T1L, not the period.
- Fix: none on the board. SK6812 is the closest setting in this library version. rev4/HISTORY.md says the owner wants no firmware change for now, so this waits until test 0.7. If the test shows wrong colours at 3.3 V, suspect the period before the supply.
- Confidence: numbers verified; "probably none" is a judgement.

**K3. Both boards: "DRAFT" is printed on the back.**
- Evidence: B.Silkscreen `LEFT KEYS REV E DRAFT` at (56.35, 103.95), `RIGHT KEYS REV D DRAFT` at (72.2, 102.6). Also in the title blocks and the file names.
- Fix: at release, change the text and export the gerbers, PDFs and pictures again.
- Confidence: verified.

**K4. Factory assembly: the rotations in the position files are not proven.**
- Evidence: the JLC files turn all switches by +90 degrees compared with KiCad, and leave the diodes and D11 as they are. I could not read the JLC/EasyEDA footprints (the server refused).
- Effect: a turned D11 gets the wrong supply pins, turned diodes make keys dead. A switch turned by 180 degrees still works, by 90 degrees it does not fit the pads.
- Fix: solder by hand (section 3), or check every diode, switch and D11 in the JLC preview. Diode line = cathode = the pad at the lower side (larger y) on both boards. D11: white dot = pin 1, cut corner = pin 3.
- Confidence: not verified.

**K5. KeyL: 0.61 mm between D2 pad 1 (Row 3) and J1 pin 1 (GND).**
- Evidence: D2 at (65.05, 60.80), J1 pin 1 at (63.27, 64.26). J1 is soldered by hand from this side.
- Effect: a solder bridge makes Row 3 permanently low, so XVTR and TUNE misbehave. DRC allows the gap.
- Fix: no new layout needed. Use a fine tip and measure J1 pin 1 to pin 5 after soldering. If KeyL is changed anyway, move D2 up by about 0.5 mm.
- Confidence: gap verified.

**K6. The two parts lists name different box headers.**
- Evidence: `*_BOM_all_parts.csv` of both boards lists C429962 first and C5665 as the other choice. `bom.csv` in the case project orders C5665. Both fit: 2.54 mm pitch, 0.64 mm square pins, 1.0 mm holes in the board (C5665 asks for 1.0, C429962 for 1.02).
- Fix: use C5665 in both. For three headers the smallest lots cost 0.52 USD (5 x C5665) or 0.76 USD (10 x C429962), LCSC, 28 Dec 2026.
- Confidence: verified.

### Question
None that blocks the order.

## 3. Over-engineering and cost

- **Solder both boards by hand.** All parts are 0805, SOD-123, a 6 mm switch and a 3.5 mm LED, with 0.6 mm or more between pads of different parts. bom.csv lists factory assembly as an option at 54.67 USD for 2 + 2 boards with parts (not calculated again; its KeyL part is for rev C). The JLC price page today shows 8.18 USD setup + 1.53 USD stencil per Economic order, so two orders have 19.42 USD in fixed fees before parts and the extra fee for "extended" parts. TL3301SPF160QG and the LED are both "extended". The LED is moisture sensitive (level 5a in the datasheet): keep it sealed until use.
- **The LED is the only part that is a luxury.** It repeats D4, and it costs one LED, R4, C1, a wire on the main board, a test and possibly a firmware change. The parts are cheap: LED 0.54 USD for 5, C1 0.12 USD for 10 (LCSC smallest lots; bom.csv has no price for these). Keep the footprints, because they cost nothing. If the owner does not need the light on the front, leave out the parts and the wire.
- **330 ohm twice** (R4 and the one recommended in the wire): harmless. The one in the wire protects GPIO8 against a bridge at J7, R4 sits at the LED. With an assumed 40 pF of cable and input the edge is about 26 ns, short compared with the 220 ns minimum pulse. When the main board gets the real track and a resistor there, R4 can become 0 ohm.
- **R1 to R3 (10k) are not strictly needed**, because the TCA8418 has pull-ups of 105k typical. Keep them: they cost under 0.01 USD each and make 200 mm of ribbon much less sensitive near a transmitter.
- **R4 on KeyR (1k) earns its place:** if KeyR is plugged into J7, pin 6 is 3.3 V, and R4 limits the current into the key chip.
- **Do not add ESD parts.** The keys have plastic caps in a plastic front, the LED sits behind plastic, and the only connector is inside the case.
- **Do not merge the boards.** They sit at different places in the front and have different outlines and key layouts. The bare boards cost about 2 to 3 USD per 5 pieces (bom.csv), so a shared panel can save very little.

## 4. Placement and signal integrity

- Good for this job. The matrix is slow and the TCA8418 debounces. Both sides have a GND area in one piece, joined by 9 vias (KeyL) and 8 vias (KeyR). Short row tracks cut the back area in places, but nothing on these boards is fast enough to suffer.
- The LED data track is 28 mm on the front with GND on both sides. C1 is 2.3 mm from the LED supply pad, centre to centre, and C1 and the LED each have their own GND via. The supply track is 0.4 mm, far more than the LED needs (3 x 12 mA).
- Each diode sits beside its switch. The connector is on the back, with pin 1, a pin table and the target plug (J6/J7) printed beside it.
- Mounting holes: the nearest signal copper is 3.26 mm from a hole centre (KeyL H3, Row 1), so a 6 mm screw head or a 6.4 mm boss does not touch it. H3 of KeyL gets the long screw of the speaker box, so it is not an unused hole.

## 5. Checked and found right

- ERC and DRC with all severities, and schematic against board: 0 messages, no exclusions, no ignored checks. Design rules and net classes of the two boards are identical.
- All 21 keys traced from switch to TCA8418 pin (main board file) and compared with the key codes in the firmware: all agree with the printed names.
- Diode direction: the "Row" lines go to the COL pins of the chip, which pull low, and the "Col" lines go to its ROW inputs. Cathode at Row is right. A pressed key reads as about 0.7 V (diode datasheet, 25 °C), below the limit of 0.3 x VCC (0.93 V at 3.1 V).
- Switch footprint against E-Switch drawing J100793: pad span 11.2 / 7.0 and 5.9 mm, pins 1-2 and 3-4 joined as in the drawing.
- LED footprint against datasheet pages 2 and 3: pads 1.8 x 1.0, 3.13 and 1.78 mm apart, pins 1 VDD, 2 DOUT, 3 VSS, 4 DIN. High level needs 0.55 x VDD (1.8 V at 3.3 V), so 3.3 V data is fine. Of the addressable LEDs I opened, the three XINGLIGHT ones ask for 3.5 V or more; this one is the better choice for 3.3 V.
- Factory files are not stale: all 9 gerber layers of each board, exported again, are identical except for the date. Drill files and position list are identical too. BOM quantities match the boards.
- LCSC numbers, types and stock of all parts: right and in stock on 28 Dec 2026 (switch 2,709, LED 38,890).
- Consistency: same switch, diode, 10k, header type, footprints and rules on both boards. The different place of 3.3 V (pin 6 on KeyL, pin 2 on KeyR) follows the main board.
- GND symbols point down and power symbols up on both schematics.

## Not checked
- LED at 3.1 V, and its brightness through the printed front.
- JLC part rotations (K4), and the full price of factory assembly.
- Fit in the case model and cable length ("fit" reviewer). Key cap fit on a real switch.
- Copper PDFs only by eye; the schematic PDFs have the same text as a new export.
