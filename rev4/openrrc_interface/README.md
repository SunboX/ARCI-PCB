# OpenRRC interface board (draft C)

> **PARKED since 29 Dec 2026. This board is not for ARCI.** It is the old split design. ARCI uses the separate board [openrrc_core](../openrrc_core/README.md) and nothing is sawn. Ignore any text below about sawing off the core for ARCI.
>
> **Do not fix, improve or order this board** unless a standalone radio panel project (for example TM-V71A) is started and Stian has said so. Changes to the core go into `openrrc_core` only. Before this board is used again, copy the core from there and review the whole board.

![Top](pictures/openrrc_interface_top.png)
![3D view](pictures/openrrc_interface_3d.png)

**Draft C of 29 Dec 2026, not for order. Nobody has built or powered it.** All numbers are from data sheets and calculation. Nothing is measured.

**What may be built first:** only the core, as the separate board [openrrc_core](../openrrc_core/README.md), once its open points are closed. **The standalone build with section B is not released.** The reasons:

- The current of the radio panel is not known.
- The current for the panel goes through the USB plug and the power path of the P4 board. What that path can carry is not checked.
- A short in the panel or its cable can restart the P4.
- The new voltage limit of the panel supply is calculated, not tested. What voltage the panel can take is not known. See "Panel supply".

Together with a bought ESP32-P4 board (Waveshare ESP32-P4-WIFI6 or ESP32-P4-ETH, "the P4") this board does the job of a small RRC-1258: hand mic, PTT, key, and the supply and serial line for a radio front panel. It is one board, 53 x 82 x 1.6 mm, 2 layers, in two sections:

| Section | Size | What is on it | Used in |
|---|---|---|---|
| A, core | 53 x 25 mm | mic input, second ES8311 codec (address 0x19), mic voltage, 8 V for the MC-59, PTT, UP, DOWN | standalone (ARCI: `openrrc_core`) |
| B, radio | 53 x 56 mm | panel supply, radio serial, one open-drain output, jacks for mic, PTT and key | standalone only |

The 1 mm between the sections is lost when you cut. **No copper crosses the cut line.** The sections are joined only by ten short bare wires that you solder yourself, LK1 to LK10.

Changed since draft B:

- **The panel supply has a voltage limit of its own** (D113, Q102, R119 to R121). See "Panel supply".
- All parts and tracks round U102 are placed again.
- The static clamps of the mic socket sit right behind J103. PTT has one there too (D114, new).
- Section A has the layout of `openrrc_core`. Only C16 sits differently, to make room for LK10.

Changed since draft A: the mic socket J103 was turned the wrong way and is now right. DOT and DASH have their own pull-ups. J3 pin 1 is not connected any more. The mic socket has static protection for MIC, UP and DOWN. The output capacitor of the 8 V step-up sits next to its diode.

## For ARCI use the small board

**ARCI has its own board now: [openrrc_core](../openrrc_core/README.md)**, 53 x 25 mm, only the core, draft A of 29 Dec 2026. Nothing has to be sawn. This board is the standalone design. Uncut it is about 30 mm too long for the planned place in the ARCI case.

What is still open for the small board is in its own README.

The circuit of the core is the same on both boards. While this board is parked, changes go into `openrrc_core` only.

### Layout of this board, measured in the board file

| | Draft B | Draft C |
|---|---|---|
| U102, panel step-up: fast current loop | 26.6 mm | 16.1 mm (goal 20 mm), all on the top side |
| U102: feedback net, all branches | 22.2 mm | 9.1 mm |
| U5, 8 V step-up: fast current loop | 19.2 mm | 13.7 mm |
| U5: feedback net, all branches | 10.0 mm | 3.9 mm |
| Track from J1 to the static clamp: PTT / DOWN / UP | 30.5 / 17.7 / 35.7 mm | 7.7 / 3.7 / 9.8 mm |
| Mic socket J103: PTT clamp | only at J104, 30 mm away | D114, 10 mm from the pins |

Still open:

- MIC, MIC GND and 8 V run on from J1 to the wire links, about 15, 12 and 29 mm. With empty links these are dead ends. The core board does not have them.
- The reasons at the top of this page, and everything under "Not verified".

## Two ways to use it

**In ARCI.** Use [openrrc_core](../openrrc_core/README.md), not this board. Sawing this board along the printed line gives the same circuit, plugs, holes and size, but the short tracks to LK1 to LK10 stay on it. In both cases: J1 takes the lead from the front mic board. J3 takes a 1 to 1 lead from H11 on `rear_io_simple`. J2 goes to the P4. Do not fit LK1 to LK10. No pin rows or sockets on the P4: solder the wires into its holes. **The pin order of J2 is not the one of that draft.** Use the table below.

**Standalone.** Do not cut. Solder ten bare wires, 0.6 to 0.8 mm, into LK1 to LK10, 5 mm straight across. Fit J101 to J105. J1 and J3 can stay empty. There are four M2.5 holes. The P4 sits beside the board on its own standoffs, joined by leads A and B. Here you may use sockets on the P4. Keep both leads 200 mm or shorter.

### Cutting

Only needed if you want a core from this board. For ARCI use `openrrc_core`.

**Never score and snap this board, and do not bend it.** Bending a board with parts on it can crack ceramic capacitors and solder joints, often without a visible mark.

1. Cut before you solder the plugs.
2. Support the board flat and close to the line on both sides, so that neither half can drop or bend.
3. Saw along the printed line with a fine saw and light pressure. Stay on the section B side of the line.
4. File the core to 25.0 mm. The nearest copper is 0.4 mm from that edge, so do not file further.
5. Wear a dust mask: the dust is glass fibre. Clean all dust off the board and the table.

The cut edge must show no copper.

## Plugs

### J2, lead A to the P4 (JST PHD 2x10, 2.0 mm)

| Pin | Name | Pin | Name |
|---|---|---|---|
| 1 | DASH | 2 | DOT |
| 3 | UP | 4 | PTT |
| 5 | GND | 6 | DOWN |
| 7 | CODEC_WS | 8 | CODEC_DOUT |
| 9 | GND | 10 | CODEC_BCLK |
| 11 | CODEC_MCLK | 12 | 3.3 V from the P4 |
| 13 | GND | 14 | SCL |
| 15 | SDA | 16 | BIAS_EN_N |
| 17 | GND | 18 | V8_EN |
| 19 | GND | 20 | 5 V from the P4 |

### J101, lead B to the P4 (JST XH 8-pin, 2.5 mm)

1 5 V, 2 GND, 3 GND, 4 3.3 V from the P4, 5 RADIO_TX (from the P4), 6 RADIO_RX (to the P4), 7 PANEL_EN, 8 OD_EN. Pins 1 to 3 carry up to 1.4 A: use 0.5 mm² (AWG 20 to 22).

### J102, radio plug (JST XH 6-pin, 2.5 mm)

| Pin | Name | Use |
|---|---|---|
| 1 | VPANEL | 8, 9 or 10 V to the panel |
| 2 | GND | |
| 3 | TX | data from this board to the panel or radio |
| 4 | RX | data from the panel or radio to this board |
| 5 | OD | open-drain output, for PTT or a power key. At most 12 V and 50 mA |
| 6 | AUX | goes only to the wire hole AUX (TP101) |

### J1, mic lead (PHD 2x5) and J103, mic socket (RJ45), Kenwood order

| Contact | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | J1: 9, 10 |
|---|---|---|---|---|---|---|---|---|---|
| Use | DOWN | not used | MIC | MIC GND | PTT | GND | 8 V, switched | UP | GND |

Other mics need an adapter.

### J3 (JST PH 5-pin, same order as H11), J104 and J105

J3: 1 not connected, 2 PTT, 3 DOT, 4 DASH, 5 GND. The lead must go 1 to 1. **Turned round, DASH works as PTT.** Check the lead with a meter first.

J104 PTT: tip and sleeve. J105 KEY: tip DOT, ring DASH, sleeve GND. Straight key: tip and sleeve. A mono plug closes DASH all the time, so the firmware must then ignore DASH. Contacts only, never a voltage.

