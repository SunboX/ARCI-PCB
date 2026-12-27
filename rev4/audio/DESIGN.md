# ARCI audio board: design, phase 1

**DRAFT B, NOT FOR ORDER.** The parts are placed. There are no tracks yet. Date: 27 December 2026.

Files: `kicad/audio.kicad_pro` (KiCad 10) and `pdf/audio_schematic_DRAFT.pdf` (one A3 page).

## What changed in draft B

The text from section 1 on was written for draft A. Where it is different, this list and the schematic are right.

| Subject | Draft B |
|---|---|
| 8 V for mic pin 7 (block 7) | Fitted, for the MC-59. Off until the software turns it on |
| DOWN, pin 1 | A direct two-way line for the MC-59 key pad, not through the 74HC14. **Pressed = low.** R17 is 1k, C15 is 100 pF, D10 (BAT54S) is new |
| Pedal and key plugs, J3 and J4 | JST PH with 2 and 3 pins, in place of pin headers |
| Lead to the P4 | Solder the wires into the P4 holes. No pin rows and no sockets |
| Board size | 53 x 25 mm, two M2.5 holes |
| Price and part count | Not calculated again. The numbers below are for draft A |

**Idea, not done: J2 as a 2x10 box header with 2.0 mm pitch.** Then the lead can be half of a ready-made ribbon cable, with no crimping at J2. The 2.0 mm ribbon plug from Samtec (TCSD) is 5.1 mm high, 7.9 mm with strain relief. The JST PHD pair used now is 8.8 mm high. Two things are open: the total height of one chosen header and plug pair, and about 2 mm more width, so the parts beside J2 must move. Decide this before the tracks are drawn.

Still to do: tracks, a printed holder, the noise test, a test of the MC-59 key pad pulses, and a new price.

Tags: **[D]** data sheet or maker page. **[F]** read from the project files. **[C]** calculated. **[A]** assumed. **[N]** not verified. Numbers like [D3] point to the source list at the end.

## 1. Short version

| Subject | Choice |
|---|---|
| Codec | ES8311, the same chip as on the P4 board, at the other I2C address (0x19) |
| Mic amplifier | Only the one inside the codec. No extra 20 dB stage |
| Mic voltage | About 3.0 V through 2.2k, switched by the P4, off at power-up |
| PTT, key, mic up/down | Through one 74HC14. Pressed = high. No power or no lead = low = receive |
| Speaker | Use the amplifier on the P4 board. No speaker parts here |
| Leads | 10-pin mic lead as today, one 20-pin lead to the P4, pedal plug, key plug |
| 8 V for mic pin 7 | Drawn, not fitted. Only the MC-59 needs it |
| Fitted parts per board | 62 (58 SMD parts and 4 plugs) |
| Cost | About 30 USD for 5 bare boards with 2 assembled, before shipping and tax |

**Two things decide if this design is right. Test both before the layout:** the noise with a dynamic mic, and the electret mics at 3 V. See section 11.

## 2. Codec

| | ES8311 (chosen) | ES8388 | NAU88C22 |
|---|---|---|---|
| Mic gain | 0 to 30 dB [D1] | 0 to 24 dB [D2] | not checked |
| Record signal to noise | 100 dB [D1] | 95 dB [D2] | not checked |
| Channels | 1 in, 1 out | 2 in, 2 out | 2 in, 2 out |
| Espressif driver | yes [D3] | yes [D3] | not in the list I read [D3] |
| JLC stock, price | 100,493, 0.55 USD | 29,055, 1.10 USD | 6,846, 1.18 USD |

Reasons for the ES8311:

- It has 6 dB more mic gain and less noise than the ES8388. A dynamic mic needs this.
- Espressif uses it on its own ESP32-P4 board, for speaker and mic [D4]. So the driver is proven on this processor.
- It is mono, small, and needs few parts.

