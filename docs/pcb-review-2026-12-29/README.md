# ARCI PCB review · 29 December 2026

**Decision** — Hold the standard two-socket rear board for an input-power correction before a production order. The existing layout can support a supervised engineering prototype with known sources, a controlled population and a disconnected transmitter. The front keys, mic and V37 are the best candidates for prototype orders once the mechanical checks below pass. Keep both OpenRRC designs on hold for assembly review.

This review uses the working files, including local edits and untracked fabrication packages, at Git base `d01a793`. It covers ten designs including the optional large rear board. ARCI-SMT, its backups, the superseded audio board, firmware and the bought P4 boards were outside the design review. References to their behavior are interface assumptions. No design or order file was changed.

[Pin-by-pin comparison](pin-map.csv) · [BOM and placement comparison](assembly.csv) · [KiCad reports, analysis summaries, hashes and ngspice results](checks.zip)

## Release decisions and critical findings

| Priority | Board and evidence | Decision |
|---|---|---|
| High · R1 | Both rear designs, J102, F2, C3, C4. 48 µF ahead of U3 versus a 10 µF pre-attach budget. High confidence, files and USB specification. | Revise the two-socket population before general use. The one-cable option omits this circuit. |
| High · R2 | Both rear designs. CC pins only have pull-downs. Removing external power can transfer the load to a lower-rated PC. High confidence, nets and USB specification. | Restrict prototypes to known sources. A general-purpose build needs current detection and load management. |
| High · I1 | Parked OpenRRC interface, J102 pin 5. R116 exceeds its rating at the documented 50 mA. High confidence, assembly list and calculation. | Withdraw that load rating. Do not connect a radio on that basis. |
| High · B1 | ARCI-Breakout. 121 unconnected items, duplicate U4 pin 29, missing ground pads and obsolete board content. High confidence, KiCad. | No fabrication. Reconcile schematic and board before routing. |
| Assembly hold · C1 | Both OpenRRC boards. Two exposed via drills under U1 paste. High confidence in geometry, medium in effect. | Agree on fill, plating or stencil changes with the assembler. |
| Integration hold · R3, C2 | Shared display power, mic bias and 8 V startup, contact faults and radio keying. Medium confidence, load estimates and circuit analysis. | Qualify the assembled system before radio operation. |

| Design | Readiness | Schematic refs / PCB footprints | Matching pin nets | Vias / reported drill hits | Factory placements |
|---|---|---:|---:|---:|---:|
| [Simple rear 4S](../../rev4/rear_io_simple/) | Controlled prototype only | 72 / 72 | 230 | 143 / 201 | 56 standard, 44 one cable |
| [OpenRRC core A](../../rev4/openrrc_core/) | Hold for assembly and mic checks | 78 / 78 | 210 | 56 / 93 | 67 |
| [OpenRRC interface C](../../rev4/openrrc_interface/) | Keep parked | 159 / 159 | 412 | 138 / 248 | 67 core only, 127 full |
| [KeyL E](../../rev4/KeyL/) | Prototype after cap fit, omit D11 | 28 / 28 | 76 | 20 / 34 | 22 |
| [KeyR D](../../rev4/KeyR/) | Prototype after cap fit | 33 / 33 | 90 | 21 / 35 | 28 |
| [Mic C](../../rev4/mic/) | Bare prototype after plug fit | 11 / 11 | 31 | 1 / 30 | Hand assembly |
| [V37 A](../../rev4/encoders_V37/) | Prototype after shaft and clamp tests | 43 / 43 | 110 | 33 / 73 | 35 |
| [V30 C](../../rev4/old/encoders_V30/) | Reference only | 60 / 60 | 154 | 15 / 73 | 48 |
| [ARCI-Breakout](../../ARCI/ARCI-Breakout.kicad_pro) | Incomplete | 23 / 51 | See B1 | 5 / no package | None |
| [Large rear 4 draft](../../rev4/rear_io/) | Keep draft | 106 / 106 | 344 | 214 / 323 | 66 base, 72 with COM1 |

Counts include mechanical references. Matching pins count each numbered, nonempty net once per reference, including named no-connects. Drill hits are the Gerber analyzer’s counts, which can treat slots differently from round holes. The [comparison file](pin-map.csv) lists all pins by component and the different pin numbers in the last column. The PCB and schematic agreeing does not establish physical part orientation or correct external wiring.

## Simple rear I/O · power and signal review

### R1 · Charger inrush and pre-attach capacitance