### Wire links

LK1 DASH, LK2 DOT, LK3 GND, LK4 8 V, LK5 UP, LK6 PTT, LK7 GND, LK8 MIC, LK9 MIC GND, LK10 DOWN. LK1 is nearest to the J101 side.

## Straps

| JP1 | JP2 | Panel voltage | Lowest to highest |
|---|---|---|---|
| open | open | 8.1 V | 7.8 to 8.4 V |
| **joined (as made)** | **open** | **8.85 V ("9 V")** | 8.5 to 9.2 V |
| joined | joined | 9.6 V ("10 V") | 9.2 to 9.98 V |

JP2 alone also gives 8.85 V. An open strap always gives the lower voltage. The top setting is 9.6 V and not 10 V on purpose, so that the worst case stays below 10 V.

JP3 sets the level of the radio serial line: 5 V (as made) or 3.3 V. Cut the bridge on the 5V side first, then join the 3V3 side.

## Suggested P4 pins

The board does not care which pins you use. The firmware decides. This is the only table with pin numbers. It is a suggestion for both boards. Nothing in the firmware has been changed.

**Both columns use the same header holes, so the same leads fit both boards.** Only the numbers in the firmware differ.

| Name | Header hole | GPIO on P4-WIFI6 | GPIO on P4-ETH | Active | At reset |
|---|---|---|---|---|---|
| DOT | 7 | 28 | 15 | low | pull-up R13 |
| DASH | 6 | 29 | 16 | low | pull-up R14 |
| PTT | 4 | 31 | 18 | low | pull-up R11 |
| UP | 32 | 22 | 22 | low | floats, firmware turns on pull-up |
| DOWN | 34 | 21 | 21 | low | pull-up R12 |
| SDA | 17 | 7 | 7 | | shared, see below |
| SCL | 16 | 8 | 8 | | shared, see below |
| CODEC_MCLK | 1 | 52 | 54 | | |
| CODEC_BCLK | 2 | 51 | 19 | | |
| CODEC_WS | 9 | 50 | 14 | | |
| CODEC_DOUT (codec to P4) | 10 | 49 | 6 | | |
| BIAS_EN_N | 31 | 23 | 23 | **low = on** | off, R6 |
| V8_EN | 35 | 20 | 20 | high = on | off, R21 |
| RADIO_TX | 12 | 4 | 4 | | idle high, R109 |
| RADIO_RX | 11 | 5 | 5 | | idle high, R112 |
| PANEL_EN | 26 | 32 | 32 | high = on | off, R101 |
| OD_EN | 25 | 33 | 33 | high = on | off, R115 |
| 5 V | 39 | VSYS | VCC_5V | | |
| 3.3 V | 36 | 3V3 | 3V3 | | leave hole 37 (3V3_EN) empty |
| GND | 3, 8, 13, 18, 23, 28, 33, 38 | | | | |

**SDA and SCL can go to any free pins too, but these two lines need one pair of pull-ups:**

| I2C pins you use | R19 (SDA) and R20 (SCL) on this board |
|---|---|
| The pins have pull-ups on the P4 board. On both Waveshare boards that is GPIO 7 and 8, with 2.2k | leave both EMPTY, as delivered |
| The pins have no pull-ups on the P4 board | fit both, 2.2k, 0603 (LCSC C4190) |

R19 and R20 go to the 3.3 V of the P4 (J2 pin 12). They are in no parts list. On the board they are marked SCL, SDA and "LEAVE EMPTY". Do not fit them on top of the 2.2k of the P4 board: both together are 1.1k, which takes 3 mA, all that a normal I2C output has to pull low. 2.2k is good for 400 kHz with this lead, 4.7k only for 100 kHz. The pull-ups inside the P4 are too weak for this. On other pins the codec is on its own I2C port, apart from the P4's own codec, and the firmware must be set for that.

**P4-WIFI6:** DOT, DASH, PTT, serial and I2C are the pins of today's client. GPIO 30 (hole 5) stays free for its straight key input. One other build setting of the client uses 32, 33 and 20 for the key: do not use it with this table.