**I2C address.** Pin CE low gives 0x18. Pin CE high gives 0x19 [D1]. The P4 board ties its own ES8311 low, so it is 0x18 [D5]. Here CE goes to 3.3 V, so this one is 0x19. In the Espressif driver the value is 0x32 (0x19 shifted by one). The two chips can share GPIO7 and GPIO8. The P4 board already has 2.2k pull-ups [D5], so this board has none.

**Clock.** The chip can make its clock from the bit clock, but at 8 kHz sampling the bit clock is too slow [D1][C]. So MCLK is wired. Use 256 x the sample rate.

**Supply sequence.** The data sheet gives no sequence [N]. Here 3.3 V comes first, then the analog supply.

**Playback side.** It is not used. That wastes part of a 0.55 USD chip. A record-only chip would need a new driver and new tests. That is not worth it.

## 3. Mic input

Signal path: J1 pin 3, D1 (static), FB1 and C1 (radio filter), C3 1 uF, R1 220R, D2 (clamp), codec MIC1P. The mic ground, pin 4, has the same path to MIC1N. R3 (10R) ties it to board GND. The codec measures between the two wires, so ground noise on the lead mostly cancels.

**Level [C].** Full scale of the codec is 1 Vrms at 3.3 V [D1].

| | Dynamic mic | Electret mic |
|---|---|---|
| Level at the plug | 1.3 mV (task value) | 5 to 50 mV [A] |
| Compared to full scale | -57.7 dB | -46 to -26 dB |
| Loss in 6k input and 2 x 220R | -1.4 dB | about -3 dB [A] |
| Codec gain to use | 30 dB | 6 to 24 dB |
| Result | about -29 dB | about -20 to -10 dB |

Speech peaks are 10 to 15 dB higher than the average [A]. They still fit. The codec can add up to 42 dB more in digital form [D1]. The software can also do it.

**Noise [C].** The codec noise at 30 dB gain, seen at the input, is about 0.3 uV. A 600 ohm mic makes about 0.2 uV by itself in a 4 kHz band. The noise of the gain stage is not in the data sheet [N]. With 10 to 50 nV per root Hz [A] it is 0.6 to 3.2 uV. Then the signal to noise is 52 dB or better. An SSB radio link is usually worse than that [A].

**So there is no extra 20 dB stage.** It would add a chip, four or more parts, and a new place for radio noise to enter. If the bench test fails, add it before the layout.

**Radio noise.** D1 sits at the plug. The ferrite bead (600 ohm at 100 MHz) and 470 pF come next. 2 x 220R and C5 (1 nF) make a second filter at about 360 kHz [C]. The low end starts at about 25 to 50 Hz [C].

**8 V on the mic pin.** The design should survive it for any time [C]:

- D1 starts to conduct above 13.3 V [D6], so it does nothing at 8 V.
- C3 (50 V type) blocks the steady voltage.
- The short pulse at plug-in goes through R1 into D2, which holds the codec pin near its supply.
- D3 stops 8 V from going back into the analog supply.

## 4. Mic voltage (bias)

3.3 V analog, R5 470R with C6 10 uF (filter), Q1 (switch), D3, R4 2.2k, mic line.

- **Off at power-up.** R6 holds Q1 off. The P4 must pull BIAS_EN_N **low** to turn it on. GPIO28 floats at reset [D7], so the mic voltage stays off.
- Open voltage is about 3.0 V [C]. At 0.3 mA the mic gets about 2.3 V [C].
- When it is off, a dynamic mic does not see the filter.
- If it is left on by mistake with a dynamic mic, about 1 mA flows. I expect no damage [A].

| Mic | Type | Setting | Status |
|---|---|---|---|
| HM-36, HM-219, HM-198, MH-48, SSM-75E | electret | on | Built for 5 to 8 V from the radio. 3 V must be tested [N]. All need the Kenwood pin order, so most need an adapter |
| MC-59 | electret | off | Gets its power from pin 7. **No sound without it** [D8] |
| MH-31B1S | dynamic | off | Needs an adapter |
| MC-43S | dynamic | off | Round plug, needs an adapter |
| SSM-75G | not clear | try off first | [N] |

