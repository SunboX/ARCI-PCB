# mic (rev C draft): deep review

Files: rev4/mic. KiCad 10.0.6.

## 1. Verdict
**Order after small fixes.** Nets, jack numbering, footprint, copper and factory files are right. No Critical, no Major.
No copper has to change. Before ordering: take "DRAFT" off the print (m1) and do the planned paper test with the real jack and plug.

## 2. Findings

### Critical / Major
None.

### Minor
**m1. "REV C DRAFT" would be printed on the real board.**
Evidence: F.SilkS text at (89, 107); also DRAFT_NOT_FOR_ORDER.txt inside the gerber zip.
Fix: change the text to REV C, export gerbers again, leave the txt out. Confidence: verified.

**m2. The optional 100 pF caps are too small to help on HF.**
Evidence: C1-C4 = "100p C0G", not fitted. Reactance of 100 pF: 442 ohm at 3.6 MHz, 224 at 7.1, 112 at 14.2, against a mic of about 600 ohm. So they only work at VHF. With 1 nF: 44 / 22 / 11 ohm, and the corner with 600 ohm is 265 kHz, so speech is not touched.
Effect: if RF gets into the audio, the owner fits the listed value and sees little change.
Fix: change the value text to 1 nF C0G, still not fitted. No layout change, no cost. If RF is a problem, try a clip-on ferrite on the mic cable first: it works on all 8 wires and needs no board change.
Confidence: numbers calculated; the effect at the station is not measured.

**m3. The BOM mixes up what C1-C4 do.**
Evidence: mic_jack_revC_DRAFT_bom.csv has one line "C1-C4" with the notes in the order "MIC GND to shield, MIC to MIC GND, MIC to shield, PTT to shield". On the board C1 = MIC to MIC GND, C2 = MIC GND to shield, C3 = MIC to shield, C4 = PTT to shield. Read in order, C1 and C2 are swapped.
Fix: one BOM line per part, or put the reference in each note. Confidence: verified.

**m4. The printed pin numbers are the reverse of the numbers in Kenwood's own manuals. The wiring is right.**
Evidence: TS-480 service manual, terminal list, J351 (MIC): 1 MU (up), 2 8C (8 V), 3 MCG (GND), 4 SS (PTT), 5 MSG (MIC GND), 6 MIC, 7 NC, 8 MD (down). The board uses normal RJ45 numbering: 1 DOWN ... 8 UP. Kenwood number = 9 minus RJ45 number, for all eight. The RRC-1258 manual uses the same numbering as the board.
Effect: someone who checks the board with a Kenwood manual will think it is mirrored, and may "correct" it or make a wrong adapter.
Fix: one line in README, schematic and BUILD.md: "RJ45 numbering. Kenwood manuals count the other way: Kenwood n = 9 - n." Confidence: verified.

**m5. Schematic: the SHIELD label overprints the value "RJHSE-3380" at J1.** Cosmetic. Move the value text. Verified.

### Questions
**q1. Which of the two Kenwood ground layouts does the microphone use?**
Evidence: RRC-1258MkII manual A33, p. 182-184. Type 1 (TS-480 from serial 70600056): 4 = MIC ground, 6 = PTT ground. Type 2 (older TS-480): 4 = PTT ground, 6 = MIC ground. It warns that with the wrong one everything works, "but the system will be very sensitive for HF (RFI)". The TM-D710 / TM-V71 strap drawing (p. 188) also has 4 = MIC GND, 6 = GND.
The board itself is 1:1 and works with both. The twisted pair 3+4 in lead 7, the names P4_MICGND / P6_GND and C1/C2 are right for type 1 only.
Fix: before crimping lead 7, measure the real microphone: about 600 ohm between contacts 3 and 4 = type 1; between 3 and 6 = type 2, then twist 3 with 6 and strap the RRC for type 2. Confidence: manual verified; the owner's microphone is unknown.

**q2. Is the 8 V strap (contact 7) needed at all?**
Evidence: there is no fuse or limiter between the RRC and contact 7 on the mic or the rear board. An Icom microphone has PTT on 4 and ground on 5 and 7 (manual listing seen in search results only), so on Kenwood wiring its PTT key can join 8 V to ground, as BUILD.md says.
Fix: leave this strap out of the RRC, as BUILD.md already suggests for a dynamic microphone. The fault is then impossible, at no cost. Do not add a fuse to the board. If a microphone ever needs 8 V, limit it at the source. Confidence: likely.

