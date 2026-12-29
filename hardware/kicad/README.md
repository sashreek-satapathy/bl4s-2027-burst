# BURST readout hardware: connection details (Option C)

Both boards are designed: the schematics are drawn, the PCBs are placed and routed, and the files to order them are in each project's `fab/` folder. This page is the wiring reference behind them. Every pin of every part is listed in the CSV files next to it.

## Design status (28 Dec 2026)

| Board | Size | Layers | DRC | Order files |
|---|---|---|---|---|
| Memory board | 100 × 80 mm, 4 × M3 holes | 2 | 0 errors, 0 unconnected | `burst_memory_board/fab/` |
| Interface board (Nucleo-144 shield) | 71.5 × 120.6 mm, follows the morpho headers and stops short of the Nucleo's RJ45 jack | 2 | 0 errors, 0 unconnected (1 expected warning, below) | `burst_interface_board/fab/` |

- Both schematics were checked pin by pin: the netlist KiCad exports from each matches the connections CSV exactly.
- Each `fab/` folder holds the Gerber + drill zip for the board maker, a PDF of the schematic, and a pick-and-place file for assembly.
- Rules: 0.2 mm signal tracks, 0.3 mm supply tracks, 0.18 mm clearance, 0.6/0.3 mm vias, GND poured on both layers. Any standard 2-layer service can make that.
- The tracks are autorouted (Freerouting). They are electrically complete and pass DRC, but give the layout a look in KiCad before ordering.
- The interface board's one DRC warning, "footprint does not match library", is on the Nucleo connector footprint (A1). Its courtyard and silkscreen outline were cut down to the two header strips, so that parts can sit on the shield above the Nucleo. Don't "update footprint from library" on A1, or that outline comes back.
- **The Nucleo-144 comes without morpho headers.** CN11 and CN12 are empty footprints on the NUCLEO-F429ZI (UM1974), so the shield needs 2 × 2×35 male headers (2.54 mm) soldered into the Nucleo and 2 × 2×35 female headers soldered into the shield. Both are through-hole and easy to solder by hand.
- Every chip pinout was checked against its datasheet: IS61WV204816BLL (ISSI), SN74LV4040A, SN74LV165A, SN74LV595A, TPS2553 and INA226 (TI), and all 24 Nucleo pins against the UM1974 morpho tables. The AP2112K and DS18B20 use KiCad's stock symbols and footprints, which were not checked against a datasheet.
- **Ordering with assembly at JLCPCB:** upload `fab/<board>_gerbers.zip`, switch on PCB Assembly (top side), then upload `fab/<board>_jlc_bom.csv` and `fab/<board>_jlc_cpl.csv`. These cover only the surface-mount parts. The through-hole parts are left out for hand soldering: J1 (both boards), J2 and U9 (DS18B20), and the Nucleo headers. R12 and R13 (232 kΩ 1 %, 0603) have no LCSC number yet, so pick one in JLCPCB's BOM step. Check the rotation preview before you pay: SOT-23-5/6 and TSSOP parts sometimes need a 90° or 180° correction there.
- The files were saved with KiCad 7. KiCad 8 and 9 open them and upgrade them when you save.

It follows the Option C decision in [`../OPTION_B.md`](../OPTION_B.md): the Nucleo sits in a shielded box 2–3 m from the memory boards, and the memory board keeps the simple counter-and-shift-register design. The RS-422 transceivers of the Option B pin map are gone; everything else in [`../pin_map.csv`](../pin_map.csv) (Nucleo pins, chip roles, shift order) is unchanged.

## Files

| File | What it is |
|---|---|
| `burst_memory_board/` | KiCad project for the board in the beam (build at least 3): schematic, routed PCB, `fab/` order files. |
| `burst_interface_board/` | KiCad project for the Nucleo-F429ZI shield in the shielded box: schematic, routed PCB, `fab/` order files. |
| `lib/burst.kicad_sym` | The two symbols KiCad does not ship: the ISSI SRAM and the TPS2553. Both projects already load it as library `burst`. All other parts use KiCad's stock libraries. |
| `memory_board_connections.csv`, `interface_board_connections.csv` | Every pin of every part and the net it goes to. |
| `memory_board_bom.csv`, `interface_board_bom.csv` | Parts list with the KiCad symbol and footprint for each reference. |


## Block diagram