**P4-ETH:** read from Waveshare's schematic, not tried. GPIO 28 to 31 and 49 to 52 belong to the Ethernet part and are not on the header, so the client needs new numbers for DOT, DASH, PTT and the straight key (GPIO 17, hole 5, is free for it). Its own codec is at address 0x18, so 0x19 is free for this board. In the schematic every pin in the table except 7 and 8 goes only to the header. Left out on purpose: 24 and 25 (USB, holes 19 and 20), and 46 to 48 (next to the SD card pins, whose supply can change). GPIO 2, 3, 26 and 27 are spare. The pins that set the start mode (34 to 38) are not on the header.

Lead A in ARCI: H11, J3 and J2 pins 1, 2 and 4 are the same three lines. Run H11 to J3 and take them to the P4 from J2 only.

## PTT, DOT and DASH

Every contact closes to GND. **Low = active.** The mic PTT, the foot switch and H11 are joined to one PTT line. The 74HC14 of the old audio board draft is gone.

PTT, DOT and DASH each have a 10k pull-up behind their **own** diode (R11/D11, R13/D12, R14/D13). So a closed line, or a missing 3.3 V, cannot pull another line low. DOWN has 10k (R12). UP only has the pull-up inside the P4 (about 45k): **the firmware must turn on its pull-ups for all five lines before it reads them.**

The feed from J3 pin 1 to the rear board is removed. It is not needed: R35 on the rear board then has no supply and does nothing.

### Levels, worst case by calculation

The P4 reads low below 0.82 V and high above 2.48 V. Rail 3.2 to 3.4 V, 0.1 kOhm in the contact, cold and warm diodes, P4 pull-up 30 to 60k. The numbers are the same in ARCI (R35 fitted, R37 and R39 empty) and standalone, because both have 1k between contact and P4.

| Line and state | P4 pull-up on | P4 pull-up off |
|---|---|---|
| PTT, DOT, DASH open, at least | 3.1 V | 2.8 V |
| PTT, DOT, DASH closed, at most | 0.40 V | 0.30 V |
| One closed: the other two | stay as open | stay as open |
| All three closed | 0.40 V each | 0.30 V each |
| J2-12 (3.3 V) open: lines open / closed | 3.2 V / 0.12 V | **no defined level** |
| UP open / closed | 3.2 V / 0.12 V | **no defined level** |
| DOWN open / closed | 3.2 V / 0.11 V | 3.2 V / 0 V |
| DOWN pressed on an MC-59 | **0.7 to 0.9 V: doubtful** | 0.6 to 0.8 V: doubtful |

The MC-59 pulls DOWN low through a transistor and a diode, so it does not reach 0 V. That is too close to the 0.82 V limit to promise. It is only the key pad of the MC-59. PTT and MIC are not affected.

**R37 and R39 on `rear_io_simple` must stay empty.** Both of its lists leave them out. With all three (R35, R37, R39) fitted and no supply on H11 pin 1, they join the three lines: closing DOT then pulls PTT to about 1.9 V, which is neither high nor low. If somebody must fit them, H11 pin 1 needs its own wire to 3.3 V of the P4, and a break in that wire brings the fault back.

Timing with the filters: PTT, DOT and DASH are high again about 0.15 ms after release. Use a 5 ms contact filter.

### One open wire

The table assumes firmware pull-ups on.