## 3. Over-engineering and cost
- No active protection or filter is fitted. That is right: the board is a passive extension, contacts are recessed, and a static discharge to the shell goes along the shield to the RRC. **Do not add ESD diodes.**
- **C1-C4, FB1, FB2 (six empty places)** cost nothing at the factory. C1-C4 earn their place as a cheap fallback, with the value of m2. **FB1/FB2 are the weakest item:** they need a track cut, a "600R" bead is specified at 100 MHz and does much less on HF, and they lengthen the two mic tracks. I would delete them if the board is redrawn for another reason, but not redraw for this.
- **Four 1.0 mm LED holes** serve only the LED version (RJHSE-338x with LEDs), which the guide forbids. They cost nothing. Leave them.
- Jack and header are ordinary parts, two hand-soldered parts in all, bare 2-layer board, no assembly fee. I see no saving worth a change. bom.csv gives 2.00-3.20 USD for 5 boards; I did not check that price.

## 4. Placement and signal integrity
- **Good enough for microphone level.** MIC and MIC GND run side by side on the back, over a front pour that is whole except where the DOWN track (contact 1) crosses near J2. PTT, 8 V and UP leave on the other side of the jack.
- Mic tracks are 17 and 26 mm long with about 26 mm2 between them, because of the detour through FB1/FB2. In a 10 uT field at 1 kHz that loop picks up about 1.6 uV (calculated), against a few mV from the microphone. Not a reason to reroute.
- **Shield is handled correctly.** Both pours are SHIELD, not ground. It touches no contact here. Keep-outs keep it off all three screws. It goes shell -> J2 9+10 -> H8 9+10 -> shell of the rear jack -> RRC. The shield does not meet digital GND on the rear board either: C27 (100 nF, MIC_SH to GND) is not fitted. So there is no hum loop through ARCI.
- One via is enough: the two pours are also joined at both shell pins and at J2 9 and 10, five points on a 37 mm board.
- **Interface to H8:** J2 n = H8 n = J105 n for 1-8, shield on 9 and 10 at both ends. Pairs sit opposite each other in the plug (1-2, 3-4, 5-6, 7-8), which suits the colours in the cable list. Nothing is filtered twice: at the rear there is only D6 (12 V TVS, PTT to contact 6).
- **Outside cable D** is a normal patch lead, which pairs 3 with 6 and 4 with 5, so mic and mic ground are in different pairs. The RRC manual itself recommends a shielded CAT 5 lead here. Keep it short and with metal shells, as planned.
- **Mechanics:** ears leave 1.25 mm of board around the 2.7 mm holes. The holes match the case positions in BUILD.md. A 5.0 mm screw head clears the J2 outline by about 0.4 mm at both ears, so the "head at most 5.0" rule is real. Push force of 22 N (maker's 5 lb maximum) bends the board about 0.1 mm (calculated).
- **Hand soldering:** possible. Solder J2 first: its front pins are open before the 15.9 mm high jack stands beside them. Then only the right shell pad of J1 is tight, about 0.5 mm from the J2 body; come in from the left.

## 5. Checked and right
- **Kenwood pin order**, against two makers' documents: TS-480 service manual (J351) and the RRC-1258MkII manual.
- **Jack numbering is not mirrored.** Amphenol RJHSE-338X drawing (catalogue p. 4): pin 1 on the right, seen from the front with the latch up. Same on the board. Rear jack J105 checked too, by its geometry in the Connfly drawing, because that drawing prints no contact numbers.
- **Jack footprint:** every hole position and size agrees with the drawing (contacts 0.9 for 0.89, shell 1.6 for 1.57, posts 3.25).
- **J2 footprint:** pads as in the KiCad 10 library; only the print is changed.
- ERC 0, DRC 0, unconnected 0, schematic/board differences 0.
- **Factory files are current.** Gerbers and drills exported again are identical to the zip apart from dates. CPL agrees with the board; it leaves out the six unfitted parts, correctly.
- LCSC numbers: C599436 = RJHSE-3380, C471519 = B10B-PHDSS(LF)(SN), C3179089 = RJHSE3381A1.
- No GND or power symbols in this schematic, so the "ground down, power up" rule is not broken.

## 6. Not checked
- Fit of the real jack, plug, cable and case. RF behaviour and hum. How the RRC filters its MIC input.
- The strap wiring in the owner's RRC, and the owner's microphone.
- Stock and prices today (the LCSC pages did not show them to my reader).
- The STEP file and the pictures in rev4/pictures against the present board.

Sources: farnell.com/datasheets/1914870.pdf (Amphenol); rigpix.com/kenwood/ts480_service.pdf; qsl.net/w8rid RemoteRig RRC1258-MkII manual A33; LCSC data sheets C86578 (Connfly) and C471519 (JST).