```
 MEMORY BOARD (in the beam, disposable)                     2-3 m, 40-way          INTERFACE BOARD + NUCLEO-F429ZI
                                                            ribbon (J1 <-> J1)      (shielded box)
 U1,U2 SN74LV4040A  address counter -> A0-A20   <-- ACLK, ARST --------------------  R1-R11 33R series  <- GPIO / SPI3
 U7 SRAM0, U8 SRAM1  shared A/DQ bus            <-- CE0#, CE1#, OE#, WE# ----------
 U3,U4 SN74LV165A   DQ -> serial  --R1 33R--> SDO -------------------------------->  SPI3 MISO (PC11)
 U5,U6 SN74LV595A   serial -> DQ (tri-state)   <-- SCLK, SDI, PL, RCLK, DOE ------
 U9 DS18B20                                    <-> 1WIRE ---------------------------  4k7 pull-up, PG9
 VLOGIC (all logic), VSRAM0 (U7 only),         <== VLOGIC, VSRAM0, VSRAM1, GND ====  U1 AP2112K-3.3 (from Nucleo 5V)
 VSRAM1 (U8 only)                                                                    U2,U3 TPS2553 load switches
                                                                                     U4,U5 INA226 + 0.5R shunts (I2C1)
```

## Cable: 40-way IDC, same pinout on both boards

Odd pins 1–29 are ground, so on a flat ribbon every signal wire sits between two ground wires. Use 1.27 mm flat cable with IDC sockets; keep it as short as the setup allows.

| Pin | Net | Pin | Net |
|---|---|---|---|
| 1 | GND | 2 | ACLK |
| 3 | GND | 4 | ARST |
| 5 | GND | 6 | SCLK |
| 7 | GND | 8 | SDO |
| 9 | GND | 10 | PL |
| 11 | GND | 12 | SDI |
| 13 | GND | 14 | RCLK |
| 15 | GND | 16 | DOE |
| 17 | GND | 18 | CE0# |
| 19 | GND | 20 | CE1# |
| 21 | GND | 22 | OE# |
| 23 | GND | 24 | WE# |
| 25 | GND | 26 | 1WIRE |
| 27 | GND | 28 | SPARE1 |
| 29 | GND | 30 | SPARE2 |
| 31 | VLOGIC | 32 | VLOGIC |
| 33 | GND | 34 | VSRAM0 |
| 35 | VSRAM0 | 36 | GND |
| 37 | VSRAM1 | 38 | VSRAM1 |
| 39 | GND | 40 | GND |

Direction: SDO goes from the memory board to the Nucleo, 1WIRE is bidirectional, everything else goes to the memory board. VLOGIC is called VMEM on the interface board (same wire). SPARE1 is reserved for the optional second read line (SDO2); SPARE2 is free.

## Memory board (in the beam)