| Open | Result |
|---|---|
| J2-1, 2, 3, 6 or J3-3, 4 or LK1, 2, 5, 10 | that key or button does nothing |
| J2-4, J3-2, LK6 | that PTT does nothing |
| J2-12, 3.3 V | the codec is dead. DOWN can read pressed. PTT, DOT and DASH stay open and still work |
| J2-20, 5 V | no mic sound, no 8 V. PTT and key work |
| J2-14, 15 | the codec does not answer |
| R19 or R20, when fitted | that I2C line has no pull-up, the codec does not answer |
| J2-7, 8, 10, 11 | no sound or bad sound |
| J2-16 | mic voltage stays off |
| J2-18 | 8 V stays off |
| one GND of J2, of J101, or LK3 or LK7 | still works, there is a second path. Maybe more noise |
| J3-1 | no effect, not connected |
| J3-5 | still works if the rear board also has GND from the P4, else its contacts do nothing |
| J101-1, 5 V | no panel voltage, serial line to the radio off |
| J101-4, 3.3 V | serial off, both shifters go open. RADIO_RX can read low: a break signal, no data |
| J101-5 | TX stays high (R109) |
| J101-6 | RADIO_RX floats: turn on the P4 pull-up |
| J101-7 | panel off |
| J101-8 | OD off |
| J102-1, 5 | no panel voltage, or no OD |
| J102-2, GND | the panel has no return and is off. Stray current goes only through 220R and 1k |
| J102-3, 4 | no data one way. RX stays high (R113) |
| LK4, 8, 9 | no 8 V, no mic, or mic with hum |
| JP1 or JP2 | lower panel voltage |

**So, by calculation, no single open wire gives PTT, keying or panel power, as long as the firmware pull-ups are on.** With them off, two breaks leave a pin without a level: J2-12 (all three lines) and the wire of J2-1, 2 or 4 itself.

### Start-up and power-off

| State | Result |
|---|---|
| P4 in reset, pins floating | panel, 8 V, mic voltage and OD off by resistors. A pin that has the P4's own 45k pull-up on gives only 0.31 V on the enable lines: off |
| P4 runs, firmware has not set the pins | same |
| Contact closed at start | reads as closed. Firmware rule: see all contacts open for 50 ms first |
| Panel off, radio or panel still sends on RX | the shifter blocks. RX passes at most 0.5 mA through R113 into R108 |
| P4 off, 8 to 13 V comes in on VPANEL | D101 blocks it. No current into the 5 V |
| 5 V there, 3.3 V missing | shifters open, PTT not pulled |
| 3.3 V there, 5 V missing | everything off, PTT and key work |
| Short of VPANEL to GND | U101 limits to 1.20 to 1.38 A and then cycles on heat. Pull the plug |

## Panel supply

5 V, U101 (TPS2553, current limit), U102 (MT3608, step-up), D101, J102.

- **The true current of the TM-V71A panel is unknown.** The design assumes 0.3 A at 9 V.
- Limit with R102 = 20k: 1.20 / 1.29 / 1.38 A from 5 V.
- Available at 8.85 V: 1.2 A x 4.4 V x 0.82 / 8.85 V = **0.49 A**. (4.4 V is a low 5 V after the leads and U101. The 82 % is assumed from the data sheet curves.)
- 0.3 A at 8.85 V takes about 0.65 A from 5 V. 
- Voltage: 0.6 V x (1 + 150k / R), with R = 12k, with 120k added for each strap.
- Start: C103 lets the voltage rise at about 1.6 V per ms, so the output capacitors do not hit the limit.
- **Voltage limit, new in draft C.** The MT3608 data sheet names no over-voltage protection. If R103 opens or its feedback pin has a bad joint, U102 can push the output up without control: the chip is made for up to 28 V. Now D113 (10 V Zener, 9.8 to 10.2 V) watches VPANEL directly. When the voltage is too high, Q102 pulls the enable pin of U102 low, and U102 stops until the voltage has fallen again. This does not use the feedback pin.
  - By calculation it acts between **10.0 and 11.1 V**, normally at about 10.5 V. For a moment the voltage can go up to about 0.5 V higher. The highest normal voltage is 9.98 V, so there is almost no gap in the worst case: with both straps joined, a board at the edge of all tolerances could run into the limit.
  - It works against a fault of the feedback. It does not help if U102 itself is shorted inside, or against a voltage that comes in from the radio cable.
  - **It is not tested.** Before a panel is connected: lift R103 on one board, load J102 with 1k, and measure VPANEL with a scope at start and while it runs. The panel gets 10 V in the radio, but its highest allowed voltage is not known.
  - The 8 V step-up U5 has the same chip without such a limit. U4 limits it to about 0.12 A from 5 V.