**High confidence.** The [power sheet](../../rev4/rear_io_simple/kicad/power.kicad_sch) connects J102 VBUS through F2 to VBUS_EXT. C3 (47 µF) and C4 (1 µF) go from there to ground. The [standard list](../../rev4/rear_io_simple/fab/rear_io_simple_rev4S_bom_jlc.csv) fits both. The large rear board repeats this arrangement. The cold PTC does not isolate capacitance. The TPS2116 ramps its output, so it controls C5/C6 charging but cannot control these **input** capacitors. The project’s 5.8 µF calculation applies to J101.

[USB Type-C R2.4, Table 4-3](https://e2e.ti.com/cfs-file/__key/communityserver-discussions-components-files/196/USB-Type_2D00_C-Spec-R2.4-_2D00_-October-2024.pdf#page=153) limits receptacle capacitance outside Attached.SNK to 10 µF. Nominally 48 µF is 4.8 times that and stores 240 µC at 5 V. Even a 20% low C3 alone is 37.6 µF. A simple 5 V / 100 µs ramp through an assumed 0.2 Ω into 48 µF reached 2.40 A in ngspice. That illustrates sensitivity to slew, with no cable inductance, other loads or source limit modeled.

**Prototype correction to evaluate** — Leave C3 empty on a trial unit, retain C4 and the downstream bulk, and remeasure hot-plug overshoot, dip and source handover with the intended cables. If input bulk proves necessary, isolate it with a controlled switch after attach. Recheck stability and surge margin before revising the factory BOM. Do not substitute the one-cable links in a dual-input build.

### R2 · Charger removal can overload a PC

**High confidence.** J101 A5/B5 end at R1/R2 and J102 A5/B5 at R3/R4, all 5.1 kΩ to ground. No CC voltage is measured. U3 selects by input voltage. U4 and U5 are enabled from 5V_SYS irrespective of the advertised current. The PC can therefore become the primary source as the charger droops or is unplugged, even if the user expected it to carry only hub current. The same issue applies to a fixed one-cable build with an unsuitable source. A resettable fuse does not enforce a port’s advertised current.

[USB Type-C R2.4, Type-C current advertisement](https://e2e.ti.com/cfs-file/__key/communityserver-discussions-components-files/196/USB-Type_2D00_C-Spec-R2.4-_2D00_-October-2024.pdf#page=227) requires a sink using elevated current to monitor the offer and adjust consumption. For a private prototype, use known 5 V / 3 A sources on **both** inputs and inhibit TX during changes. For interchangeable ports, detect available current and shed loads or inhibit fallback until permitted. Fixed 5 V operation does not require requesting a higher PD voltage.

### R3 · Power tree, tolerances and thermal margin

J101 → F1 → VBUS_PC powers U11 → U1 independently and feeds U3 VIN2. J102 → F2 → VBUS_EXT feeds U3 VIN1 and MODE. R6/R7 set PR1. U3 output → U4 → H1, and U5 → **both H3 and H5**. H2 and H4 have no pin 1 power. H3 also bears any P4-supplied core current. The one-cable list omits U3, J102 and charger parts, fitting R41/R42 instead. Both lists omit R37/R39. Never combine either bypass link with the dual-source population.

The [TPS2116 pin table, electrical characteristics and application example](https://www.ti.com/lit/ds/symlink/tps2116.pdf) support the priority wiring. With 1% resistors and the 0.92–1.08 V reference, the threshold spans 3.63–4.39 V. A nominal 4 V threshold allows downstream brownout before changeover. C5 and C6 alone take approximately 0.68 A on a 5 V, 1.7 ms startup ramp, in addition to any simultaneous load. There is no guaranteed seamless transfer.

[TI TPS2553, pp. 4–5 and equations 1–3 on pp. 16–17](https://www.ti.com/lit/ds/symlink/tps2553.pdf) give these current thresholds with 1% resistor extremes. These are trip points, not continuous ratings.

| Board / branch | ILIM resistor | Minimum / nominal / maximum, A |
|---|---:|---:|
| Simple U4, H1 | R12 47 kΩ | 0.500 / 0.557 / 0.622 |
| Simple U5, H3 + H5 | R13 15 kΩ | 1.594 / 1.699 / 1.819 |
| Both U11, hub | R32 49.9 kΩ | 0.470 / 0.525 / 0.588 |
| Large U4, main | R12 43 kΩ | 0.547 / 0.607 / 0.676 |
| Large U5, display | R13 18 kΩ | 1.325 / 1.422 / 1.533 |
| Both OpenRRC U4, boost input | R22 220 kΩ | 0.104 / 0.123 / 0.146 |
| Interface U101, panel input | R102 20 kΩ | 1.190 / 1.283 / 1.388 |

**High confidence in thresholds, medium in load estimates.** Simple U4 reaches its low limit at 499.7 mA. U5 can limit before the estimated 1.6 A peak. Its 1.5 A continuous rating applies even with a higher limit setting. A simultaneous 1.60 A P4/display peak and 50–170 mA core draw would give 1.65–1.77 A if the peak excludes the core. Avoid double counting by measuring at U5. With H1 at 0.50 A the combined demand could be 2.15–2.27 A. Do not decrease R13 to compensate.

At both high thresholds, 2.441 A leaves about 59 mA to U3’s 2.5 A limit before other loads. Using the 5 V, 60 mΩ upper value as an estimate gives 0.36 W at U3. A separate U11 overload on PC power can take the combined demand to about 3.03 A. The [project’s fuse derating](../../rev4/rear_io_simple/README.md) already puts the 40 °C hold current at 2.45 A. These are stress cases. Measure case temperature, rail minimum and steady current at full backlight, active network, audio and mic startup. Record both USB input currents during unplug and an H3 short with a protected dummy load.

### R4 · Hub, ESD and routing

**High confidence in layout, medium in behavior.** [WCH CH334/335 §6.1](https://cdn-learn.adafruit.com/assets/assets/000/131/435/original/CH334DS1.PDF#page=28) matches U1 port order, upstream D−/D+ on 10/11, supply on 12/13 and Y1 on 15/16. The oscillator includes internal capacitors. C13/C14 are on HUB_5V and C15/C16 on HUB_3V3. R30/R31 put U11 EN at about 1.51 V at 5 V and 1.33 V at 4.42 V, above TI’s 1.1 V high requirement. This enables the hub even if its rail is marginal. Check enumeration at minimum cable-end voltage.

| Pair | Simple D− / D+ copper, mm | Absolute difference, mm |
|---|---:|---:|
| PC | 12.228 / 11.219 | 1.009 |
| H1 | 23.727 / 24.871 | 1.144 |
| H2 | 24.698 / 28.688 | 3.990 |
| H3 | 39.528 / 37.658 | 1.870 |
| H4 | 50.431 / 49.434 | 0.997 |

These are summed track lengths, including receptacle branches. Both boards keep the pairs on F.Cu without signal vias. Projecting trace centrelines onto filled In1 ground gives full upstream coverage. The apparent gaps at the downstream ends coincide with through-hole header antipads. H2 has the largest mismatch, H4 the longest route. Neither the sums nor the specified 0.25 mm width / 0.18 mm gap certify impedance. Use the specified JLC04161H-7628 stack, short paired leads and test all used ports in both plug orientations. With charger power only, check for current into the unpowered hub through live downstream data pins, then reconnect the PC and check recovery.

[Assembly preview instructions](../../rev4/rear_io_simple/fab/rear_io_simple_rev4S_preview_check.csv) agree with the top-view pad coordinates. Pin 1 is lower left on U2/U12 and upper left on U13. C3 positive is at the top and C5 positive at the left. J101/J102 have an intentional-looking −1.562 mm CPL Y offset against the KiCad origin. Confirm body position and pins in the assembler’s preview, including the four plated shell slots per socket. The slots have no paste. Confirm soldering separately. The C5 courtyard ends 0.05 mm from the edge, so ask where the depanel tabs will be, especially around C5 and R31. A courtyard is larger than the package.

## OpenRRC core and inter-board wiring

### C1 · Codec assembly risk on both OpenRRC boards

**High confidence in geometry, medium in impact.** In the [core PCB](../../rev4/openrrc_core/kicad/openrrc_core.kicad_pcb) and [interface PCB](../../rev4/openrrc_interface/kicad/openrrc_interface.kicad_pcb), U1 pad 21 is centered at (126.000, 62.000) mm. F.Mask opens 1.70 × 1.70 mm. The plated drill files put 0.30 mm holes at (125.700, 61.700) and (126.300, 62.300). Two F.Paste windows are centered at (125.575, 61.575) and (126.425, 62.425). Each drill center is only 0.125 mm off the corresponding window center on each axis.

![U1 mask, stencil and plated drill geometry](codec-pad.svg)

Open vias can wick solder away from the exposed ground joint during reflow. [JLCPCB describes the effect and filled, plated vias](https://jlcpcb.com/news/free-via-in-pad-6-20-layer-pcbs-pofv). The drill and paste files alone cannot establish via filling. Resolve the process before assembly. Use filled and capped vias, move the holes out of the paste area while keeping short ground connections, or agree a stencil and plugging plan with the assembler. Inspect the first joint by X-ray if available. Check U1 pin 1 at the upper right with J2 on the left, at (126.8, 60.55) mm. Also resolve the [twelve near-edge parts](../../rev4/openrrc_core/README.md) with the assembler.

### C2 · PTT, key and mic faults

**High confidence in pin order.** Both cable routes agree across the selected boards. Count by pad number on each housing, allowing for mirrored views of the mating faces.

| Lead | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9–10 |
|---|---|---|---|---|---|---|---|---|---|
| Simple H11 → core J3 | R35 feed ends open | PTT | DOT | DASH | GND | | | | |
| Front mic J2 → core J1 | DOWN | TP4 only | MIC | MIC return | PTT | GND | Switched 8 V | UP | Shield to GND |

H11 is XH and J3 is PH. Reversal takes rear DASH to PTT. A mono key plug then grounds the PTT input through R40. Mic pin 4 returns through FB2 and R3 (10 Ω) on the core. Pin 6 is the switch return. Keep them separate. Check plug polarity by continuity before enabling 8 V.

**High confidence in protection gap, conditional fault.** The [core notes](../../rev4/openrrc_core/README.md#levels-and-faults) estimate 4.5 mA into a P4 pin during an 8 V PTT fault. D4 is SD12C, R16 is 1 kΩ and D11 isolates the pull-up. At 8.1 V an assumed 3.6 V clamp must absorb 4.5 mA. The [ESP32-P4 DC table 5-4](https://documentation.espressif.com/esp32-p4_datasheet_en.pdf#page=89) ends the high input range at VDD + 0.3 V. It does not establish safe continuous injection. UP through R18 has a similar exposure. A clamp to a local rail that can go missing could assert PTT. If miswire survival is required, use a fault-tolerant input stage that defaults to released with either supply absent. Evaluate faults on a dummy receiver. Do not inject 8 V into the P4.

**Medium confidence in timing.** Rear C30 and core C17 are parallel on PTT, totaling 20 nF, plus two 1 nF jack-side capacitors behind separate 1 kΩ resistors. DOT and DASH lack the extra C17. An ngspice step with a 100 Ω footswitch contact, 45 kΩ internal pull-up, generic diode and 10 kΩ external pull-up gave 0.341 V closed, 37 µs to fall below 0.825 V and 318 µs after release to exceed 2.475 V. The [rear estimate](../../rev4/rear_io_simple/README.md) of 0.15 ms for all three lines is optimistic for combined PTT. The 5 ms filter still has ample modeled margin. This excludes bounce and RF pickup. MC-59 DOWN remains uncertain near the low threshold.

Use firmware pull-ups on all five inputs. Require 5 ms settling, then 50 ms continuously released before arming, with DASH ignored only in configured straight-key mode. Repeat after reset and power loss. Test held contacts, insertion, mono operation, link loss, timeout and reconnect with transmit disabled.

### C3 · Audio, boost and EMC

**High confidence in topology.** [ES8311 pp. 3–5](https://dl.espressif.com/dl/schematics/Audio_ES8311.pdf#page=3) supports the control and audio pin assignments. CE pin 20 is high for the second codec, pin 9 grounded for record-only use, ADC input on 17/18 and 1 µF each on 14–16. FB4 supplies the digital side. U3 makes the analog rail from filtered 5 V. The ME6211C33 mapping matches the [C-series SOT-23-5 table](https://partsplanai.com/datasheet/7e33d6651f019782b16169a5b26b7cad43e9d462b5e25dc54815b458f88fd59b/microne-me6211c33m5g). Q1 switches bias through R5, D3 and R4. Start with bias and 8 V off. R19/R20 are omitted. Check controller-side I²C pull-ups and scan for 0x18 and 0x19 before streaming.

**Medium confidence in startup and noise risk.** The [MT3608 feedback table](https://mit.ek.dk/media/gplat2ay/mt3608_datasheet.pdf#page=2) gives 0.6 × (1 + 150/12) = 8.10 V for U5. U4 limits input current. If R23 opens, U5 loses regulation with no independent overvoltage cutoff. Add protection if mic survival under a feedback fault is required. At 4.4 V, 104 mA and an assumed 80% efficiency the steady 8.1 V budget is about 45 mA before startup energy. This does not prove MC-59 startup. Try 0, 10, 20 mA dummy loads and the measured mic load with cold starts and V8_EN cycling. Recalculate FB3 and the H3 budget before lowering R22.

U5’s switch net totals 9.33 mm of front copper with ground beneath it. U5 and U1 centers are 8.40 mm apart. C11’s supply pad is about 2.55 mm from U1 pin 4 and C12 about 2.10 mm from pin 11. BCLK and MCLK cross local openings around J2 and routing. A filled-zone projection puts 3.15 mm of the 12.31 mm connector-side BCLK trace outside the back pour, including pad clearances. R7–R9 are on the receiving board, so they cannot act as source termination at the P4. Keep all five J2 ground wires, minimize lead length and drive strength, and scope MCLK at U1. Compare recordings at fixed gain with boost off, lightly loaded and loaded, and with network traffic active.

## Parked OpenRRC interface · additional issues

### I1 · J102 OD rating must change

**High confidence.** The [connector table](../../rev4/openrrc_interface/README.md#plugs) allows 12 V and 50 mA. J102 pin 5 runs through R116 to Q101’s drain. The [full BOM](../../rev4/openrrc_interface/fab/DRAFT_NOT_FOR_ORDER/openrrc_interface_DRAFT_FULL_bom_jlc.csv) specifies [C22775, 100 Ω, 100 mW](https://jlcpcb.com/partdetail/C22775). At 50 mA the resistor drops **5 V** and dissipates **250 mW**, 2.5 times its rating. Even a 12 V source with a 240 Ω pull-up gives about 35.3 mA with R116 in circuit, 3.53 V at the supposed low and 125 mW in R116.

For a future standalone build, define the receiver’s low threshold and current. If 0.8 V is required, 100 Ω permits less than 8 mA after allowing for Q101 and wiring. At 50 mA the total resistance would need to be below 16 Ω for that logic level. Check fault, pulse and thermal ratings. Higher wattage alone leaves the voltage problem. This circuit is absent on the core.

### I2 · Panel rail and serial interface

**High confidence in configuration, medium in behavior.** JP1 is made and JP2 open, giving 12 kΩ in parallel with 120 kΩ and nominally 8.85 V. Both made give 9.60 V. U101’s low threshold is 1.19 A. At 4.4 V and 82% assumed efficiency, about 0.49 A is available at 8.85 V. At 0.30 A output the total conversion loss is roughly 0.58 W. The project’s extreme 3.1 A combined load exceeds the proposed 3 A supply. The P4 feed capability and actual panel load remain unknown. Use a current-limited dummy load to characterize startup, D113/Q102 cutoff and overshoot before connecting a panel. Check cable views independently. Leave VPANEL disconnected at the radio end.

JP3 defaults to 5 V. U104 and U105 directions agree with the [SN74LVC1T45 function table and DC limits](https://www.ti.com/lit/ds/symlink/sn74lvc1t45.pdf). A 5 V B-side input needs at least 3.5 V high. If a 3.3 V push-pull radio drives RX, R114 (1 kΩ) and R113 (10 kΩ to 5 V) give about 3.455 V at U105, below that threshold. Match JP3 to the measured interface and avoid 5 V TX into a 3.3 V input.

An externally driven 5 V RX has a path through R114 and R113 to the disabled 5V_SW rail. With only R108 (2.2 kΩ) discharging it, the divider predicts 0.83 V. Other loads can reduce this. TI specifies isolation with a supply at ground. Check actual VIO and RADIO_RX with the remote active and PANEL_EN off. Keep the interface parked.

## Keys, encoders and front mic · previous review delta

### KeyL E and KeyR D

**High confidence, design files.** All 21 keys have a consistent path from a panel column through the switch and diode to a panel row. D1–D9 on KeyL and D1–D12 on KeyR have cathode pad 1 on the row. KeyL uses rows 2–5 of the first column and rows 1–5 of the second. The empty first position is intentional. KeyR uses a full 4 × 3 matrix. KeyR J2 pin 6 goes through R4 (1 kΩ) to column 3. KeyL J1 pin 6 carries 3.3 V. The two 10-way ribbons are not interchangeable.

The panel's named columns have 10 kΩ pull-ups and must be sensed while its named rows are driven low. The [TCA8418 keypad scanner](https://www.ti.com/lit/ds/symlink/tca8418.pdf#page=37) calls the sensed pins ROW and the driven pins COL. The naming reversal matters when making a harness. No fresh trace through the excluded main board was performed. Exercise every key individually, two held together, then three corners of a rectangle. A diode installed backwards can pass board DRC and leave a dead key.

The [previous keys review](../../rev4/review_2026-12-28/keys.md) raised an LED assembly restriction. The current KeyL factory list leaves D11 off and retains C1 and R4. The nine keys can be tested independently. Treat the optional LED’s 3.1 V behavior and timing as unqualified. Follow the [wire instructions](../../rev4/KeyL/MAIN_BOARD_WIRE.md) only for that option. Inspect the close D2-to-J1 area and check J1 pins 1 and 5 for a solder short. The 90° CPL offsets for all switch bodies need first-article orientation checks. Check the cap travel with the intended overlay and the notch direction on the rear headers.

### Encoder V37 A and V30 C

**High confidence in copper, medium in mechanical clearance.** The two V37 shaft centers inferred from the frame tabs are (111, 70) and (111, 107) mm. V30 uses (111, 63), (111, 93) and (111, 123) mm. I projected front signal tracks including half-width onto the four approximate clamp rectangles from the [earlier V30 review](../../rev4/review_2026-12-28/knobs.md), at absolute offsets 3.50–5.85 mm in X and 2.98–4.48 mm in Y. No front non-ground trace intersected those rectangles on either current design. The old crossing finding does not reproduce. This check excludes mechanical tolerances, pads and actual clamp deformation.

On both boards U1 serves ENC2 and U2 serves ENC1. J4 pins 1–5 are ENC1 A1, A2, B1, B2, push. Pins 6–10 reverse this sequence for ENC2. J4 has no ground. J5 pins 1 and 6 provide ground and 3.3 V. V37 J5 pins 2, 3 and 5 still go to R303, R301 and R302. They are pulled high, not isolated spare conductors. V30 uses those pins for its third encoder and J17 pins 4 and 5 for the second deck. Label both ends of these cables, keep returns close, and check all mounting tabs to ground.

The 2.2 kΩ pull-ups give about 1.5 mA per closed contact. With 1 kΩ in series, ngspice gives 13.9 µs falling and 44.4 µs rising on 10 nF rotation channels, and 65.2 / 208.5 µs on 47 nF push channels at 25% / 75% thresholds. These filters pass millisecond bounce. The [Alps part page](https://tech.alpsalpine.com/e/products/detail/EC11EBB24C03/) lists the switch’s minimum rating at 5 V. Check contact stability at the actual 3.3 V, both decks and direction by meter, and one logical action per push without losing fast quadrature steps. The old firmware observation has not been independently retested. Keep V30 as a reference, since it needs different mechanics and a third cable.

### Mic C

**High confidence, files.** J1 is on the front and J2 on the back. Signal pins 1–8 preserve order and 9/10 go to the shell. The two mic conductors use intentionally bridged FB1 and FB2 footprints. The DNP capacitors and ferrites do not belong on the standard bare-board order. Check continuity 3→3 and 4→4 before fitting a mic. If installing ferrites, cut each bypass first and meter the open bridge before soldering. Check shell isolation from pins 4 and 6 at the unplugged board, then verify the intended bonds through the harness.

The [prior mic review](../../rev4/review_2026-12-28/mic.md) raised obsolete draft marking and RF filtering. The current package contains the released revision naming. The optional capacitors are still 100 pF. At 14.2 MHz 100 pF is about 112 Ω, so the earlier claim that this can help only at VHF is too broad. Actual suppression depends on source and return impedance. Keep the default unloaded and compare RF pickup before changing the parts. Check latch travel, plug insertion, header height and cable bend on a physical print.

## B1 · ARCI-Breakout

**High confidence, release blocker.** [Schematic](../../ARCI/ARCI-Breakout.kicad_sch) and [layout](../../ARCI/ARCI-Breakout.kicad_pcb) describe different populations. KiCad reports 2 ERC errors, 13 ERC warnings, 26 board-rule errors, 49 board-rule warnings, 121 unconnected items and 50 parity warnings. The parity warnings comprise 29 extra footprints, 17 field mismatches and four missing pad mappings.

- U4 uses pin 29 for both GPIO41/SDA and GPIO39/no-connect. The PCB assigns 29 to SDA. Reconstruct the actual module header numbering from the intended module drawing before editing the symbol. Do not simply move the duplicate to the next number.
- IC1 and IC2 have no corresponding THERM pad. U1 has no pads for ground pins 2 and 3. The layout uses breakout modules where the schematic exposes IC pins. Model the module terminals and document any onboard address straps. Check the +3.3 V source at #PWR02 and the grounded TCA_A2 alias. No flag can repair missing physical pins.
- Fourteen 0.20 mm holes violate the 0.30 mm project minimum. Five 0.45 mm vias violate the 0.50 mm diameter rule. Six keepout conflicts involve P$1 pads on IC1, IC2 and U2. The 0.184 mm edge violation points to a dimension drawn on L1. Move that annotation off copper before checking the edge again.
- J4 combines both keypads into 16 positions. It cannot take the two Rev 4 ribbons directly. J6 provides encoder signals but no power pair. The schematic has no explicit local bypass capacitors or I²C pull-ups for the module channels. Establish what is already fitted on each actual module before adding parts.

The [repository overview](../../README.md) identifies this as abandoned. If revived, choose the actual module population, reconcile board-only parts and symbols on a copy, then route and repeat parity, DRC and module interface testing. No matching fabrication package was present.

## Large rear I/O · optional review completed

**Keep draft.** R1 and R2 apply here too. The display limiter has a lower minimum of 1.325 A. If this board is used with the same 1.6 A peak load it is short by about 275 mA at that corner. Its PC-side F1 is 2 A. A 2.21 A combined upper branch limit plus hub current can exceed that hold rating. This is a stress case, not an estimate of typical RRC duty.

- **Serial, high confidence in circuit.** H6 pin 2 drives U8 and the optional U10. JP1 selects only the received path. R29 and R34 are populated even in the base list. With COM1 installed, R29 still passes TX when COM0 RX is selected. Follow the [mode 7 exception](../../rev4/README.md) to avoid duplicate commands. U10 pin 10 is low so the second inverting driver asserts RTS via R34. Check actual handshake and DE-9 orientation before radio use. The [MAX3232](https://www.ti.com/lit/ds/symlink/max3232.pdf) option adds the four pump capacitors and bypass C25. The base list correctly omits these and U10.
- **Supply margin, medium confidence.** U8 runs on 5V_MAIN. The [SN74AHCT1G125](https://www.ti.com/lit/ds/symlink/sn74ahct1g125.pdf#page=4) requires 4.5–5.5 V for specified operation. Test at U8 pin 5 during fallback and suppress serial commands during brownout. U9 on 3V3_IO is a [Schmitt input buffer](https://www.ti.com/product/SN74LVC1G17). Check polarity and actual levels at TP4–TP7. COM0 is not an RS-232 input.
- **Audio, high confidence in nets.** H9 requires links 1–2 and 3–4. The normally closed J106 contacts pass speaker hot via ring and tip to H7. Insertion feeds the common headphone pair through R27. R28 is absent from both factory lists, preserving the floating speaker return. Check for unintended grounding by the case or an external lead. H8 has straight-through mic order. H10 pins 1 and 2 are mic contacts 5 and 6. Do not reuse the straight front-mic cable at H10.
- **Mechanical, medium confidence.** The old USB front shell slots measure 0.60 × 1.20 mm in the drill file versus 0.60 × 1.40 mm on the simple design. J106 has narrower signal slots than J107/J108. Inspect real leads and finished slot tolerances before copying the simple-board corrections. Check H9/H10’s 1.4 mm underside limit with actual solder. The PC D−/D+ copper sums are 10.662 / 9.119 mm. Downstream lengths match the simple board.

## Manufacturing evidence and analyzer verification

- **High confidence, native checks.** KiCad 10.0.6 schematic ERC and PCB DRC included all severities, all track errors, zone refill in memory and schematic parity. None of the nine Rev 4 boards had a reported violation, parity warning or unconnected item. Project-ignored checks remain ignored. The separate raw-board parser compared numbered pad nets with fresh KiCad XML netlists, including subsheets. All 1,657 named Rev 4 pin nets agreed. Board-only items and ambiguous duplicate pins on Breakout remain visible in the CSV.
- **High confidence, fabrication.** All nine Rev 4 archives had the expected copper layers, masks, outlines and drill sets with aligned extents. Compared with fresh exports using matching X2 and mask subtraction settings, 98 of 99 manufacturing files matched after timestamp and line-ending normalization. Job metadata was excluded. The one difference, interface F.Cu, consists of collinear vertices and nanometre-scale shifts in filled contours. No functional discrepancy was identified. Regenerate from a final saved refill if that project resumes. All ten files in the four quote sets were byte-identical to their respective fab copies.
- **High confidence, assembly data.** Eleven BOM/CPL pairs, 632 rows across variants. Reference sets, value comments and placement sides agree. All 590 populated schematic LCSC fields match assembly codes. The remaining 42 rows are keypad switches and diodes, for which the assembly list supplies codes. Only J101/J102 have nonzero position offsets. Library rotation changes include +90° on keypad switches, 180° on several SOT packages and 270° on some rear ICs. The assembler’s component origin and physical pin 1 still need preview checks. The mic board uses a hand-assembly list. No fabrication archive was inferred from the unrelated main-board files.
- **Screening.** Ran analyze_schematic.py, analyze_pcb.py with full, proximity and schematic input, cross_analysis.py, analyze_emc.py, analyze_thermal.py and lifecycle_audit.py on all ten. Ran analyze_gerbers.py on all nine available packages. Manual checks included source selection, pin maps, current limits, clamp geometry, cord faults, assembly options and previous review deltas. The deep-review evidence check accepted 12 calculation records with partial evidence and no quarantines. It checks design anchors, not the truth of an electrical model.
- **Simulation.** KiCad’s ngspice 46 shared library ran the illustrative deck in the archive at 27 °C. The log includes a missing startup configuration warning. The transient run completed. The included deck and results cover input charging, PTT and encoder filters only. Switched-converter stability, USB behavior, codec performance and actual contact bounce were not simulated.

### False positives and review limits

- Ground-gap flags on the rear USB pairs resolve to header antipads in the inspected ground fill. The encoder and mic boards carry low-speed or passive signals. Their plane flags merit harness checks, not an automatic reroute. The codec clock warnings have more significance. EMC checks are heuristic. No immunity, emissions, USB eye or impedance testing was performed.
- The jack bodies intentionally overhang. Automated edge distances often measure courtyards. Missing local fiducials may be handled on the assembler’s panel. Confirm the actual process. The schematic audit’s missing-part flags on the keys and OpenRRC designs overlook purchasing codes in the separate assembly files.
- Automated thermal analysis could quantify only U102 on the full interface. Its 132.6 °C estimate assigns assumed total conversion loss at 8.1 V to the IC using a generic package model. The default strap gives 8.85 V and some loss is external. Treat it as a prompt for thermal measurement. The remaining nine runs had no quantified heat sources. The manual estimates above are screening calculations.
- There was no local datasheet extraction cache. Important IC behavior was checked against the linked sources. Remaining pin, regulator and passive checks are file consistency only. In particular, exact SRV05-4 clamping performance, substitute components, jack drawings and every passive rating were not independently qualified. Lifecycle queries to LCSC cannot establish active or end-of-life status. The ten runs had 92 part checks including repeats, all unknown, with zero searchable lines on five projects.
- Prior reviews were available for the front boards and project notes for the rear and OpenRRC designs. No earlier machine-readable review baseline was available for a run-to-run comparison. No physical prints, enclosure fit, factory preview, loaded supply measurements, radio, microphone, connected firmware or excluded board designs were tested. The large rear board’s own audio sheet was included as part of that project. The standalone audio PCB was excluded.

## First prototype test order

1. **Unpowered.** Check connector numbering, variant links, polarity, exposed pad process and plug clearance. Meter every harness end to end. Confirm no unintended rail-to-ground shorts, no crossed 5 V sources and no closed PTT with the contacts released.
2. **Power only.** Start with protected 5 V sources and dummy loads. Capture J101, J102, TP1, H1, H3 and H5 voltages and currents. Repeat with each source alone, both attachment orders, charger removal, weak input and hot enclosure. Reject repeated restarts, backfeed or current above the available source rating.
3. **Logic and controls.** Test USB enumeration, all individual keys, multi-key combinations, rapid rotation and push bounce. Log false inputs across resets and both cable orientations where reversible.
4. **Audio and TX inhibit.** With transmit disabled, check core analog and digital rails, codec addresses, boost startup, noise and all contact fault cases. Verify release-to-arm and timeout on a dummy endpoint before connecting to a station. Keep the standalone panel disconnected until I1 and I2 are resolved.

