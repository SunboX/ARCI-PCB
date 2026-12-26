# Rev 4: five new boards around the main board

**Drafts, 26 Dec 2026. Do not order any of them yet.** None has been ordered or built. All pass the KiCad 10 checks (ERC and DRC), with one known point on the mic board: a shield pad of the jack is 0.53 mm under the edge of the plug. Solder the plug first, then the jack, and try this with real parts before you order.

Open the `.kicad_pro` file in KiCad 10, or look at the PDF. In KiCad, press Alt+3 in the board window for the 3D view.

| Board | Step | Size, mm | KiCad project | Schematic | 3D model |
|---|---|---|---|---|---|
| Rear board | 1 | 150 x 25, 4 layers | [rear_io.kicad_pro](rear_io/kicad/rear_io.kicad_pro) | [PDF](rear_io/pdf/rear_io_schematic.pdf) | [STEP](rear_io/step/rear_io.step) |
| Left keys, rev D draft | 2 | 30 x 62 | [KeyL.kicad_pro](KeyL/kicad/KeyL.kicad_pro) | [PDF](KeyL/pdf/KeyL_revD_DRAFT_schematic.pdf) | [STEP](KeyL/step/KeyL_revD_DRAFT.step) |
| Right keys | 2 | 45.5 x 54.6 | [KeyR.kicad_pro](KeyR/kicad/KeyR.kicad_pro) | [PDF](KeyR/pdf/KeyR%20schematic.pdf) | [STEP](KeyR/step/KeyR.step) |
| Knob board, knobs 30 apart. **Paper test first** | 2 | 21 x 103.7 | [enc3_v30.kicad_pro](encoders_V30/kicad/enc3_v30.kicad_pro) | [PDF](encoders_V30/pdf/enc3_v30_schematic.pdf) | [STEP](encoders_V30/step/enc3_v30.step) |
| Mic board, front, rev B draft | 2 | 37.4 x 23.1 with its two ears | [mic_jack.kicad_pro](mic/kicad/mic_jack.kicad_pro) | [PDF](mic/pdf/mic_jack_schematic_DRAFT.pdf) | [STEP](mic/step/mic_jack_revB_DRAFT.step) |

The F1 to F6 board stays as it is. The main board gets one short wire for the status light, see [MAIN_BOARD_WIRE.md](KeyL/MAIN_BOARD_WIRE.md).

The left key board has a status LED (WS2812B-Mini-V6) left of POWER. Test one loose LED at 3.3 V and 3.1 V before you order the board.

## Sockets

| Name on the rear plate | Type | Goes to |
|---|---|---|
| RADIO 6-PIN | RJ12, 6 pins. The only RJ12 in the unit | COM0 of the RRC-1258 |
| COM1 | DE-9 | COM1 of the RRC-1258 |
| MIC 8-PIN NOT LAN | RJ45 | MIC of the RRC-1258 |
| MIC, on the front | RJ45 | your microphone |

An RJ12 plug also goes into any RJ45 socket. So never put the COM0 cable into a MIC socket: it brings 8 V to a microphone line.

## Rear board

![Rear board](pictures/board_rear_top.png)
![Rear board in 3D](pictures/board_rear_3d.png)

## Left and right keys

![Left keys](pictures/board_KeyL_top.png)
![Right keys](pictures/board_KeyR_top.png)

## Knob board

Three double encoders, 30 apart, 21 x 103.7 mm. Do two tests from [BUILD.md](https://github.com/stianeklund/ARCI-Enclosure/blob/rev4-proposal/rev4/BUILD.md) before you order it: the knob places on paper (0.2), and which shaft of the encoder is A1/B1 (0.4).

It has three plugs because your main board has three: J4 (10 pins) carries two double knobs, J17 (6 pins) the third one, J5 (6 pins) the 3.3 V supply.

![Knob board, front](pictures/board_encoders_V30_front.png)
![Knob board, back](pictures/board_encoders_V30_back.png)

## Mic board

![Mic board](pictures/board_mic_front.png)

## Versions and orders

- This folder is the only place where these boards are edited. The case, the build guide and the parts list with prices are in [ARCI-Enclosure](https://github.com/stianeklund/ARCI-Enclosure/blob/rev4-proposal/rev4/BUILD.md).
- The main board is in [../ARCI](../ARCI). Its connectors must fit these boards.
- When a board is ordered, tag that commit with board and revision, for example `KeyL-rev-D`.
- Do not upload the `kicad` and `pdf` folders to the factory. Files in `DRAFT_NOT_FOR_ORDER` must not be uploaded at all yet.