- D103 (SD12C) takes static. It starts at 13.3 V or more. **13.8 V on this plug is not allowed.**
- D104 and D105 on TX and RX are the same 12 V type. They take static but do not stop a steady 10 V: **10 V on TX or RX may destroy a shifter.** A 5 V type would be a new Extended type (3.07 USD per order more), and its 5 V rating is below a 5 V line at its upper tolerance (5.25 V). So the 12 V type stays.

### 5 V for the whole set

| Part | Assumed panel, 0.3 A | Everything at its limit |
|---|---|---|
| P4 with display | 1.34 to 1.52 A | 1.52 A |
| Panel supply | 0.65 A | 1.38 A |
| Core, with 8 V on | 0.05 A | 0.17 A |
| **Sum** | **about 2.2 A** | **3.1 A** |

Use a **USB-C charger with 5 V 3 A** and a short 3 A cable. A PC port with 0.5 or 0.9 A is not enough. The last column needs a fault or a very hungry panel, and can restart the P4. The current for the panel goes through the P4's USB plug and its transistor. There is no fuse there, and its real limit is not checked. **A short in the panel or its cable can pull the 5 V down and restart the P4.** This is one reason why the standalone build is not released.

## Radio serial

U104 and U105 (SN74LVC1T45) change 3.3 V to 5 V and back. Idle is high. TX has 220R in series, RX 1k. Both sides have pull-ups. **The serial line only works while PANEL_EN is on**, because its 5 V comes from there. At the radio end, leave VPANEL open but still turn PANEL_EN on. If a radio needs inverted data, turn it round in the UART of the P4.

### Adapter cable for the TM-V71A

Adapters are cables, not part of this board. The names below are from the TM-V71A service manual (pages 19, 21, 68 and 73). RemoteRig's numbers are from its manual, cables K13 and K16.

**Do this first, with no power anywhere.** Use the original cable between radio and panel, and a meter that beeps.

1. Take the radio off its supply. Take the original cable off the panel and leave it in the radio.
2. Find the contact at the free 4-contact end that beeps against the metal of the radio. That is GND. Mark it.
3. Take the cable out of the radio. Measure which of the 8 contacts belongs to each of the 4 contacts. Write it down.
4. Compare with both tables. GND must be the third contact from one end of the 8, and the second from one end of the 4. The supply PB is the contact next to GND on the **short** side: 8-contact plug: PR, **PB**, GND. 4-contact plug: **PB**, GND. If this does not fit, stop.
5. Only then make the adapter. Beep it through again before you plug it in.

**Panel end** (the front panel, 4 contacts):

| J102 | Panel contact | RemoteRig number (K13) | Name in the service manual |
|---|---|---|---|
| 1 VPANEL | supply | 1 | PB (10 V in the radio) |
| 2 GND | GND | 2 | GND |
| 3 TX | data into the panel | 3 | RXD |
| 4 RX | data out of the panel | 4 | TXD |

*Seen from which side?* **The service manual does not show it.** It gives only the order PB, GND, RXD, TXD, with no contact numbers for this jack. RemoteRig's drawing does show a side: hold the **plug** with the latch towards you and the cable down, then its contact 1 is on the right. That is RemoteRig's drawing, not Kenwood's, and nobody has checked it here.

**Radio end** (J952 in the radio, 8 contacts): VPANEL stays **open**, because the radio puts its own 10 V on PB.

| J102 | J952 contact, Kenwood numbers | RemoteRig numbers (K16) | Name |
|---|---|---|---|
| open | 2 | 7 | PB, 10 V **out** of the radio |
| 2 GND | 3 | 6 | GND |
| 4 RX | 4 | 5 | TXD, out of the radio |
| 3 TX | 7 | 2 | RXD, into the radio |

1 PR, 5 PKS, 6 PKD and 8 SQC stay open.