## 5. PTT, key and mic buttons

Each input has a static diode at the plug, 10 nF, 10k to 3.3 V, 10k in series, and one part of the 74HC14.

- **9 V on an input is safe.** The two resistors let about 0.5 mA each into the 3.3 V supply [C].
- A switch may have up to about 2 kohm resistance and still work [C].
- **A press makes the output high.** If the board has no 3.3 V, or the lead is out, the P4 input is low. Low = receive.
- The P4 needs its internal pull-down on all five inputs, so a missing lead reads low.

**What can happen at start or reset of the P4:** this board has only inputs to the P4. It has no output that can key a radio. So transmit can only come from the P4 software. GPIO29, 49 and 50 float at reset [D7]. The state of these pins does not matter while the software is not running.

Software rules. They are part of the safety:

1. After start, see PTT and both key inputs **released** for 50 ms before transmit is allowed.
2. Debounce 5 ms.
3. Allow transmit only while the codec answers on I2C. This shows that the board is there and has power.
4. Stop transmit when the network link is lost, and after a maximum time.

**Remaining risk:** if all ground wires in the lead break but 3.3 V stays, the inputs are not defined. There are five ground wires, so this is unlikely. Rule 3 also helps.

**Mic up and down (pins 1 and 8): yes, read them.** The chip has six parts and PTT and key use three. The cost is eight small parts. With an MC-59, pin 1 carries key pad data [D8], so the software must ignore it. The MC-59 key pad is not supported. Pin 2 is not used by the TS-480. It goes to test point TP4 only.

**Foot pedal.** Today the pedal goes to H10 on the rear board, which connects to H8. When the mic lead moves to this board, **H10 no longer reaches anything**. So move the pedal lead to J3 here. The pin order is the same: 1 PTT, 2 GND. The rear board does not change.

**Key or paddle.** J4 has tip, ring and sleeve. A straight key uses tip. Sleeve is GND.

## 6. Speaker

**Use the amplifier on the P4 board (NS4150B).** Reasons:

- It is there, it has its own codec, and it can be turned off by GPIO53 [D5]. No new parts.
- It gives about 1.3 W into 8 ohm at 5 V. This is a reading from a poorly readable table [N]. For voice in a small box this should be enough [A].
- A separate amplifier like the TPA302 has a stock of only 5 at JLC, at 5.71 USD. It also needs large capacitors and space.

**The lead:** P4 speaker plug (2-pin, 1.25 mm) to H9 on the rear board, **pin 2 and pin 3** [F]. First remove the two links on H9, or the RRC is joined to the amplifier.

**Danger: the output is a bridge.** Both wires carry signal. **Neither wire may touch GND.** I checked the rear board files: no fitted part joins these lines to GND on this side of H9 [F]. But the sleeve of the phones jack is on SPK_RET. So never plug a cable to grounded equipment (a PC, an active speaker) into the phones jack. Headphones only.

The amplifier switches at about 400 kHz [D9]. A long lead can send out radio noise. Twist the two wires and keep them short. Put two ferrite beads in the lead if the test shows noise.

## 7. Plugs

### J1, hand mic (JST PHD 2x5, B10B-PHDSS)

Same plug, same order and same pad positions as H8 on the rear board. I checked H8, the front board J2 and the KiCad footprint [F]. The existing lead can move over.

| Pin | Kenwood use | Net here |
|---|---|---|
| 1 | DOWN (MC-59: key pad data) | MIC_DOWN |
| 2 | not used (MC-59: hook) | MIC_PIN2, test point |
| 3 | MIC | MIC_HOT |
| 4 | MIC GND | MIC_GND, 10R to GND |
| 5 | PTT | PTT_IN |
| 6 | GND | GND |
| 7 | +8 V | MIC_8V, open when block 7 is not fitted |
| 8 | UP (MC-59: not connected) | MIC_UP |
| 9, 10 | cable shield | GND |

