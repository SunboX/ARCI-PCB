# Rear board, simple version (rev 4S)

![Top](pictures/board_rear_simple_top.png)
![3D view](pictures/board_rear_simple_3d.png)

**Rev 4S, released for a first prototype on 29 Dec 2026. Nobody has built or powered it.** All numbers here are from data sheets and calculation, nothing is measured.

This is a cheaper version of the [rear board](../rear_io). It is for a console where the P4 board (Waveshare ESP32-P4 with a screen) talks to the radio itself over the network, so there is no RRC-1258 box inside. The PC cable carries the data, and a second USB-C socket takes a 5 V supply. With the PC cable alone it also works. A cheaper version without the second socket uses the same bare board. The board is 92.5 x 25 x 1.6 mm with 4 layers. Two tabs under the USB-C sockets stick out 2.1 mm more, so it is 27.1 mm deep there. The big board is 150 x 25 mm.

## Sockets

On the rear plate, seen on the board from left to right:

| Name | Type | Use |
|---|---|---|
| PTT (J107) | 3.5 mm jack | foot switch: tip and sleeve. The ring is not connected |
| KEY (J108) | 3.5 mm stereo jack | paddle: tip = dot, ring = dash, sleeve = GND. Straight key: tip and sleeve |
| PC USB (J101) | USB-C | data, and power when nothing is in 5V |
| 5V 3A CHARGER (J102) | USB-C | 5 V 3 A supply, power only. Called "5V socket" in the text below and on the back of the board. Not there with the `ONE_CABLE` lists |

A mono plug in KEY joins ring and sleeve, so DASH is closed all the time. In straight key mode the firmware must ignore DASH.

### What plugs in where

| Plug | Goes to | Carries | Lead |
|---|---|---|---|
| H1 | ARCI-SMT J1, the upper USB-C | 5 V and USB (flash and log) | 1 |
| H2 | ARCI-SMT J2, the lower USB-C (OTG) | USB data only (CAT). Leave the 5 V wire off | 2 |
| H3 | P4 board, USB-C | 5 V and USB (flash and log) | 3 |
| H4 | P4 board, plug P1 (its second USB) | USB data only, for USB sound: the microphone of the computer and the sound of the radio. **Never connect the 5 V pin of P1** | 21 |
| H5 | display panel, its small 5 V plug | 5 V only | 8 |
| H11 | P4 board pins, or J3 of the hand mic board | PTT, DOT and DASH | 20 |

