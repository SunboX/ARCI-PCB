# What to order at JLCPCB

One place for each board: its own `fab` folder. **Upload only the files in the table.** All other files are for you.

| Board | Folder | 1. Gerber file | 2. BOM | 3. CPL (positions) |
|---|---|---|---|---|
| **Rear board** (USB, KEY, PTT) | [rear_io_simple/fab](rear_io_simple/fab) | `rear_io_simple_rev4S_gerbers.zip` | `rear_io_simple_rev4S_bom_jlc.csv` | `rear_io_simple_rev4S_cpl_jlc.csv` |
| **Left keys** | [KeyL/fab](KeyL/fab) | `KeyL_revE_gerbers.zip` | `KeyL_revE_BOM_for_JLC.csv` | `KeyL_revE_positions_for_JLC.csv` |
| **Right keys** | [KeyR/fab](KeyR/fab) | `KeyR_revD_gerbers.zip` | `KeyR_revD_BOM_for_JLC.csv` | `KeyR_revD_positions_for_JLC.csv` |
| **Knob board** (two knobs, V37) | [encoders_V37/fab](encoders_V37/fab) | `enc2_v37_revA_gerber.zip` | `enc2_v37_revA_bom_jlc.csv` | `enc2_v37_revA_cpl_jlc.csv` |
| **Front mic jack board**, only with a hand microphone | [mic/fab](mic/fab) | `mic_jack_revC_gerbers.zip` | none, bare board | none |

**Do not order:** `old` (the earlier knob board with three encoders and the first audio board draft), `rear_io`, `openrrc_core` and `openrrc_interface`. They are old, parked or drafts.

The folders `fab/not_for_upload` hold the full parts lists, with the parts that you buy and solder yourself. The list for the rear board is `rear_io_simple_rev4S_hand_solder.csv`.

## Settings

| | Rear board | Key, knob and mic boards |
|---|---|---|
| Layers | 4, stack-up JLC04161H-7628 | 2 |
| Thickness | 1.6 mm | 1.6 mm |
| Surface | LeadFree HASL | LeadFree HASL |
| Boards made (PCB Qty) | 5 | 5 |
| Boards with parts (PCBA Qty) | 2 is the smallest | 2 is the smallest. The parts cost much more with 5 |
| Assembly | Economic, **top** | Keys: Economic, **top**. Knobs: Economic, **bottom**. Mic: none |

For the rear board follow [ORDER_NOTES.txt](rear_io_simple/fab/ORDER_NOTES.txt). It also has the text for the factory. Put all boards in one cart to pay shipping once.

## Check before you pay

| Board | Check |
|---|---|
| All with parts | Look at every part in the placement preview |
| KeyL, KeyR | Hold a real key cap on the 1:1 print in the `pdf` folder. In the preview: the line of each diode is at the closed white line, and the legs of each switch are on the pads at its **top and bottom** |
| KeyL | The status LED D11 is left off the lists on purpose: JLCPCB does not fit it in an Economic order. Fit it by hand, after its bench test at 3.3 V and 3.1 V. The keys work without it |
| Knob board | Encoder holes: checked on 29 December 2026. The owner's EC11EBB24C03 fit the old `AF_RF_Encoder_PCB`, and all 10 holes of each encoder on V37 have the same places and sizes. Still open for the knobs and the front: [BUILD.md](https://github.com/stianeklund/ARCI-Enclosure/blob/rev4-proposal/rev4/BUILD.md), 0.2, 0.4 and 0.6 |
| Mic jack board | Hold the real jack and the plug on the 1:1 print |

**Key switches: from JLCPCB or by hand.** To solder them yourself, take the tick off the line `TL3301SPF160QG` in the BOM step of KeyL and KeyR. JLCPCB then fits only the small parts. Buy 25 (21 and 4 spare), E-Switch TL3301SPF160QG, DigiKey EG1869CT-ND. The switch has no guide pins and the front leaves less than 0.2 mm round each key cap: solder one leg of each, put the caps on, try the boards in the front or the corner test piece, and only then solder the other legs.

**LED D11:** Worldsemi WS2812B-Mini-V6, LCSC C52941386. Take exactly this one: the pads and the pin order are made for the V6, and older types ask for more than 3.3 V. Buy 5. JLCPCB does not send loose parts, so it is an LCSC order. Moist LEDs can crack from the heat: dry loose ones for 4 hours at 120 degrees before hot air (data sheet).

**Parts to buy yourself**, for one set of key boards. Pick **one** list from [parts_to_buy](parts_to_buy):

| File | When |
|---|---|
| `digikey_1_JLC_fits_small_parts.csv` | JLCPCB fits the diodes, resistors and C1. You solder the switches |
| `digikey_2_solder_everything.csv` | Bare KeyL and KeyR boards. Has everything of list 1 too |
| `lcsc_everything.csv` | Bare KeyL and KeyR boards, all from LCSC. Has the LED, which DigiKey does not sell, the box headers of the key and knob boards and the two jacks of the rear board. **No key caps:** LCSC had no black ones on 29 December 2026. Use the old ones or DigiKey |

**When the parts arrive:** print [what_goes_where.pdf](parts_to_buy/what_goes_where.pdf). It gives each bag of the LCSC list a number, and shows with one picture per board where each number goes. Careful: R4 is 330 ohm on KeyL and 1k on KeyR, and D11 is the LED on KeyL and a plain diode on KeyR.

You solder these yourself: the box headers and key caps on the key boards, the box headers and both encoders on the knob board, the jack and the plug on the mic board.

**Checked on 29 December 2026:** all gerber files are equal to a new export from the present KiCad boards (exported with "subtract soldermask from silkscreen", the mic board without it). The positions of KeyL, KeyR and the knob board are equal to the boards. ERC and DRC of these four boards: no errors.