### J2, lead to the P4 board (JST PHD 2x10, B20B-PHDSS)

| J2 | P4 header pin | P4 name | Use | Direction | State at P4 reset |
|---|---|---|---|---|---|
| 1 | 39 | VSYS | 5 V | in | |
| 2 | 38 | GND | GND | | |
| 3 | 36 | 3V3 | 3.3 V | in | |
| 4 | 35 | GPIO20 | V8_EN, high = on | from P4 | floats |
| 5 | 34 | GPIO21 | DOWN | to P4 | floats |
| 6 | 33 | GND | GND | | |
| 7 | 32 | GPIO22 | UP | to P4 | floats |
| 8 | 16 | GPIO8 | I2C SCL | both | shared with the P4 board |
| 9 | 17 | GPIO7 | I2C SDA | both | shared with the P4 board |
| 10 | 18 | GND | GND | | |
| 11 | 1 | GPIO52 | MCLK | from P4 | floats |
| 12 | 2 | GPIO51 | BCLK | from P4 | floats |
| 13 | 3 | GND | GND | | |
| 14 | 4 | GPIO31 | WS | from P4 | floats |
| 15 | 5 | GPIO30 | codec data | to P4 | floats |
| 16 | 6 | GPIO29 | PTT | to P4 | floats |
| 17 | 7 | GPIO28 | BIAS_EN_N, low = on | from P4 | floats |
| 18 | 8 | GND | GND | | |
| 19 | 9 | GPIO50 | key tip | to P4 | floats |
| 20 | 10 | GPIO49 | key ring | to P4 | floats |

Header positions are from the Waveshare schematic [D5]. Pin states are from the P4 data sheet [D7].

**Why these pins.** All are free on the board and use 3.3 V. I avoided:

- GPIO34 to 38: the P4 reads these at start.
- GPIO46 to 48: they follow the SD card supply.
- GPIO24 to 27: USB.
- GPIO2 to 5: debug port. GPIO2 and 3 stay free for CAT.
- GPIO9 to 13 and 53: the codec and amplifier on the P4 board.

> **Replaced on 27 December 2026:** no pin rows and no sockets on the P4, they do not fit in the case. Solder the wires straight into holes 1-10, 16-18, 32-36, 38 and 39. Leave hole 37 empty. Ends at most 0.8 mm on the front side.

**The P4 end of the lead** has three 2.54 mm sockets on pin rows that you solder on the P4 board:

- 1x10 on pins 1 to 10
- 1x3 on pins 16 to 18
- 1x8 on pins 32 to 39. Pin 37 stays empty.

**Warning:** these sockets have no key. The 1x8 socket carries 5 V. If it is moved by one pin it can short 5 V to GND. Mark pin 1 and use glue or a small printed holder.

Keep the lead to 200 mm or less [A]. The clock lines have 100R in series on this board. For BCLK, WS and MCLK the P4 end would be the better place, but the resistor still softens the edges at the codec.

The 20-pin plug cannot go into the 10-pin plug, so the two leads cannot be swapped.

### J3 and J4 (pin headers, 2.54 mm)

| Plug | Pin 1 | Pin 2 | Pin 3 |
|---|---|---|---|
| J3 pedal | PTT | GND | |
| J4 key | tip | ring | sleeve, GND |

## 8. Power

| Supply | Feeds | Current |
|---|---|---|
| 3.3 V from the P4 board, FB4, 10 uF | codec digital side, 74HC14, pull-ups | about 10 mA [C] |
| 5 V from the P4 board, FB3, 10 uF, U3 | codec analog side, mic voltage | up to about 15 mA [C] |
| Option block 7 | mic pin 7 | up to 144 mA from 5 V at a short [D10] |

