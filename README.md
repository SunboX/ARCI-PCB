# ARCI (Amateur Radio Control Interface) PCB

This is the 1.1 revision of the ARCI PCB. It's also my first ever attempt at creating a board with a surface mount ESP32. 
I opted fo the ESP32-S3-WROOM-1U. This allowed me to not have to worry too much about having to deal with the cutout for the strip antenna. 
Since this board was to be mounted in an enclosure anyways, I wanted to be able to hook up an external antenna.

First revision had some mistakes such as D+ and D- from the UART chip being labeled wrong, along with a few other minor mistakes.
Try to avoid using global labels everywhere in KiCad, it will fool you and the DRC. :P

The PCB is a 4 layer board that is designed to piggy back on the Sunton ESP32-8048S050C 5" display.

The firmware is called ARCI, which emulates a Kenwood TS‑590SG. It's purpose is to serve as a CAT command router, interface and middleman between the radio (or RemoteRig) and a PC or control interface. 
In my specific case it's used as an interface between a RemoteRig RRC-1258 and my computer where the PCB is hooked up to buttons and encoders for VFO control, AF/RF gain, band selection etc.

![ARCI](docs/ARCI-board-render.jpg)

## KiCad projects

- `ARCI/ARCI-SMT.kicad_pro` - main SMT board project.
- `ARCI/ARCI-Breakout.kicad_pro` - breakout variant (this can be mostly ignored, I stopped working on this and made the SMT variant which was produced)
- Custom symbols/footprints live in `ARCI/ARCI-eagle-import.kicad_sym` and `ARCI/Library.pretty/`.
- `rev4/` - five new boards around the main board (keys, encoders, microphone, rear connectors). Not ordered yet, see [rev4/README.md](rev4/README.md).

## Hardware

- MCU: ESP32-S3 module
- USB: 2x USB-C with ESD protection; native USB D+/D- routed to the ESP32-S3 for CDC
- USB to UART is CH340C but I also experimented with CH340C (currently DNP)

ARCI and it's enclosure is effectively a "radio without the RF", meaning we need quite a bit of IO:

I2C stuff:

- TCA9548A is used for i2c muxing
- 2x TCA8418 keypad controller's (these are really handy IMO, simplifies the design a lot)
- Separate PCF8575 16‑bit I/O expander (primarily used as to hook up encoders)

Power: 

- 3.3 V LDO (TLV1117LV33, input 6 V at most; AMS1117-3.3 on the first boards) present on the ESP32-S3 module sheet.
- PCB stackup: 4-layer FR-4, 1.56 mm thickness.
- Board outline: ARCI-SMT is ~137.0 mm x 84.0 mm; ARCI-Breakout is ~136.7 mm x 84.0 mm; meant to piggy back a Sunton ESP32-8048S050C 5" display.

## Board renders

### ARCI-SMT

![ARCI-SMT top](docs/arci-smt-top.svg)
![ARCI-SMT bottom](docs/arci-smt-bottom.svg)

## 3D models (ARCI-SMT)

- STEP: `docs/arci-smt.step`
- GLB: `docs/arci-smt.glb`

Both were exported from the present board on 29 Dec 2026. Five parts show only their pads, because their models came from part makers: U2 (ESP32-S3 module), U7 and U8 (TCA8418), J1 and J2 (USB-C).

## Connectors & I/O highlights

- UART headers labeled for radio and display: `UART1 (Radio)` and `UART2 (Display)`.
- Encoder connectors for VFO, multi-encoder, and generic encoder inputs.
- Switch matrix connectors for left/right key matrices and an F‑button matrix.
- I/O interrupt connector plus spare I/O headers for the PCF8575 and TCA8418.

## Connector pinout (from `ARCI/connectors.kicad_sch`)

### J3 - VFO Encoder

From the ARCI-SMT layout. Text on the board upright, USB-C sockets on the left: pin 4 is next to the printed `J3`, pin 1 is at the J16 end. Wire colours are those of the Nidec RMS20-250-201-1. No protection on the board: check the plug before you connect it.

| Pin | Signal | ESP32-S3 | Encoder wire |
| --- | --- | --- | --- |
| 1 | +3.3V | - | red |
| 2 | VFO Enc A | GPIO2 | white |
| 3 | VFO Enc B | GPIO1 | brown |
| 4 | GND | - | black |

### J4 - Encoder Connector

| Pin | Net |
| --- | --- |
| 1 | ENC 1 D1 |
| 2 | ENC 1 B2 |
| 3 | ENC 1 B1 |
| 4 | ENC 1 A2 |
| 5 | ENC 1 A1 |
| 6 | ENC 2 A1 |
| 7 | ENC 2 A2 |
| 8 | ENC 2 B1 |
| 9 | ENC 2 B2 |
| 10 | ENC 2 D1 |