*Seen from which side?* The service manual has **no view into the jack**. Page 68 shows the solder pads, seen from above the component side of the radio's circuit board. With the edge that holds the jack on the left, they run from top to bottom: SQC, RXD, PKD, PKS, TXD, GND, PB, PR (8 to 1). The manual does not say how this board sits in the radio or on which side the latch is, so this does not give the side for a plug. RemoteRig's drawing: hold the **plug** with the latch towards you and the cable down, then its contact 1 is on the right and contact 7 (10 V) is the second from the left. Not checked here either.

**Warning, two ways to count:** RemoteRig's number = 9 minus Kenwood's number. Turned round, 10 V lands on the data line RXD. The mic jack in the same service manual is also counted from the other end: there 1 is UP and 8 is DOWN. J1 and J103 on this board use RemoteRig's way, with 1 = DOWN.

**Not confirmed:** the current of the panel, and that 8.85 V is enough for it (the panel makes its own 5 V, so it should be). Serial speed 57600, 8N1, is from the manuals and not tested.

## Speaker

Use the speaker plug of the P4. Its amplifier is a bridge: both wires carry signal. **Neither wire may ever touch GND.** If you want the speaker in the radio cable, solder ONE of the two wires to the hole AUX and run the other one separately past this board. AUX has no link to anything else here. Do not feed a radio input or a grounded speaker with it. If AUX is used for the speaker, use it for nothing else.

## Mic input

| Step | Dynamic mic |
|---|---|
| Level at the plug (assumed) | 1.3 mV |
| Against the 1 V full scale | -57.7 dB |
| Loss in the input resistors | -1.4 dB |
| Gain in the ES8311 | +30 dB |
| Result, average speech | about -29 dB, peaks 10 to 15 dB higher |

The ES8311 can add up to 42 dB more in digital form. The noise of its first stage is not in the data sheet. The estimate is a signal 52 dB or more above the noise. Electret mics get 3.0 V through 2.7k when BIAS_EN_N is low: off for a dynamic mic and for the MC-59. The MC-59 needs V8_EN on (8.1 V, limited).

Against noise: both step-ups are far from the mic plug J1 (U5 is about 25 mm away). **The codec U1 is only about 8 mm from U5**, the 8 V step-up. That one is off with a dynamic mic, and is on with an MC-59. The bottom under the mic part is almost solid ground, MIC GND meets GND only in R3, and the mic voltage, the analog supply and the 8 V each have their own filter. The panel current has its own ground (RGND). It meets the core ground only on the P4.

**What only a real test can show:** hiss with a dynamic mic at 30 dB, tones from the two boosts and the P4's own supply, WiFi noise on the leads, and hum when the panel current changes.

**Why 2 layers:** the assembled price goes up clearly with 4 layers (an earlier 4-layer quote for a bigger board was 27.50 USD, 2 layers cost about 2 to 4 USD). The mic part is short and has ground right under it. If the noise test fails, 4 layers is the next step.

## Cut line and price

JLCPCB's published rules, read in Dec 2026, nothing asked:

- V-cut lines move the board from Economic to Standard assembly, which costs more.
- Boards that can be parted by V-cut, milling **or drill holes** count as several designs. That gives an extra charge of unknown size, and a second setup fee.

A row of small holes can therefore cost extra too. So this board has **no holes in the cut line, only a printed line**. By the rules it is then one design at the Economic price. The trade-off: you must saw it yourself, without bending (see "Cutting"). No holes to break along are planned, because breaking also bends the board.

## Cost

**Calculated from prices of 28 Dec 2026, not quoted.** In USD, before shipping and tax. Includes 5 bare boards, assembly fees, SMD parts and the plugs you solder yourself. JLCPCB's minimum order amounts for small parts can add a few dollars. Without the P4, cables and crimp parts.

| | 2 assembled | 5 assembled |
|---|---|---|
| Core only fitted | about 41 (20 each) | about 50 (10 each) |
| Full board | about 49 (24 each) | about 67 (13 each) |

