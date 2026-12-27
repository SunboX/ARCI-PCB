# Rev 4: five new boards around the main board

**Drafts, 26 Dec 2026. Do not order any of them yet.** None has been ordered or built. All pass the KiCad 10 checks (ERC and DRC). Try the mic board with the real jack and plug before you order.

Open the `.kicad_pro` file in KiCad 10, or look at the PDF. In KiCad, press Alt+3 in the board window for the 3D view.

| Board | Step | Size, mm | KiCad project | Schematic | 3D model |
|---|---|---|---|---|---|
| Rear board, rev 4 draft | 1 | 150 x 25, 4 layers | [rear_io.kicad_pro](rear_io/kicad/rear_io.kicad_pro) | [PDF](rear_io/pdf/rear_io_schematic.pdf) | [STEP](rear_io/step/rear_io.step) |
| Left keys, rev E draft | 2 | 30 x 62 | [KeyL.kicad_pro](KeyL/kicad/KeyL.kicad_pro) | [PDF](KeyL/pdf/KeyL_revE_DRAFT_schematic.pdf) | [STEP](KeyL/step/KeyL_revE_DRAFT.step) |
| Right keys, rev D draft | 2 | 45.5 x 54.6 | [KeyR.kicad_pro](KeyR/kicad/KeyR.kicad_pro) | [PDF](KeyR/pdf/KeyR_revD_DRAFT_schematic.pdf) | [STEP](KeyR/step/KeyR_revD_DRAFT.step) |
| Knob board, rev C draft, knobs 30 apart. **Paper test first** | 2 | 21 x 103.7 | [enc3_v30.kicad_pro](encoders_V30/kicad/enc3_v30.kicad_pro) | [PDF](encoders_V30/pdf/enc3_v30_revC_DRAFT_schematic.pdf) | [STEP](encoders_V30/step/enc3_v30_revC_DRAFT.step) |
| Mic board, front, rev C draft | 2 | 37.4 x 23.1 with its two ears | [mic_jack.kicad_pro](mic/kicad/mic_jack.kicad_pro) | [PDF](mic/pdf/mic_jack_schematic_DRAFT.pdf) | [STEP](mic/step/mic_jack_revC_DRAFT.step) |

**Optional audio board, draft B:** hand mic, PTT and key straight to the display board. 53 x 25 mm. The parts are placed, but there are no tracks yet. See [DESIGN.md](audio/DESIGN.md), [audio.kicad_pro](audio/kicad/audio.kicad_pro), the [schematic](audio/pdf/audio_schematic_DRAFT.pdf) and the [picture](pictures/board_audio_3d.png).

The STEP files of the present drafts are not in git yet, because they contain 3D models from part makers. See [TODO.md](../TODO.md).

The F1 to F6 board stays as it is. The main board gets one short wire for the status light, see [MAIN_BOARD_WIRE.md](KeyL/MAIN_BOARD_WIRE.md).

The left key board has a status LED (WS2812B-Mini-V6) left of POWER. Test one loose LED at 3.3 V and 3.1 V before you order the board.

## Sockets

| Name on the rear plate | Type | Goes to |
|---|---|---|
| RADIO 6-PIN | RJ12, 6 pins. The only RJ12 in the unit | COM0 of the RRC-1258 |
| COM1, option | DE-9 | COM port of a TS-590, or COM1 of the RRC-1258. Not needed when all goes over COM0 |
| MIC | RJ45. Not a network socket: never connect it to a network switch | MIC of the RRC-1258 |
| MIC, on the front | RJ45 | your microphone, Kenwood pin order only |

An RJ12 plug also goes into any RJ45 socket. So never put the COM0 cable into a MIC socket: it brings 8 V to a microphone line.

## Rear board

![Rear board](pictures/board_rear_top.png)
![Rear board in 3D](pictures/board_rear_3d.png)

**Rev 4, draft, not for order.** It holds the fixes from the review of rev 2 and passes the checks in KiCad. It fits in the 3D model of the case, if the pins of H9 and H10 are cut short. The factory files are in [DRAFT_NOT_FOR_ORDER](rear_io/fab/DRAFT_NOT_FOR_ORDER). Rev 1, 2 and 3 were never ordered. New since rev 1:

- **H10, PTT:** 8-pin JST PHD header with all eight microphone wires. Now only pins 1 and 2 are used, for a PTT switch in parallel with the PTT of the microphone: pin 1 is PTT (MIC5), pin 2 is the microphone ground (MIC6), not GND. D6 limits a static voltage between the two lines. The other pins are for a later audio board. **The pin order is not the same as at H8**, see the table.
- **Never use the RRC-1258 and an audio board on H10 at the same time.**
- **H9, speaker link:** 2x2 header. Put one jumper cap on pins 1-2 and one on pins 3-4. Without the caps the speaker is silent. Caps on 1-3 and 2-4 swap + and - of the speaker. For a later module take both caps off: module input = pins 1 and 4 (from the radio), output = pins 2 and 3 (to the speaker and phones).
- **H4, spare USB port:** data only, for use inside the case. Pin 1 has no 5 V, because its limiter (U6, R11, R14, C11, C12) is not fitted. A module there needs its own 5 V.
- **5 V limits:** main board 0.55 to 0.67 A (R12 43k), display 1.34 to 1.52 A (R13 18k). Together at most about 2.2 A, so the source switch U3 stays under its 2.5 A. With the third limiter fitted it would be 2.49 A. Never make one of these resistors smaller.
- **COM1 (RS-232) is an option:** J104, U10 and C21 to C25. The factory lists come in two pairs: the normal ones without COM1, and `WITH_COM1`. JP1: 2-3 = answers from COM0, 1-2 = answers from COM1.
- **R29 and R34, both 0 ohm, are fitted:** R29 sends the commands to COM1. R34 is new and holds RTS (pin 7) on, or a TS-590 does not answer. Not tried with a real radio yet.
- **Warning for an RRC-1258 in mode 7** (commands on COM0, answers on COM1): take R29 off, or leave wire 3 of the cable open. In this mode the RRC also passes on what arrives on COM1, so the radio would get each command twice.
- **Soldered by hand:** only the plugs and jacks with pins through the board. JLCPCB fits all surface-mount parts, the two USB-C jacks too.

| H10 pin | MIC contact | Use |
|---|---|---|
| 1 | 5 | PTT |
| 2 | 6 | ground of the radio unit |
| 3 | 3 | microphone |
| 4 | 4 | microphone return |
| 5 | 1 | DOWN |
| 6 | 2 | not known yet, measure it |
| 7 | 7 | 8 V |
| 8 | 8 | UP |

**Cut the pins of H9 and H10 after soldering.** The board lies flat on the rear bracket. The pins there may stick out at most 1.4 mm below the board, solder included. The bracket gets pockets at these two places.

H9 is under the plug of the F-key board, with 16.5 mm free height. The caps fit. A normal long jumper wire plug does not.

## Left and right keys

![Left keys](pictures/board_KeyL_top.png)
![Right keys](pictures/board_KeyR_top.png)

Both key boards fit in the 3D model of the case. The GND areas on the front and back are joined by extra vias: 8 on KeyR, 9 on KeyL.

## Knob board

Three double encoders, 30 apart, 21 x 103.7 mm. Do two tests from [BUILD.md](https://github.com/stianeklund/ARCI-Enclosure/blob/rev4-proposal/rev4/BUILD.md) before you order it: the knob places on paper (0.2), and which shaft of the encoder is A1/B1 (0.4).

It has three plugs because your main board has three: J4 (10 pins) carries SHIFT/WIDTH and AF/RF. J5 (6 pins) carries the 3.3 V supply and MULTI. J17 (6 pins) carries only RIT. J5 and J17 have the same plug: do not swap them. The board shows the ribbon numbers, 13 for J5 and 14 for J17.

**Rev C, draft, not for order.** New since rev B: C13 and C14 are farther from the screw heads. It fits in the 3D model of the case. Rev A and rev B were never ordered. New since rev A: new track layout with 15 vias instead of 138, all three knobs drawn the same way. MULTI goes only over J5. Pull-ups 2.2k instead of 10k. Screw holes 2.9 instead of 2.7. R321, R322, R323 and R331 are gone. The factory files are in [DRAFT_NOT_FOR_ORDER](encoders_V30/fab/DRAFT_NOT_FOR_ORDER).

![Knob board, front](pictures/board_encoders_V30_front.png)
![Knob board, back](pictures/board_encoders_V30_back.png)

## Mic board

**Rev C, draft, not for order. Kenwood pin order only; other radios need an adapter.** New since rev B: plug J2 is 1.1 mm further from the jack, solder jumper JP1 is gone, new tracks, 1 via instead of 16. It fits in the 3D model of the case. The factory files are in [DRAFT_NOT_FOR_ORDER](mic/fab/DRAFT_NOT_FOR_ORDER).

![Mic board, front](pictures/board_mic_front.png)
![Mic board, back](pictures/board_mic_back.png)

## Versions and orders

- This folder is the only place where these boards are edited. The case, the build guide and the parts list with prices are in [ARCI-Enclosure](https://github.com/stianeklund/ARCI-Enclosure/blob/rev4-proposal/rev4/BUILD.md).
- The main board is in [../ARCI](../ARCI). Its connectors must fit these boards.
- When a board is ordered, tag that commit with board and revision, for example `KeyL-rev-D`.
- Do not upload the `kicad` and `pdf` folders to the factory. Files in `DRAFT_NOT_FOR_ORDER` must not be uploaded at all yet.