- Plan with 50 mA maximum, or 200 mA with the 8 V option fitted. Both fit in the 1.34 A that the rear board gives the display and this board.
- Do not use H4 on the rear board. It gives only about 0.2 A.
- U3 (ME6211, 3.3 V) makes a clean supply for the mic side. It starts only when the 3.3 V from the P4 board is there.
- I did not find a limit for the 3.3 V pin of the P4 board [N]. 10 mA is small.

## 9. Option: 8 V on pin 7

U4 (TPS2553) switches 5 V and limits the current. U5 (MT3608) makes 8.1 V from it. It is off at start because of R21.

- 11 parts, 94 mm2, and about 0.75 USD of parts. Three more part types with a loading fee, so about 10 USD per order.
- Only the MC-59 needs it. It asks for 8 V +/-10 % and less than 12 mA [D8]. All sound from this mic needs that supply.

**My advice: drop it, unless you own an MC-59 or plan to buy one.** It is a switching supply next to a 1 mV mic input, for one mic. The start-up of U5 behind the current limit is also not proven [N]. It is in the drawing, marked DNP, so you can decide. If you drop it, V8_EN becomes a spare wire.

## 10. Size, parts and cost

### Size

The courtyard is the area of a part with its free margin, from the KiCad footprints [C].

| Group | mm2 |
|---|---|
| Fitted SMD parts | 366 |
| Plugs J1 to J4 | 266 |
| Holes and test points | 74 |
| Option block 7 | 94 |
| **Total** | **800** |
| Board 40 x 39 mm | 1560 |

That is 51 % with the option and 45 % without. It fits with all parts on one side. 4 layers with a full GND layer is my advice. **Measured in the 3D model after this was written: 40 x 39 x 16 mm does not fit. The space is 54 x 26 x 14 mm (or 54 x 32 x 14), everything included, with the leads to the right. The layout must use that size.** I did not find the height of the mated PHD plug [N].

### Parts

JLC stock and price for one piece, read live on 27 December 2026.

| Ref | Value | Part | LCSC | Class | Stock | USD |
|---|---|---|---|---|---|---|
| U1 | ES8311 | ES8311 | C962342 | Extended | 100,493 | 0.554 |
| U2 | 74HC14D | 74HC14D,653 | C5605 | Basic | 295,707 | 0.073 |
| U3 | 3.3 V regulator | ME6211C33M5G-N | C82942 | Extended | 149,518 | 0.054 |
| Q1 | AO3401A | AO3401A | C15127 | Basic | 1,505,209 | 0.079 |
| D1, D4 to D8 | SD12C | SD12C | C502534 | Extended | 30,916 | 0.037 |
| D2 | BAT54S | BAT54S | C8592 | Extended | 221,924 | 0.024 |
| D3 | B5819W | B5819W | C8598 | Basic | 1,394,725 | 0.024 |
| FB1 to FB4 | 600R at 100 MHz | GZ1608D601TF | C1002 | Basic | 679,367 | 0.011 |
| C1, C2 | 470 pF | 0603B471K500NT | C1620 | Basic | 976,110 | 0.004 |
| C5 | 1 nF | CL10B102KB8NNNC | C1588 | Basic | 2,628,294 | 0.006 |
| C14 to C18 | 10 nF | 0603B103K500NT | C57112 | Basic | 6,930,151 | 0.005 |
| C10, C11, C12, C22 | 100 nF | CC0603KRX7R9BB104 | C14663 | Basic | 30,312,279 | 0.004 |
| C3, C4, C7, C8, C9, C13 | 1 uF 50 V | CL10A105KB8NNNC | C15849 | Basic | 11,831,973 | 0.009 |
| C6, C19, C20, C21 | 10 uF 25 V | CL21A106KAYNNNE | C15850 | Basic | 9,411,799 | 0.022 |
| R3 | 10R | 0603WAF100JT5E | C22859 | Basic | 4,393,458 | 0.001 |
| R7 to R10 | 100R | 0603WAF1000T5E | C22775 | Basic | 11,214,363 | 0.001 |
| R1, R2 | 220R | 0603WAF2200T5E | C22962 | Basic | 2,780,395 | 0.002 |
| R5 | 470R | 0603WAF4700T5E | C23179 | Basic | 4,298,458 | 0.002 |
| R4 | 2.2k | 0603WAF2201T5E | C4190 | Basic | 4,043,167 | 0.002 |
| R11 to R20 | 10k | 0603WAF1002T5E | C25804 | Basic | 53,751,272 | 0.001 |
| R6 | 100k | 0603WAF1003T5E | C25803 | Basic | 15,703,561 | 0.002 |
| J1 | 10-pin PHD | B10B-PHDSS(LF)(SN) | C471519 | Extended | 14,249 | 0.313 |
| J2 | 20-pin PHD | B20B-PHDSS(LF)(SN) | C471521 | Extended | 5,830 | 0.565 |
| J3 | 1x2 header | PZ254V-11-02P | C492401 | Extended | 482,673 | 0.017 |
| J4 | 1x3 header | PZ254V-11-03P | C2937625 | Extended | 958,158 | 0.019 |

