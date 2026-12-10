# Beam-day log format

What the readout microcontroller writes, and what `analyze_beam.py` reads. One folder per run.

## `run.json`, filled in by hand before the run

| Key | Example | Meaning |
|---|---|---|
| `run` | `"pb10_30cm_r1"` | Run name |
| `configuration` | `"W 2 cm + 10 cm lead, 90 deg, 30 cm"` | Setup, free text |
| `chips` | `2` | Number of memory chips read |
| `addr_bits` | `21` | Word address bits (21 = 2M words) |
| `word_bits` | `16` | Bits per word |
| `fluence_per_nC` | `24400` | Particles per cm² at the chip per nC of beam (from simulation or a dosimeter) |
| `pattern` | `"checkerboard"` | Pattern written: `checkerboard`, `zeros`, `ones` |
| `beam` | `true` | `false` for a beam-off control run |

## `readouts.csv`, one row per chip per readout

```
readout,chip,first_pulse,last_pulse,charge_nC,t_start,t_end,words_read,status
0,0,0,9,301.2,1795000000.10,1795000000.95,2097152,ok
```

- `readout`: counts up from 0; the same number for every chip read in that cycle.
- `first_pulse`, `last_pulse`: beam pulses that hit since the previous rewrite of this chip.
- `charge_nC`: summed beam charge over those pulses, from the CLEAR charge monitor.
- `words_read`: should equal 2^addr_bits; anything less means an incomplete read.
- `status`: `ok`, or `timeout`, `reset`, `power_glitch` (the microcontroller's own judgement).

Every readout appears here **even if it found no flips**. Zero-flip readouts are data.

## `flips.csv`, one row per word that read back wrong

```
readout,chip,addr,expected,read
0,1,1234567,5555,5575
```

- `addr`: logical word address, decimal.
- `expected`, `read`: the word written and the word read back, hexadecimal.

A word with several wrong bits is one row; the analysis splits it into bits. After logging, the microcontroller rewrites the word (the rewrite is the scrub).

## The serial stream from the Nucleo

These are the lines the Nucleo sends to the laptop over USB serial (Ethernet later). The logging script turns them into the files above.

- Each line is plain ASCII, comma-separated, ending in `\n`.
- The first field is a one-letter line type.
- Numbers are decimal unless marked hex.
- Times are the Nucleo's milliseconds since boot (`t_ms`). The laptop adds Unix time when each line arrives, so the Nucleo needs no clock.

| Type | When | Fields |
|---|---|---|
| `H` | once after every boot and at run start | `H,fw_version,chips,addr_bits,word_bits,pattern,spi_khz` |
| `F` | a word is wrong **and still wrong on re-read** (a flip) | `F,readout,chip,addr,expected_hex,read_hex` |
| `T` | a word was wrong on the first read but **right on re-read** (transfer error) | `T,readout,chip,addr,expected_hex,first_read_hex` |
| `R` | once per chip per sweep, **including sweeps with no errors** | `R,readout,chip,first_pulse,last_pulse,t_start_ms,t_end_ms,words_read,n_flip_words,n_transfer,i_sram_mA,temp_C,status` |
| `S` | a status event, as it happens | `S,t_ms,chip,code,detail` (`chip` = `-1` if it applies to the whole board) |

Example:

```
H,0.1,2,21,16,addr_xor_5555,1406
F,0,1,1234567,5A2F,5A0F
T,0,1,1300000,7D20,7D21
R,0,0,0,9,1000,15210,2097152,0,0,18.4,24.5,ok
R,0,1,0,9,15210,29430,2097152,1,1,18.9,24.5,ok
S,31002,1,power_glitch,I=142mA
```

**`status` values in `R`:**
- `ok`
- `timeout`: the sweep stopped early, so `words_read` < 2^addr_bits
- `reset`: the first sweep after a reboot
- `power_glitch`: the chip was power-cycled during this readout and the pattern rewritten

**`code` values in `S`:**

| Code | Meaning |
|---|---|
| `reset` | boot; `detail` = reset cause (power-on, watchdog, pin) |
| `watchdog` | the watchdog fired before the reboot |
| `latchup_candidate` | INA226 alert; `detail` = current in mA |
| `power_glitch` | SRAM supply switched off and on; `detail` = current that tripped it |
| `pattern` | pattern changed from the laptop; `detail` = new pattern |
| `inject` | test mode planted errors; `detail` = what was planted (bench tests only) |

**Rules:**
- `F` and `T` lines for a readout come **before** its `R` line. The laptop only writes a readout to disk once its `R` line arrives.
- One `F` line per wrong word, even if several bits are wrong. The analysis splits it into bits.
- After the sweep the Nucleo rewrites every word listed in an `F` line (the scrub).
- `T` lines are counted but not written to `flips.csv`. They are the upset rate of the shift registers and transceivers, which are in the beam too.

**How the laptop maps the stream to files:**

| Stream | File |
|---|---|
| `F` | `flips.csv` (`readout,chip,addr,expected,read`) |
| `R` | `readouts.csv`. `charge_nC` comes from the CLEAR charge log by pulse number; it is left empty if there is no log yet. `t_start`/`t_end` are Unix times from the laptop clock. The current, temperature and transfer counts are extra columns that the analysis ignores until it is updated. |
| `T`, `S` | `events.csv` (`t_unix,type,readout,chip,code,detail`) |
| `H` | fills `chips`, `addr_bits`, `word_bits` and `pattern` in `run.json`. The rest of `run.json` is typed in before the run. |