Most of it is fixed: setup 8.18, stencil 1.53, and 3.07 for each Extended part type (7 on the core, 8 on the full board, plus D113 if JLCPCB counts it). The Extended types are ES8311, TPS2553, MT3608, the 10 uH coil, SD12C, BAT54S, ME6211, and 74LVC1T45 on the radio section. The new Zener D113 (C22395568) is an Extended type on JLCPCB's preferred list, which normally has no such fee: look in the quote. The table is from draft B, without the six new small parts. The core-only lists use the same bare board: section B stays empty.

**Stock** on 28 Dec 2026 in JLCPCB's own part list, which is the one that counts for assembly (LCSC's shop can show other numbers, for example 0 for C15849): TPS2553 21,900, SD12C 30,400, 10 uH 61,900, ES8311 99,900, all others more than 120,000. C15849 (1 uF) had 11.5 million and C14663 (100 nF) 33 million. Look again on the day of the order. If one is gone, take any other 0603 X7R or X5R part from the Basic list: 1 uF with 16 V or more, 100 nF with 50 V.

## Firmware still missing

- Set all enable pins before anything else, then turn on the pull-ups.
- See PTT, DOT and DASH open for 50 ms after start, filter 5 ms, stop transmit when the link is lost and after a maximum time.
- Second ES8311 at 0x19 (0x32 in the Espressif driver) with MCLK = 256 x the sample rate, only for recording. The P4's own codec at 0x18 keeps the speaker.
- UP and DOWN, and ignore them while the codec does not answer.
- PANEL_EN, V8_EN, BIAS_EN_N and OD_EN. Turn the panel off when the serial line is dead.
- The key pad data of the MC-59 on DOWN is not supported yet.

## Checks done

- Schematic check (ERC): 0 errors, 0 warnings. Board check with schematic parity (DRC): 0 errors, 0 warnings, nothing unconnected.
- Netlist compared with draft B: only the voltage limit, the new clamp D114 and the enable pin of U102 differ.
- A pin list written from the tables above and the data sheets was compared with schematic and board on draft B: 0 differences. This was not repeated for draft C.
- Gerbers and drill files: the export settings gave the same files as the old zip from the old board, then draft C was exported with them. The copper was not compared with the netlist again.
- Part and placement lists come from the board file: 67 parts (core), 127 parts (full). R19 and R20 are in none of them.
- Direction of the plugs, from the makers' drawings:
  - J103: the front face is 5.4 mm before the two 3.25 mm posts. It is now 0.24 mm outside the board edge.
  - J104, J105: the face is 3.5 mm before pin 1, on the board edge. The nose is 3 mm outside. Contact 5 is the tip, 2 the ring.
  - J1, J2, J3: seen from the side with the openings, pin 1 is at the right. That agrees with the board.
  - J101, J102: JST marks contact 1 only on the cable housing. It agrees with KiCad's pattern. Check with a real plug.

## Not verified

- Everything that needs a built board: voltages, noise, heat, static, and false keying from noise of the board itself or of WiFi. No high-power transmitter is near it: it is used at the remote end, not at the radio.
- **Condition for release: the angle of U1 (ES8311) in the placement preview.** Pin 1 must be top right with the core at the top. See `preview_check.csv` for all parts.
- The pattern of J103 is KiCad's own for this part. The pattern of the jacks PJ-307C is drawn from the data sheet. Print the board 1:1 and try real parts before you order.
- The place in the ARCI case was checked in the CAD model for the size of `openrrc_core` only, without leads. This board does not fit uncut.
- The 3D shapes of the jacks, the RJ45, U1, J1 and J2 are simple own boxes. The others are KiCad's library shapes.
- Most part names of section A and some of section B have no room on the board (R19 and R20 are marked SDA and SCL instead). They are in `pdf/openrrc_interface_assembly_top.pdf`.

## Files

- `kicad/`: KiCad 10 project with its own libraries
- `pdf/`: schematic, both copper layers, assembly drawing (2:1)
- `step/`: full board, and the core alone. Not in git: they contain part models from others.
- `pictures/`: top, bottom, 3D, both copper layers
- `fab/DRAFT_NOT_FOR_ORDER/`: gerbers and drill files, part and placement lists `CORE_ONLY` and `FULL`, hand-solder list, preview list. Do not upload them before the board is released.