### J5 - Multi Encoder Connector

| Pin | Net |
| --- | --- |
| 1 | Multi-Knob CLK |
| 2 | Multi-Knob SW |
| 3 | GND |
| 4 | +3.3V |
| 5 | Multi-Knob DT |
| 6 | NC/unnamed |

### J6 - Right Switch Matrix Connector

| Pin | Net |
| --- | --- |
| 1 | R1_Right |
| 2 | C1_Right |
| 3 | R2_Right |
| 4 | C2_Right |
| 5 | R3_Right |
| 6 | C3_Right |
| 7 | R4_Right |
| 8 | NC/unnamed |
| 9 | GND |
| 10 | +3.3V |

### J7 - Left Switch Matrix Connector

| Pin | Net |
| --- | --- |
| 1 | R1_Left |
| 2 | C1_Left |
| 3 | R2_Left |
| 4 | C2_Left |
| 5 | R3_Left |
| 6 | +3.3V |
| 7 | R4_Left |
| 8 | NC/unnamed |
| 9 | GND |
| 10 | R5_Left |

### J8 - I/O Interrupts Connector

| Pin | Net |
| --- | --- |
| 1 | TCA2_INT |
| 2 | PCF8575 INT |
| 3 | GND |
| 4 | +3.3V |
| 5 | TCA1_INT |
| 6 | NC/unnamed |

### J9 - F Button Switch Matrix Connector

| Pin | Net |
| --- | --- |
| 1 | R2_F |
| 2 | R3_F3 |
| 3 | GND |
| 4 | NC/unnamed |
| 5 | C2_F |
| 6 | NC/unnamed |
| 7 | C1_F |
| 8 | NC/unnamed |

### J10 - Conn_01x06

| Pin | Net |
| --- | --- |
| 1 | GND |
| 2 | GPIO40 |
| 3 | GPIO39 |
| 4 | not connected |
| 5 | not connected |
| 6 | not connected |

From the ARCI-SMT layout. Pins 4 to 6 went to GPIO35 to GPIO37 on the first boards. The ESP32-S3 module N16R8 uses those three pins for its own memory, so they are no longer connected.

### J11 - UART1 (Radio)

From the ARCI-SMT layout. Text on the board upright, USB-C sockets on the left: pin 3 is next to the printed `J11`. **5 V TTL** signals for the TTL port of the radio, through the buffers U11 and U12. Never connect RS-232 to them. The first boards have no buffers: there the signals are 3.3 V and go straight to the ESP32-S3.

| Pin | Signal | ESP32-S3 |
| --- | --- | --- |
| 1 | GND | - |
| 2 | UART1 TX (output) | GPIO17 |
| 3 | UART1 RX (input) | GPIO18 |

### J12 - Conn_01x05

| Pin | Net |
| --- | --- |
| 1 | GPIO4 |
| 2 | GPIO5 |
| 3 | GPIO6 |
| 4 | GPIO7 |
| 5 | GND |

### J13 - UART2 (Display)

From the ARCI-SMT layout. Text on the board upright, USB-C sockets on the left: pin 1 is next to the printed `J13`. 3.3 V signals, never connect RS-232 to them.

| Pin | Signal | ESP32-S3 |
| --- | --- | --- |
| 1 | GND | - |
| 2 | UART2 RX (input) | GPIO11 |
| 3 | UART2 TX (output) | GPIO12 |

### J14 - Conn_01x06

| Pin | Net |
| --- | --- |
| 1 | GPIO46 |
| 2 | GPIO9 |
| 3 | GPIO10 |
| 4 | GPIO8 |
| 5 | GND |
| 6 | NC/unnamed |

### J15 - Conn_01x04

| Pin | Net |
| --- | --- |
| 1 | GPIO48 |
| 2 | GPIO47 |
| 3 | GND |
| 4 | NC/unnamed |

## Notes

- Connector pinout tables reflect schematic net labels verbatim (for example, `GPI40` appears as labeled).

## License

GNU General Public License v3.0 or later

### Symbols and footprints from others

- [KiCad libraries](https://www.kicad.org/libraries/license/): most parts. CC BY-SA 4.0 with the KiCad exception.
- [SnapEDA / SnapMagic](https://support.snapmagic.com/en/articles/2957814-what-is-the-license-for-symbols-and-footprints): the key switches TL3301 and TL1105, the TCA8418RTWR and the USB-C socket TYPE-C-31-M-12. CC BY-SA 4.0 with the Design Exception 1.0.
- The ESP32-S3 module: [Espressif KiCad library](https://github.com/espressif/kicad-libraries).
- The older ARCI-Breakout board and parts of the main board schematic: symbols and breakout footprints from Adafruit.