**Option block 7, not fitted:**

| Ref | Value | Part | LCSC | Class | Stock | USD |
|---|---|---|---|---|---|---|
| U4 | current limit switch | TPS2553DBVR | C55266 | Extended | 22,999 | 0.539 |
| U5 | step-up supply | MT3608 | C84817 | Extended | 137,509 | 0.049 |
| L1 | 10 uH | SWPA4030S100MT | C38117 | Extended | 66,201 | 0.048 |
| D9 | B5819W | B5819W | C8598 | Basic | 1,394,725 | 0.024 |
| C23 to C25 | 10 uF 25 V | CL21A106KAYNNNE | C15850 | Basic | 9,411,799 | 0.022 |
| R21 | 100k | 0603WAF1003T5E | C25803 | Basic | 15,703,561 | 0.002 |
| R22 | 220k | 0603WAF2203T5E | C22961 | Basic | 661,332 | 0.002 |
| R23 | 150k | 0603WAF1503T5E | C22807 | Basic | 938,482 | 0.002 |
| R24 | 12k | 0603WAF1202T5E | C22790 | Basic | 1,321,439 | 0.002 |

**For the lead** (not on the board): PHDR-10VS and PHDR-20VS housings (C594794 is the 20-pin one, stock 1,708), and contacts SPHD-001T-P0.5 (C246755, stock 443,721). The contacts need a crimp tool.

### Cost: 5 boards, 2 of them assembled

| Item | USD |
|---|---|
| Set-up and stencil [D11] | 9.71 |
| 4 Extended SMD part types x 3.07 | 12.28 |
| 304 SMD joints | 0.49 |
| SMD parts for 2 boards | 2.59 |
| Plugs for 2 boards, you solder them | 1.83 |
| 5 bare boards, 2 layers | 2 to 3 |
| **Total** | **about 30** |

This is without shipping, tax and leads. 4 layers cost a few USD more [A]. If JLC solders the plugs, add at least 5 USD. A loading fee for plugs may come on top [N].

## 11. Bench tests before the layout

Do 1 to 3 first. They can change the circuit. You need a small ES8311 module, or the codec on the P4 board itself.