| Ref | Part | Footprint | Connections (pin → net) |
|---|---|---|---|
| U1 | SN74LV4040A | `TSSOP-16_4.4x5mm_P0.65mm` | 1→A11, 2→A5, 3→A4, 4→A6, 5→A3, 6→A2, 7→A1, 8→GND, 9→A0, 10→ACLK, 11→ARST, 12→A8, 13→A7, 14→A9, 15→A10, 16→VLOGIC. *address bits A0-A11; Q11 (A11) also clocks U2* |
| U2 | SN74LV4040A | `TSSOP-16_4.4x5mm_P0.65mm` | 2→A17, 3→A16, 4→A18, 5→A15, 6→A14, 7→A13, 8→GND, 9→A12, 10→A11, 11→ARST, 12→A20, 13→A19, 16→VLOGIC. *address bits A12-A20; Q9-Q11 unused* |
| U3 | SN74LV165A | `TSSOP-16_4.4x5mm_P0.65mm` | 1→PL, 2→SCLK, 3→DQ12, 4→DQ13, 5→DQ14, 6→DQ15, 8→GND, 9→SDO_RAW, 10→SER_U4_U3, 11→DQ8, 12→DQ9, 13→DQ10, 14→DQ11, 15→GND, 16→VLOGIC. *read shift register, high byte DQ8-DQ15; QH drives SDO (DQ15 first)* |
| U4 | SN74LV165A | `TSSOP-16_4.4x5mm_P0.65mm` | 1→PL, 2→SCLK, 3→DQ4, 4→DQ5, 5→DQ6, 6→DQ7, 8→GND, 9→SER_U4_U3, 10→GND, 11→DQ0, 12→DQ1, 13→DQ2, 14→DQ3, 15→GND, 16→VLOGIC. *read shift register, low byte DQ0-DQ7; QH feeds U3 SER; its SER tied low* |
| U5 | SN74LV595A | `TSSOP-16_4.4x5mm_P0.65mm` | 1→DQ1, 2→DQ2, 3→DQ3, 4→DQ4, 5→DQ5, 6→DQ6, 7→DQ7, 8→GND, 9→SER_U5_U6, 10→VLOGIC, 11→SCLK, 12→RCLK, 13→DOE, 14→SDI, 15→DQ0, 16→VLOGIC. *write shift register, low byte DQ0-DQ7; QH' feeds U6 SER* |
| U6 | SN74LV595A | `TSSOP-16_4.4x5mm_P0.65mm` | 1→DQ9, 2→DQ10, 3→DQ11, 4→DQ12, 5→DQ13, 6→DQ14, 7→DQ15, 8→GND, 10→VLOGIC, 11→SCLK, 12→RCLK, 13→DOE, 14→SER_U5_U6, 15→DQ8, 16→VLOGIC. *write shift register, high byte DQ8-DQ15; QH' unused* |
| U7 | IS61WV204816BLL-10TLI | `TSOP-I-48_18.4x12mm_P0.5mm` | 1→A4, 2→A3, 3→A2, 4→A1, 5→A0, 7→CE0#, 8→DQ0, 9→DQ1, 10→DQ2, 11→DQ3, 12→VSRAM0, 13→GND, 14→DQ4, 15→DQ5, 16→DQ6, 17→DQ7, 18→WE#, 20→A19, 21→A18, 22→A17, 23→A16, 24→A15, 25→A14, 26→A13, 27→A12, 28→A11, 29→A10, 30→A9, 31→A20, 32→DQ8, 33→DQ9, 34→DQ10, 35→DQ11, 36→VSRAM0, 37→GND, 38→DQ12, 39→DQ13, 40→DQ14, 41→DQ15, 42→GND, 43→GND, 44→OE#, 45→A8, 46→A7, 47→A6, 48→A5. *SRAM0; powered only from VSRAM0; UB#/LB# tied low* |
| U8 | IS61WV204816BLL-10TLI | `TSOP-I-48_18.4x12mm_P0.5mm` | 1→A4, 2→A3, 3→A2, 4→A1, 5→A0, 7→CE1#, 8→DQ0, 9→DQ1, 10→DQ2, 11→DQ3, 12→VSRAM1, 13→GND, 14→DQ4, 15→DQ5, 16→DQ6, 17→DQ7, 18→WE#, 20→A19, 21→A18, 22→A17, 23→A16, 24→A15, 25→A14, 26→A13, 27→A12, 28→A11, 29→A10, 30→A9, 31→A20, 32→DQ8, 33→DQ9, 34→DQ10, 35→DQ11, 36→VSRAM1, 37→GND, 38→DQ12, 39→DQ13, 40→DQ14, 41→DQ15, 42→GND, 43→GND, 44→OE#, 45→A8, 46→A7, 47→A6, 48→A5. *SRAM1; powered only from VSRAM1; UB#/LB# tied low* |
| U9 | DS18B20 | `TO-92_Inline` | 1→GND, 2→1WIRE, 3→VLOGIC. *board temperature; pull-up is on the interface board* |
| R1 | 33R | `R_0603_1608Metric` | SDO_RAW — SDO. *series termination at the SDO driver (U3 QH)* |
| R2 | 10k | `R_0603_1608Metric` | ARST — VLOGIC. *failsafe: address counter held at 0 when the line is undriven* |
| R3 | 10k | `R_0603_1608Metric` | DOE — VLOGIC. *failsafe: '595 outputs off the data bus* |
| R4 | 10k | `R_0603_1608Metric` | OE# — VLOGIC. *failsafe: SRAM outputs off* |
| R5 | 10k | `R_0603_1608Metric` | WE# — VLOGIC. *failsafe: no write* |
| R6 | 10k | `R_0603_1608Metric` | CE0# — VSRAM0. *failsafe: SRAM0 deselected; pulled to its own rail so it is not back-powered* |
| R7 | 10k | `R_0603_1608Metric` | CE1# — VSRAM1. *failsafe: SRAM1 deselected; pulled to its own rail* |
| C1 | 100n | `C_0603_1608Metric` | VLOGIC — GND. *decoupling at U1 pin 16* |
| C2 | 100n | `C_0603_1608Metric` | VLOGIC — GND. *decoupling at U2 pin 16* |
| C3 | 100n | `C_0603_1608Metric` | VLOGIC — GND. *decoupling at U3 pin 16* |
| C4 | 100n | `C_0603_1608Metric` | VLOGIC — GND. *decoupling at U4 pin 16* |
| C5 | 100n | `C_0603_1608Metric` | VLOGIC — GND. *decoupling at U5 pin 16* |
| C6 | 100n | `C_0603_1608Metric` | VLOGIC — GND. *decoupling at U6 pin 16* |
| C7 | 100n | `C_0603_1608Metric` | VSRAM0 — GND. *U7 pin 12* |
| C8 | 100n | `C_0603_1608Metric` | VSRAM0 — GND. *U7 pin 36* |
| C9 | 100n | `C_0603_1608Metric` | VSRAM1 — GND. *U8 pin 12* |
| C10 | 100n | `C_0603_1608Metric` | VSRAM1 — GND. *U8 pin 36* |
| C11 | 10u | `C_0805_2012Metric` | VLOGIC — GND. *bulk at J1* |
| C12 | 10u | `C_0805_2012Metric` | VSRAM0 — GND. *bulk at J1* |
| C13 | 10u | `C_0805_2012Metric` | VSRAM1 — GND. *bulk at J1* |
| C14 | 100n | `C_0603_1608Metric` | VLOGIC — GND. *U9 (DS18B20)* |

