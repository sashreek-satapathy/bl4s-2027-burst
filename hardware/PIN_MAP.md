# Pin map and Nucleo conflict check

The full map is in [pin_map.csv](pin_map.csv), which opens as a spreadsheet. Each row traces one signal from the SRAM pin through the board chip, the cable pair and the transceiver to the Nucleo pin. It follows the Option B design (`OPTION_B.md` on branch `option-b-parts`).

## Summary

- **Cables:** four Cat6 cables (C1–C4), T568B pairs P1–P4.
  - C1 carries SCLK, SDO, SDI and RCLK. SCLK and SDO share a cable so the out-and-back delay is the same for every bit.
  - C2 carries ACLK, PL, ARST and DOE.
  - C3 carries CE0, CE1, OE and WE.
  - C4 carries the 1-Wire pair, the optional SDO2 and two spare pairs.
- **SPI3** (PC10 SCK, PC11 MISO, PC12 MOSI) sits on APB1 at 45 MHz, as the Option B timing assumes. It runs in mode 0.
- **All nine control outputs are on port E** (PE2–PE10). One write to `GPIOE->BSRR` can then change several lines at once, for example raising ACLK and dropping PL without software skew.
- **Power and current monitoring:**
  - TPS2553 enables on PF12–PF13, fault lines on PF14–PF15.
  - The INA226s on I2C1 (PB8/PB9, addresses 0x40 and 0x41), alerts on PG2–PG3.
- **Temperature and trigger:**
  - DS18B20 on PG9.
  - Optional CERN trigger on PA0. TIM2 counts the pulses in hardware.

## Checks

| Check | Result |
|---|---|
| Every SRAM signal (A0–A20, DQ0–DQ15, CE#, OE#, WE#, UB#, LB#) appears | ✓ (script check) |
| No Nucleo pin used twice | ✓ 22 pins, no repeats (script check) |
| ST-LINK serial PD8/PD9 | ✓ not used; keep them for the USB serial log |
| Ethernet RMII PA1, PA2, PA7, PB13, PC1, PC4, PC5, PG11, PG13 | ✓ not used, so Ethernet stays available for later |
| LEDs PB0, PB7, PB14 and user button PC13 | ✓ not used. SDO2 was moved off PB14; use PC2 (SPI2 MISO) if it is ever needed. |
| USB OTG PA8–PA12, PG6, PG7; SWD PA13, PA14, PB3; clocks PH0, PH1, PC14, PC15 | ✓ not used |
| No cable pair used twice | ✓ 16 pairs; 13 used, 3 spare |
| No solder bridges need changing | ✓ none for this map |

## Still to check

- **SRAM package pin numbers.** The map uses signal names (A0, DQ3, …). The package pin numbers need the ISSI datasheet, which has to be downloaded by hand. Also check whether the package has a second chip enable (CE2). If it does, tie it high.
- **Where each Nucleo pin is on the headers.** Look each pin up in the UM1974 pin tables. All of them are on the ST morpho headers.
- **PE2–PE6 are also the trace port** (TRACECLK, TRACED0–3). That only matters if trace debugging is switched on, which it is not by default.
- **PG9** is Arduino D0 (USART6 RX). It is free as long as USART6 isn't used.