1. **Noise with a dynamic mic.** Set the gain to 30 dB. Record 10 s of silence with 600 ohm at the input, then normal speech. *Pass:* speech is 45 dB or more above the noise. *Fail:* add a 20 dB stage.
2. **Electret mics at 3 V.** Put two AA cells and 2.2k on the mic line, with 1 uF to the recorder. Test each electret mic you own. *Pass:* clear speech, no distortion. *Fail:* the mic voltage must come from 5 V.
3. **Only if you own an MC-59.** Feed pin 7 from a lab supply at 5 V, then 8 V, limited to 20 mA. If 5 V works, U5 is not needed.
4. **Speaker.** Connect the P4 board to a spare 8 ohm speaker with the planned lead length. Listen for loudness. Then listen on the receiver on 160 m to 10 m for new noise.
5. **Second codec.** Connect a module at address 0x19 with the planned lead. *Pass:* the P4 finds 0x18 and 0x19, and records and plays at the same time for one hour.
6. **PTT at start.** Hold PTT while the P4 starts and resets, 20 times. *Pass:* the software never reports transmit until PTT is released and pressed again.
7. **Space.** Cut a 40 x 39 mm piece of card, put the plugs on it, and check the height with the leads in.

## 12. Questions for the owner

1. **Do you own an MC-59, or plan to buy one?** My advice: if not, drop the 8 V block.
2. **Which electret mics do you own?** My advice: test those only (test 2). 3 V is then enough or not enough, and we know it.
3. **Is it all right that the phones jack is for headphones only?** My advice: yes. A cable to grounded equipment can damage the amplifier.
4. **Will you solder pin rows on the P4 board and crimp the PHD lead?** My advice: yes, with a printed holder for the three sockets.

## 13. Checks done

- KiCad electrical check: 0 errors, 0 warnings. No exclusions. I also ran it on a copy with the four checks that KiCad turns off by default. See the note below.
- Netlist: 97 pins of all chips, transistor, diodes with direction and plugs, compared with a list typed from the data sheets and board files. 0 differences.
- Every footprint has the same pad numbers as its symbol.
- I looked at the PDF page as a picture. No text or symbols overlap, except the red DNP crosses that KiCad draws over block 7.
- Result of that second run: 0 errors and 7 warnings, all the same one. The KiCad 74HC14 symbol suggests a DIP footprint and I use SOIC-14. The pin numbers are the same in both packages, so this is correct.

## 14. Not verified

- Noise of the gain stage in the ES8311.
- All electret mics at 3 V. I have no data sheets for most of them.
- SSM-75G type.
- Start-up of U5 behind the 0.12 A limit of U4.
- Height of the mated PHD plug, and the real free space.
- Speaker power at 8 ohm and 5 V. The NS4150 data sheet I found is for the NS4150, not the NS4150B.
- Radio noise from the speaker lead.
- Whether JLC accepts the ES8311 package (0.4 mm pitch) in Economic assembly.
- JLC can change stock and prices any day.

## 15. Sources

- [D1] ES8311 data sheet Rev 10.0, Everest. https://www.lcsc.com/product-detail/C962342.html
- [D2] ES8388 data sheet Rev 5.0, Everest. https://www.lcsc.com/product-detail/C365736.html
- [D3] Espressif codec driver, version 1.6.2. https://components.espressif.com/components/espressif/esp_codec_dev
- [D4] Espressif ESP32-P4 board support. https://components.espressif.com/components/espressif/esp32_p4_function_ev_board
- [D5] Waveshare ESP32-P4-WIFI6 schematic (PDF from the Waveshare wiki)
- [D6] SD12C, MDD. https://www.lcsc.com/product-detail/C502534.html
- [D7] ESP32-P4 data sheet v0.7, pin tables. Espressif
- [D8] Kenwood MC-59 service manual. https://www.manuals.repeater-builder.com/Kenwood/mc/MC-59_B51-8804-00.pdf
- [D9] NS4150 data sheet V1.0, Nsiway (Chinese)
- [D10] TPS2553 data sheet. https://www.ti.com/lit/ds/symlink/tps2553.pdf
- [D11] JLC assembly prices. https://jlcpcb.com/help/article/pcb-assembly-price
- Pin order of the other parts: data sheets from LCSC for C82942, C5605, C8592, C15127, C8598, C84817
- Kenwood plug order: https://www.qsl.net/lu1ea/conectores/microfonos.htm and [D8]