Pins not listed are left unconnected: U1–U4 inverted outputs / unused counter stages (U2 Q9–Q11 = pins 14, 15, 1), U3/U4 pin 7 (QH#), U6 pin 9 (QH'), and SRAM pins 6 and 19 (NC).

Shift order (unchanged from Option B): reading, U3 QH puts DQ15 on SDO first and DQ0 last. Writing, the first bit clocked into SDI ends at U6 QH = DQ15. So both directions are MSB first.

## Interface board (Nucleo shield, in the shielded box)

| Ref | Part | Footprint | Connections (pin → net) |
|---|---|---|---|
| J2 | TRIG | `PinHeader_1x02_P2.54mm_Vertical` | 1→TRIG_EXT, 2→GND. *optional CERN trigger; signal form unknown, level conversion still to add* |
| R1 | 33R | `R_0603_1608Metric` | ACLK_MCU — ACLK. *series termination at the driver* |
| R2 | 33R | `R_0603_1608Metric` | ARST_MCU — ARST. *series termination at the driver* |
| R3 | 33R | `R_0603_1608Metric` | SCLK_MCU — SCLK. *series termination at the driver* |
| R4 | 33R | `R_0603_1608Metric` | PL_MCU — PL. *series termination at the driver* |
| R5 | 33R | `R_0603_1608Metric` | SDI_MCU — SDI. *series termination at the driver* |
| R6 | 33R | `R_0603_1608Metric` | RCLK_MCU — RCLK. *series termination at the driver* |
| R7 | 33R | `R_0603_1608Metric` | DOE_MCU — DOE. *series termination at the driver* |
| R8 | 33R | `R_0603_1608Metric` | CE0#_MCU — CE0#. *series termination at the driver* |
| R9 | 33R | `R_0603_1608Metric` | CE1#_MCU — CE1#. *series termination at the driver* |
| R10 | 33R | `R_0603_1608Metric` | OE#_MCU — OE#. *series termination at the driver* |
| R11 | 33R | `R_0603_1608Metric` | WE#_MCU — WE#. *series termination at the driver* |
| U1 | AP2112K-3.3 | `SOT-23-5` | 1→+5V, 2→GND, 3→+5V, 5→VMEM. *3.3 V rail for the memory board only, so a latch-up cannot brown out the Nucleo* |
| C1 | 1u | `C_0603_1608Metric` | +5V — GND. *U1 input* |
| C2 | 10u | `C_0805_2012Metric` | VMEM — GND. *U1 output* |
| U2 | TPS2553DBV | `SOT-23-6` | 1→VMEM, 2→GND, 3→SRAM0_EN, 4→SRAM0_FAULT#, 5→ILIM0, 6→SW0. *SRAM0 load switch, about 100-130 mA limit* |
| R12 | 232k 1% | `R_0603_1608Metric` | ILIM0 — GND. *sets the TPS2553 limit to about 117 mA nominal (datasheet: 15k-232k allowed)* |
| R14 | 0R5 1% | `R_0603_1608Metric` | SW0 — VSRAM0. *current shunt for SRAM0: 0.5 ohm gives 59 mV at 117 mA (INA226 full scale 81.9 mV)* |
| U4 | INA226 | `VSSOP-10_3x3mm_P0.5mm` | 1→GND, 2→GND, 3→INA0_ALERT#, 4→I2C_SDA, 5→I2C_SCL, 6→+3V3, 7→GND, 8→VSRAM0, 9→VSRAM0, 10→SW0. *SRAM0 current monitor, I2C address 0x40* |
| R16 | 100k | `R_0603_1608Metric` | SRAM0_EN — +3V3. *EN pulled high: SRAM stays powered (and keeps its pattern) through a Nucleo reset* |
| R18 | 10k | `R_0603_1608Metric` | SRAM0_FAULT# — +3V3. *open-drain pull-up* |
| R20 | 10k | `R_0603_1608Metric` | INA0_ALERT# — +3V3. *open-drain pull-up* |
| C3 | 100n | `C_0603_1608Metric` | VMEM — GND. *U2 input* |
| C5 | 1u | `C_0603_1608Metric` | SW0 — GND. *U2 output* |
| C7 | 100n | `C_0603_1608Metric` | +3V3 — GND. *U4 VS* |
| U3 | TPS2553DBV | `SOT-23-6` | 1→VMEM, 2→GND, 3→SRAM1_EN, 4→SRAM1_FAULT#, 5→ILIM1, 6→SW1. *SRAM1 load switch, about 100-130 mA limit* |
| R13 | 232k 1% | `R_0603_1608Metric` | ILIM1 — GND. *sets the TPS2553 limit to about 117 mA nominal (datasheet: 15k-232k allowed)* |
| R15 | 0R5 1% | `R_0603_1608Metric` | SW1 — VSRAM1. *current shunt for SRAM1: 0.5 ohm gives 59 mV at 117 mA (INA226 full scale 81.9 mV)* |
| U5 | INA226 | `VSSOP-10_3x3mm_P0.5mm` | 1→GND, 2→+3V3, 3→INA1_ALERT#, 4→I2C_SDA, 5→I2C_SCL, 6→+3V3, 7→GND, 8→VSRAM1, 9→VSRAM1, 10→SW1. *SRAM1 current monitor, I2C address 0x41* |
| R17 | 100k | `R_0603_1608Metric` | SRAM1_EN — +3V3. *EN pulled high: SRAM stays powered (and keeps its pattern) through a Nucleo reset* |
| R19 | 10k | `R_0603_1608Metric` | SRAM1_FAULT# — +3V3. *open-drain pull-up* |
| R21 | 10k | `R_0603_1608Metric` | INA1_ALERT# — +3V3. *open-drain pull-up* |
| C4 | 100n | `C_0603_1608Metric` | VMEM — GND. *U3 input* |
| C6 | 1u | `C_0603_1608Metric` | SW1 — GND. *U3 output* |
| C8 | 100n | `C_0603_1608Metric` | +3V3 — GND. *U5 VS* |
| R22 | 4k7 | `R_0603_1608Metric` | I2C_SCL — +3V3. *I2C pull-up* |
| R23 | 4k7 | `R_0603_1608Metric` | I2C_SDA — +3V3. *I2C pull-up* |
| R24 | 4k7 | `R_0603_1608Metric` | 1WIRE — +3V3. *1-Wire pull-up for the DS18B20 on the memory board* |
| R25 | 1k | `R_0603_1608Metric` | TRIG_EXT — TRIG_IN. *series protection on the trigger input (PA0)* |

### Nucleo-F429ZI pins used (A1)

The stock KiCad symbol `MCU_Module:NUCLEO144-F429ZI` with footprint `Module:ST_Morpho_Connector_144_STLink` places both morpho headers for you. Its pin numbers 1–72 are CN11 pins 1–72, and 73–144 are CN12 pins 1–72.

| STM32 pin | Symbol pin | Morpho | Net | Function |
|---|---|---|---|---|
| 3V3 | 16 | CN11-16 | +3V3 | pull-ups, INA226 supply |
| 5V | 18 | CN11-18 | +5V | power in to U1 |
| PA0 | 28 | CN11-28 | TRIG_IN | TIM2_ETR (AF1) |
| PB8 | 75 | CN12-3 | I2C_SCL | I2C1_SCL (AF4) |
| PB9 | 77 | CN12-5 | I2C_SDA | I2C1_SDA (AF4) |
| PC10 | 1 | CN11-1 | SCLK_MCU | SPI3_SCK (AF6) |
| PC11 | 2 | CN11-2 | SDO | SPI3_MISO (AF6) |
| PC12 | 3 | CN11-3 | SDI_MCU | SPI3_MOSI (AF6) |
| PE2 | 46 | CN11-46 | ACLK_MCU | GPIO out |
| PE3 | 47 | CN11-47 | ARST_MCU | GPIO out |
| PE4 | 48 | CN11-48 | CE0#_MCU | GPIO out |
| PE5 | 50 | CN11-50 | CE1#_MCU | GPIO out |
| PE6 | 62 | CN11-62 | OE#_MCU | GPIO out |
| PE8 | 112 | CN12-40 | PL_MCU | GPIO out |
| PE7 | 116 | CN12-44 | WE#_MCU | GPIO out |
| PE10 | 119 | CN12-47 | DOE_MCU | GPIO out |
| PE9 | 124 | CN12-52 | RCLK_MCU | GPIO out |
| PF14 | 122 | CN12-50 | SRAM0_FAULT# | GPIO in, EXTI |
| PF13 | 129 | CN12-57 | SRAM1_EN | GPIO out |
| PF12 | 131 | CN12-59 | SRAM0_EN | GPIO out |
| PF15 | 132 | CN12-60 | SRAM1_FAULT# | GPIO in, EXTI |
| PG2 | 42 | CN11-42 | INA0_ALERT# | GPIO in, EXTI |
| PG3 | 44 | CN11-44 | INA1_ALERT# | GPIO in, EXTI |
| PG9 | 63 | CN11-63 | 1WIRE | GPIO open-drain |

All Nucleo GND pins go to GND. Everything else on the morpho headers stays unconnected.

## Design notes that affect the drawing

1. **SRAM pinout checked.** All 48 pins of the TSOP-I symbol in `lib/burst.kicad_sym` match the "48-Pin TSOP, Type I (12 mm x 20 mm)" figure on page 2 of the ISSI datasheet (Rev. A3, 02/21/2023). The ordering table there lists the `-10TLI` part as TSOP (Type I), lead-free, so the footprint is `TSOP-I-48_18.4x12mm_P0.5mm`.
2. **Separate SRAM supplies.** Each SRAM gets only its own rail (VSRAM0 or VSRAM1) on both VDD pins, so its INA226 sees that chip alone. All logic chips and the DS18B20 run on VLOGIC. Do not join the rails anywhere on the memory board.
3. **Failsafe pull-ups (R2–R7).** The Nucleo's pins float during a reset, and the controller now sits close enough to the beam to be reset. The pull-ups hold the board safe: counter at 0, no write, outputs off, chips deselected. CE0# and CE1# are pulled to their own SRAM rail so a powered-down chip is not fed through its chip-enable.
4. **Power-cycling one SRAM (firmware rule).** A powered-down SRAM still sits on the live shared bus. Before clearing SRAMx_EN, drive ARST high (address lines low), DOE high and CEx#, OE#, WE# low; restore them after power is back. This keeps the bus from feeding the chip that is off.
5. **EN defaults on (R16, R17).** The load switches stay on through a Nucleo reset, so a controller upset does not erase the pattern. The TPS2553 current limit (about 117 mA) still protects the chip in a latch-up until the firmware turns it off.
6. **Series termination.** The 33 Ω resistors sit right at each driver: R1–R11 next to the Nucleo header on the interface board, R1 next to U3 pin 9 on the memory board. ACLK clocks a ripple counter, so a reflection on it would step the address twice.
7. **Decoupling.** One 100 nF per logic chip next to its pin 16, one per SRAM VDD pin, and the 10 µF bulk capacitors near J1.
8. **RS-422 fallback.** `../OPTION_B.md` asks to keep room for line drivers in case CERN moves the controller to 20 m. The simplest way is to leave free board area next to J1 on the memory board; the drivers can also go on a small adapter between the cable and J1.
9. **Trigger input (J2).** The form of CERN's trigger is still unknown, so J2 only has a 1 kΩ series resistor to PA0. Add level conversion once the signal is known.