- **The picture does not go through this board.** It goes over the flat 22-pin ribbon from the socket DISPLAY on the P4 board to the panel.
- **H3 and H5 share one current limiter (U5).** See [Power](#power-read-this-before-you-connect-it).
- **H5:** measure plus and minus at the panel plug before the first use. Do not trust the wire colours.
- **H4 to P1:** the pin order is the same at both ends: 1 = 5 V (open at H4), 2 = D-, 3 = D+, 4 = GND. Connect only 2, 3 and 4. P1 is a 4-pin MX1.25 plug. Keep the lead short, at most about 150 mm, with D- and D+ twisted. The PC then sees the P4 as a sound card, if the P4 firmware has USB sound switched on. The USB-C of the P4 cannot do this. Without USB sound, leave H4 empty. The pins of P1 are from the maker's schematic. The lead is not tried.

Lengths and ways of the leads: [BUILD.md](https://github.com/stianeklund/ARCI-Enclosure/blob/rev4-proposal/rev4/BUILD.md), 2.10 and 8.4.

### Pins of the inner plugs

Inside the case, all JST XH, 2.5 mm. The names are the ones printed on the board. ARCI-SMT is the main board of ARCI. The P4 board is the Waveshare ESP32-P4 display board, and the screen is the display panel with its own 5 V lead.

| Pin | H1, ARCI-SMT J1: 5V + USB | H2, ARCI-SMT J2: USB DATA | H3, P4 BOARD USB-C | H4, SPARE USB: DATA ONLY, NO 5V | H5, SCREEN 5V | H11, HAND MIC BOARD J3: PTT + KEY |
|---|---|---|---|---|---|---|
| 1 | 5 V | not connected | 5 V | not connected | 5 V | 3.3 V **in**, open at the hand mic board |
| 2 | D- | D- | D- | D- | GND | PTT |
| 3 | D+ | D+ | D+ | D+ | | DOT |
| 4 | GND | GND | GND | GND | | DASH |
| 5 | | | | | | GND |

The name of every pin is printed on the back, at the pin. A "-" there means: not connected. Pin 1 is the square pad, and on the top it is at the printed corner mark. On the top there is no room for a name right at H5, so it is printed in the corner above, next to PTT: "SCREEN 5V, 2-PIN PLUG, H5". H5 is the only plug with 2 pins.

**The lead of H11 goes to J3 on the hand mic board, [openrrc_core](../openrrc_core/README.md), not to the P4 board itself.** That board passes PTT, DOT and DASH on to the P4. The two plugs are different: XH 5-pin, 2.5 mm, at H11, and PH 5-pin, 2.0 mm, at J3. **Wire it 1 to 1 and check it with a meter. Turned round, DASH works as PTT.**

H11 pin 1 only feeds the pull-up resistor of PTT (R35). At J3 pin 1 is open, so R35 does nothing there: the hand mic board has its own 10k pull-ups for PTT, DOT and DASH, each behind its own diode. Never put 5 V on pin 1. The levels at the P4 are in the [README of the old split board](../openrrc_interface/README.md#ptt-dot-and-dash), which has the same circuit.

**The P4 firmware must turn on its own pull-ups for PTT, DOT and DASH** (about 45k in the ESP32-P4), before it reads them. This holds with the hand mic board too. This board has no pull-up for DOT and DASH: R37 and R39 stay empty in both lists. With them, a broken 3.3 V wire would let a closed DASH pull PTT down, and a mono plug keeps DASH closed all the time.

The table is for the lead to the hand mic board. Without that board, with H11 wired straight to pins of the P4 and pin 1 to its 3.3 V, the results are the same.

| One wire of H11 open | Result, P4 pull-ups on | With a mono plug in KEY |
|---|---|---|
| 1, 3.3 V | all three still work (always open at the hand mic board) | same, only DASH closed |
| 2, PTT | the foot switch does nothing | same, only DASH closed |
| 3, DOT | DOT does nothing | the straight key does nothing |
| 4, DASH | DASH does nothing | DASH reads open |
| 5, GND | all still work: GND also comes over H3 | same, only DASH closed |

So, by calculation, no single open wire gives PTT or keying. If the pull-ups in the P4 board are off, an open wire can read as anything.

**Condition for the first use with a real station.** A false PTT or key on this board keys the **remote** transmitter. So at every start the P4 firmware must do this, in this order:

1. Turn on the pull-ups for PTT, DOT and DASH.
2. Wait at least 5 ms, so the lines can settle. By calculation they need less than 1 ms.
3. See PTT, DOT and DASH open for 50 ms without a break. If one closes, start the 50 ms again.
4. Only then pass PTT and keying on to the remote station.

The same goes after the pull-ups were off for any reason. With a mono plug in KEY, DASH never opens. So the firmware needs a setting for a straight key: then it ignores DASH and waits only for PTT and DOT.

Timing: a line is low about 0.015 ms after a contact closes. After it opens, PTT, DOT and DASH are high again in about 0.15 ms with the hand mic board. With H11 straight to the P4 it is 0.07 ms for PTT and 0.7 ms for DOT and DASH (45k and 11 nF). That is well inside the 5 ms contact filter that the firmware needs anyway. The filter (1k and 10 nF) is unchanged: 41 dB at 1.8 MHz and 59 dB at 14 MHz in theory. It keeps short spikes and radio noise on the leads out of the P4 board. No radio transmitter stands near this unit: it is only the operator's end of a remote station. Straight to the P4, DOT and DASH have only 0.07 mA through the contact, so dirty contacts can disturb them more easily than PTT.

## Power: read this before you connect it

**5 V goes in only at the two USB-C sockets of this board, PC and 5V.** You can use both at the same time. Never plug a computer or a charger straight into the ARCI-SMT board or the P4 board while this board is connected. U3 and the limiters U4 and U5 stop backward current only when they are switched off, or above a threshold. Below it, current from such a lead can flow back into the PC or the supply (U3: up to 1.4 A typical, 4 A at most). On the ARCI-SMT board each USB socket has its own fuse and diode, so a lead in J2 should not push current back into this board. Keep to the rule there too, because those diodes are the only protection. The warning is printed on the back of the board.

**What to plug in:** a good USB-C supply, 5 V and 3 A, in 5V, with a short cable made for 3 A. The PC goes in PC. Only 5 V is used: this board never asks for a higher voltage.

**Pulling the 5V charger while the PC is connected can restart the ARCI-SMT board. Pulling the PC cable does not. This is calculated, not tested.**

### Which source is used

U3 (TPS2116) chooses by itself. The 5V socket comes first.

| Plugged in | What happens |
|---|---|
| Both | The 5 V supply runs the ARCI-SMT board and the P4 board. The PC runs only the USB hub, about 0.1 A |
| PC only | All works, if the port is strong enough. It must be rated **5 V 3 A**, see below. The LED D3 is on |
| 5V only | ARCI-SMT, P4 board and the contacts work. The hub is off, so there is no USB data |
| Both, then pull PC | Power stays on, nothing restarts. USB data stops |
| Both, then pull 5V | Changes to the PC by itself, but **the ARCI-SMT board can restart**, and so can the P4 board |
| PC only, then plug in 5V | Changes to the 5 V supply. If the supply starts slowly there can be a short dip, and the ARCI-SMT board may restart |

**With the PC cable alone, use a USB-C port that is rated 5 V 3 A.** A USB hub with its own power supply is not enough by itself: each port of a hub has its own limit, so look for the rating of that port. This board does not read what the port offers. It takes the current it needs, so a weaker port can be overloaded or switch off, and the unit then restarts or stops.

**The PC is never fed by the 5V socket.** The switch in U3 to the PC is off while the 5V socket is in use (leakage below 1 µA), and it opens one side before it closes the other. The hub has its own switch (U11), straight from the PC socket.

**Why a restart is possible when you pull the 5V plug.** U3 changes over at about 4.0 V (3.6 to 4.4 V with the tolerances of U3, R6 and R7), not at once. Then both sides are off for about 8 µs. Calculated at 1.2 A:

- The 5 V falls to the changeover point in about 0.005 to 0.25 ms.
- In the 8 µs gap it falls 0.1 to 0.5 V more. C5 (220 µF) has up to 1.45 ohm of its own by its data sheet, so it helps less than its size suggests.
- The lowest point inside the unit is about 3.4 to 4.3 V, for less than 0.2 ms. At a 2.1 A peak it can be below 3 V.
- The ARCI-SMT board needs about 4.0 V in a 0.5 A peak and has little stored charge. Its 3.3 V can fall to about 2.4 to 3.3 V. The ESP32-S3 needs 3.0 V.

The changeover range is calculated: U3 compares 0.92 to 1.08 V (1.00 V typical) with the 5 V behind R6 30k and R7 10k. Lowest: 0.92 x (1 + 29.7/10.1) = 3.63 V. Typical: 4.00 V. Highest: 1.08 x (1 + 30.3/9.9) = 4.39 V. The resistors are 1 % parts.

So stop transmitting before you pull the charger. U3 also stays on a weak 5 V supply until that is below about 4 V, even if the PC would be better.

### The voltage is tight

Calculated from data sheets, nothing is measured. The hub is not in the current of the 5 V supply.

| 5V socket in use | At J102 | H1, ARCI-SMT | H3 and H5, P4 board and screen |
|---|---|---|---|
| Good 5.0 V 3 A supply, short cable (0.1 ohm), 1.2 A | 4.88 V | 4.73 V | 4.61 V |
| The same, peak of 2.1 A | 4.79 V | 4.52 V | 4.35 V |
| The same, both limiters at their limit (2.44 A) | 4.76 V | 4.44 V | 4.26 V |
| Worst allowed: 4.75 V supply, longest 3 A cable (0.25 ohm), 1.2 A | 4.45 V | 4.30 V | 4.18 V |

A supply that gives 5.1 V makes all these 0.1 V better.

| Only the PC cable | At J101 | H1, ARCI-SMT | H3 and H5, P4 board and screen | Hub chip U1 |
|---|---|---|---|---|
| 5.0 V port, short good cable, 1.3 A | 4.87 V | 4.71 V | 4.60 V | 4.82 V |
| Worst allowed port and cable, 1.3 A | 4.42 V | 4.27 V | 4.15 V | 4.37 V |

- The hub chip needs at least 4.5 V by its data sheet. With only a bad PC port and cable, USB may drop out. With the 5 V supply in use, the hub takes so little from the PC that this is no problem.
- The lowest voltage for the P4 board is not known here.
- **The ARCI-SMT board has enough reserve with its present parts**, the regulator TLV1117LV33 (U1) and the diodes B5819W (D5, D6). Its fuse, bead and diode take at most about 0.66 V at 0.2 A and 0.77 V at 0.5 A. The regulator needs 0.09 V more at 0.2 A and 0.23 V at 0.5 A (typical). To keep the 3.0 V that the ESP32-S3 needs, J1 must get about 4.0 V in a 0.5 A Wi-Fi peak, and about 4.3 V for the full 3.3 V.

| ARCI-SMT with TLV1117LV33 | 3.3 V rail at 0.2 A | in a 0.5 A peak |
|---|---|---|
| Good 5.0 V 3 A supply in 5V, short cable | 3.3 V | 3.3 V |
| Worst allowed supply and cable | 3.3 V | 3.3 V typical, about 3.2 V with the weakest regulator |
| Only the PC cable, worst allowed port and cable | 3.3 V | 3.3 V typical, about 3.1 V with the weakest regulator |

The 0.2 A and 0.5 A are estimates. The dropout is from the TI data sheet (SBVS160C, page 5). It gives a maximum only at 1 A (0.7 V), so 0.35 V at 0.5 A is scaled from that. The 0.66 V and 0.77 V were calculated for the older diode SS1150. They are kept as a cautious value: the B5819W takes at most 0.6 V at 1 A.

**An older ARCI-SMT board with the AMS1117 and SS1150 has almost no reserve.** By the same calculation its 3.3 V rail falls to about 2.7 V in a 0.5 A peak with a good supply, and to 2.3 V with the worst allowed one. The owner's finished ARCI has these older parts and has run without problems so far, but with the old inner USB hub, not with this board. Look at the marking on the regulator to see which one is fitted (U1 in the present design, U7 on the older board). When this board is tried for the first time, see if ARCI is still stable over Wi-Fi.

This board itself takes about 0.15 V between J102 and H1.

## Two ways to fit the parts

| | Normal lists | `ONE_CABLE` lists, cheaper |
|---|---|---|
| J102, U3, F2, D2, D3, C2 to C6, C35, C36, R3, R4, R6 to R8, R43 | fitted | empty |
| R41, R42 | **empty** | fitted, both |
| R37, R39 | empty | empty |

**Never fit R41 or R42 together with U3 and J102.** That joins the PC and the 5 V supply directly. Both sides of the board say that R41 and R42 stay empty. That is for the standard version. Only the `ONE_CABLE` version has them.

With `ONE_CABLE` there is no 5V socket. The PC port gives everything, so it must be a USB-C port rated 5 V 3 A. A hub with its own power supply is not enough by itself, only the rating of the port counts. The board does not read what the port offers, so a weaker port can be overloaded or switch off. The voltages are about 0.05 V better than in the "Only the PC cable" table, because U3 is not in the way.

## Power calculation

| Part | Load | Limit |
|---|---|---|
| U4, ARCI-SMT (R12 47k) | 0.50 to 0.62 A limit | wire and header 3 A |
| U5, P4 board and screen (R13 15k) | 1.59 to 1.82 A limit | TI recommends up to 1.5 A all the time, so 1.6 A is for peaks only |
| U3 | 1.2 A expected, 2.1 A peak, 2.44 A with both limits reached | 2.5 A, its **absolute maximum** (4 A for 1 ms). It has no current limit of its own. **Never make R12 or R13 smaller** |
| Supply in the 5V socket | 2.44 A at worst | 3 A |
| PC alone | 2.53 A at worst, with the hub | the port must be rated 5 V 3 A, J101 5 A |
| F1 and F2, resettable fuses | F2 2.44 A, F1 2.53 A at worst | hold 3.0 A at 23 °C, 2.45 A at 40 °C, 2.15 A at 50 °C, 1.85 A at 60 °C |

**What happens near the limits:**

- **U4 or U5 at its limit:** it does not switch off. It holds the current, and the voltage at its output falls. If that lasts, it gets hot, switches off at 135 °C or more, cools and tries again. So the P4 board or the ARCI-SMT board can restart, but nothing stays off.
- **U3 at 2.44 A:** it takes 0.36 W and gets about 40 °C warmer than the air (standard TI test board). Its own protection acts only at about 170 °C, so it will not trip. The margin to its rating is small, 2.4 %.
- **Peak of the screen, about 1.6 A (estimate):** the weakest U5 limits at 1.59 A, so its voltage can dip a little. With 0.5 A for the ARCI-SMT board the total is 2.1 A. That trips nothing up to about 45 °C in the case. Above that, a *long* peak could open F1 or F2. A short one does not.

**Why these resistors** (1 % parts, formulas from the TI data sheet):

| R12 / R13 | ARCI-SMT, lowest | P4 board and screen, lowest / typical | Highest total | Below 2.5 A |
|---|---|---|---|---|
| **47k / 15k, used** | **0.50 A** | **1.59 / 1.70 A** | **2.44 A** | **2.4 %** |
| 43k / 15k, before | 0.55 A | 1.59 / 1.70 A | 2.495 A | 0.2 % |
| 47k / 16k | 0.50 A | 1.49 / 1.60 A | 2.33 A | 6.6 % |

The ARCI-SMT board gets just the 0.5 A that is estimated for its Wi-Fi peak, with nothing to spare. 16k for R13 is not a Basic part (about 3 dollars more for each order), and the weakest U5 would then limit below the 1.6 A peak.

Voltage lost from J102 to H3 (copper at 60 °C, highest resistances, cable not included): about 0.26 V at 1.2 A (1 A of it for the P4 board), about 0.50 V with both limits reached. Highest current in one via: 0.64 A from the 5V socket, 0.73 A from the PC alone, both only with both limits reached.

Capacitors on the PC input: 9.97 µF (C2 470 nF, C28 100 nF, and C1 and C36 with 4.7 µF each behind R33, 1 ohm). With `ONE_CABLE` 6.8 µF: C2 and C36 stay empty there, because C7 and C9 count too, and with C36 it would be over 10 µF. On the 5V socket: 9.9 µF (C4 470 nF, and C3 and C35 with 4.7 µF each behind R43, 1 ohm). USB allows 10 µF. C5 and C6 fill slowly through U3: about 0.7 A for 1.7 ms.

**Why R43 is there.** When a cable that already has 5 V is plugged in, the cable and the capacitors swing together and the voltage goes over 5 V for some microseconds. U3 may see 6 V at most. R43 takes the energy out of that swing. Calculated highest peak at U3 with a poor cable: 5.9 V. Before 29 Dec 2026 there was one 47 µF capacitor here. That was more than USB allows, and the same calculation gave up to 6.7 V. **Do not leave C3 and C35 out and do not replace R43 by a wire:** that makes the peak higher. A normal USB-C to USB-C charger switches its 5 V on only after the plug is in, so there the peak is small (about 5.3 V). R43 is a large part (1206) because it takes about 30 W for a few microseconds.

**The PC input has the same circuit** (R33, C1, C36 and C2). Calculated peak at U3 with a live cable: about 5.3 V in the usual case, up to 5.8 V with a poor cable, and 6.1 V if the port also gives 5.25 V, the most USB allows. So in that last case it is still a little over the limit of U3. Before 29 Dec 2026 there was only C1, and C2 was 1 µF: 5.9, 6.4 and 6.7 V. It matters for cables that already have 5 V, for example USB-A to USB-C. With a USB-C port and a USB-C to USB-C cable, the port switches its 5 V on after the plug is in. **Do not leave C1 and C36 out and do not replace R33 by a wire.** With `ONE_CABLE` the peak is higher (about 6.2 V, up to 6.9 V with a poor cable, 7.3 V at 5.25 V), but U3 is not fitted there, and U4, U5 and U11 may see 7 V.

USB lines: 0.25 mm tracks with 0.18 mm gap above solid GND, 92 ohm calculated for a wanted 90 ohm.

## Different from the big board

- Gone: RJ12 and COM0, COM1, the RJ45 socket, the microphone, speaker and phones parts, H6 to H10, JP1, and the never fitted third limiter.
- New: PTT and KEY jacks (J107, J108), H11, their protection and filters (U12, U13, C29 to C34, R35 to R40), and R41 and R42 for the `ONE_CABLE` version.
- Moved: H5, U5 with C9, C10, R10 and R13, and the left screw hole. J101 and J102 sit 2.1 mm further out, on two board tabs, and U2 and R1 to R4 moved with them. All else that was kept is in the same place: H1 to H4 and the two other holes.
- Jack holes: all five slots of J107 and J108 are 0.8 x 1.7 mm. The maker's drawing says 0.8 x 1.5 mm; they are 0.2 mm longer because JLCPCB wants a plated slot to be at least twice as long as it is wide. The big board still has 0.6 mm wide slots for tip, ring and sleeve.
- USB-C shell slots: the two front slots of J101 and of J102 are 0.6 x 1.4 mm, as in the maker's drawing (KiCad's own footprint has 0.6 x 1.2 mm). The two rear ones are 0.6 x 1.7 mm. The big board still has KiCad's size.
- Changed parts: R12 is 47k, U2 is SRV05-4, Y1 is C9002 (both cheaper to have fitted), F1 is 3 A, R13 is 15k. The input of the 5V socket has two 4.7 µF capacitors behind 1 ohm (C3, C35, R43) and 470 nF (C4) instead of 47 µF and 1 µF. The PC input has the same parts now: C36 is new, C2 is 470 nF instead of 1 µF, and R33 is a large part (1206).
- Tracks of PTT and DOT: they go through the pads of the protection parts U12 and U13 on their way from the jack. Before 29 Dec 2026 U12 and U13 sat on side branches, so a static shock could pass them. DASH was already right. C14 and C16 have a GND via each.

## Fitting it in the case

- Three 2.7 mm holes. Coordinates from the left rear corner of the board (main edge, not the tabs), seen from above: 3.7 / 8.1 mm, 48.7 / 3.3 mm and 89.3 / 21.8 mm (to the right / toward the front).
- The jack centres are 2.5 mm above the board, 16.5 and 33.5 mm from the left edge, with a barrel of 6.0 mm. The rear plate needs 6.6 mm holes. Use plugs with a housing of at most 10 mm: the edge of the cover limits it.
- The faces of the USB-C sockets are level with the outside of the rear plate (0.02 to 0.06 mm inside it by the drawing; the maker's tolerance is ±0.15 mm, so a real one can also stick out a little). So the plate only needs an opening for the socket itself, 8.94 x 3.26 mm plus clearance. The plug body stays outside.
- The two USB tabs are 11.2 mm wide, centred on the sockets at 65.5 and 83.5 mm from the left edge, and stick out 2.1 mm. The inner corners have a radius of 1.0 mm.
- The sockets reach about 0.9 mm over the edge of the tabs, as on the big board. From the maker's drawing: 6.28 mm from the plastic pegs to the face, and the peg holes are 5.40 mm from the tab edge, so 6.28 - 5.40 = 0.88 mm. Counted from the front shell legs it is 2.60 - 1.75 = 0.85 mm, from the rear legs 6.77 - 5.93 = 0.84 mm. The drawing recommends 6.28 - 5.79 = 0.49 mm. All shell pads and legs are fully on the board, with at least 0.78 mm from pad to edge.
- H2: the wires must bend sideways, away from the screwdriver channel.
- The jack pins stick out about 1.4 mm below the board. The pin length of the JST headers under the board was not read from a drawing. Cut all pins to at most 1.4 mm.

## Cost

US dollars, 5 bare boards, without shipping, tax and the hand-soldered parts (about 3.65 per board). Calculated from the JLCPCB fee and part prices of 28 Dec 2026, **not a quote**. The bare board price (27.50) is the quoted price of the *bigger* board. This one is smaller, also with the tabs (92.5 x 27.1 mm), so it should not cost more, but the real price is not known.

| | Special part types with a fee | 2 fitted | 5 fitted |
|---|---|---|---|
| Normal, with the 5V socket | 7 | 69 | 80 |
| `ONE_CABLE` | 4 | 57 | 66 |
| Big board, same calculation | 17 | 100 | 113 |

The change of R12 to 47k saves no fee: the old 43k part was a Preferred part, which has no fee either.

Most of the saving comes from fewer part types with a fee: 3.07 for each type, whatever the number of boards. The smaller board itself is not counted as a saving. The big board has the extra 5 V socket, so the normal version is the fair comparison for the power part: about 31 less for 2 fitted boards. `ONE_CABLE` saves another 12, but has no second supply. Both simple versions also leave out the radio sockets and the audio parts.

Two layers would make the bare board cheaper, but the USB lines and the 5 V areas need the inner layers. It would be a new design, so it was not done.

## Files

- `kicad`: project. `pdf`: schematic, copper layers, assembly drawing. `pictures`: both sides, 3D view, one picture for each copper layer.
- `step`: `rear_io_simple.step` is the normal version, `rear_io_simple_all_parts.step` also has the parts that stay empty. Not in git: they contain part models from others.
- `fab`: gerbers, parts and placement lists for JLCPCB, hand-solder list, preview list. Start with `ORDER_NOTES.txt`. `fab/option_one_cable`: the lists for the version without the 5V socket. `pictures/part_directions.png` shows how the parts must look in the JLCPCB preview.

## Checked, and not checked

Checked in the files: ERC and DRC in KiCad 10 with 0 errors and 0 warnings, schematic equal to board, every pin against a separately written list, and the gerber copper against the netlist (no shorts, no opens).

Not checked:

- No real board, current, temperature or USB signal has been tested. The voltage peak at the 5V and PC sockets when a live cable is plugged in is calculated only: look at both with an oscilloscope on the first board.
- **Before you pay: the angle of U2, U12 and U13 in the placement preview.** It is not known if the angle in the factory lists is right for this part. Seen with the rear edge at the top, pin 1 must be at the **bottom left** for U2 and U12 and at the **top left** for U13, at the white triangle. If one is turned by half a turn, U2 nearly shorts the 5 V of the PC port, U12 gives PTT all the time, and U13 gives DOT and DASH all the time. Look at the other parts too.
- **Before you pay: the polarity of C5 in the same preview.** The angle in the lists is not confirmed for it either. Seen with the rear edge at the top, C5 must have **plus at the left** (black bar at the right), at the white + on the board. The wrong way round it can fail, get hot or burst. With `ONE_CABLE` it stays empty.
- **The shell legs of J101 and J102.** They go through the board and there is no solder paste for them in the files. The order note asks the factory to solder them. Look at all four legs of each socket when the boards arrive, and solder them by hand if needed. Without them, only the small contacts hold the socket.
- **The firmware rule for PTT, DOT and DASH** (see Sockets) must be built and tested before the first use with a real station: a false PTT or key here keys the remote transmitter.
- The new crystal Y1 (12 MHz, made for a 20 pF load) is good enough by calculation, not measured. The CH334R data sheet (V2.91, page 26) says that XI and XO have about 16 pF each built in, and advises no capacitors outside. That is right on this board. The two in series, with about 2 pF of tracks and pins, give a load of about 10 pF, so the crystal runs a little fast: about 70 ppm. The crystal data sheet does not give its inner (motional) capacitance, so 4 fF is assumed. With 6 fF and no track capacitance it is about 190 ppm. The crystal's own tolerance adds 30 ppm. USB allows 500 ppm.
- The jack C4991936 had only 61 pieces in stock on 28 Dec 2026.
