# What CERN has told us

Every answer from CERN or the BL4S organisers goes here: date, question, answer, who answered. Update it after each reply.

## 1. Answers on our ticket

| Date | Question | Answer | Who |
|---|---|---|---|
| 2026-11-20 | May we bring our own equipment? | Yes | BL4S support (M. Joos) with CLEAR experts, ticket RQF4022168 |
| 2026-11-20 | Converter target | Tungsten converters are provided | same |
| 2026-11-20 | Shielding blocks | Possible, subject to Radiation Protection (RP) review | same |
| 2026-11-20 | Charge per pulse | Adjustable from about single electrons up to the maximum | same |
| 2026-11-20 | Where the readout electronics sit | About 20 m away, outside the radiation area | same |
| 2026-11-20 | Getting irradiated boards back | Boards are declared radioactive and may not come back; at minimum they need a cool-down | same |
| 2026-11-20 | Flux references | The CERN R2E team; author Lerner | same |

Still waiting on the follow-up questions in section 4.

## 2. From the 2027 Beams & Detectors document

Source: [Beams_Detectors__BL4S_2027.pdf](https://beamlineforschools.cern/wp-content/uploads/2026/10/Beams_Detectors__BL4S_2027.pdf), pages 14–17, read 2026-12-09. The file is 16.6 MB, so it is kept in a local `docs_local/` folder and not committed.

| Item | Value | Page |
|---|---|---|
| Particle | Electrons only; no positrons at CERN. The PS is off in 2027 and 2028, so there are no hadrons or muons anywhere. | intro, 14 |
| Beam momentum | 60–220 MeV/c | 14, 17 |
| Bunch structure | 1–150 bunches per pulse; bunch length 0.1–1.2 mm | 15 |
| Charge | Maximum 87 nC per pulse. The intensity monitors "work well" for 0.01–1.5 nC; lower charges cannot be measured. | 14–15 |
| Repetition rate | Up to 10 pulses per second | 15 |
| Spot size | Round; about 1.0 mm diameter when focused, near the exit window. The summary on p. 17 says 2 cm diameter at the focal point for CERN and DESY, which contradicts p. 16. | 16, 17 |
| Beam time per team | not stated | – |
| Experimental area | About **1 m × 1 m**; equipment placed as the experiment needs | 16 |
| Own equipment | "May be possible"; each request is reviewed individually against health and safety rules; no guarantee | 16 |
| Access | Supervised radiation area; access is safe but limited to a few times a day | 16 |
| Magnets | None possible at CLEAR (no space) | 17 |
| Detectors at CERN | Scintillators, TimePix3, radiochromic film, YAG screen with camera. No calorimeter or beam telescope. | 20 |
| Converters, shielding blocks | not stated (the ticket answer above covers them) | – |
| Trigger or timing signal for users | not stated | – |
| Cable distance to the control room | not stated (the ticket says about 20 m) | – |

## 3. Our assumptions compared with CERN's numbers

The assumptions are those in `burst_sim/rate_calc.py` and `flux_sim.py`.

| Assumption | Value we use | Status |
|---|---|---|
| Beam energy | 200 MeV | **Confirmed**: inside 60–220 MeV/c |
| Charge per pulse, converter arm | 30 nC | **Confirmed possible**: under the 87 nC maximum. That is about 20–50 bunches at 0.6–1.5 nC each. |
| Repetition rate | 10 Hz | **Confirmed**: the maximum |
| Charge per pulse, direct-beam arm | 0.01 nC | **At the edge**: equal to the lowest charge the monitors measure well, so the per-pulse charge log will be noisy. Ask CERN, or use 0.02–0.05 nC and fewer pulses. |
| Beam area, direct arm | 1 cm², uniform | **Open**: the focused spot is about 1 mm (a point on the chip, not uniform). Ask whether CLEAR can defocus to about 1 cm, or simulate the 1 mm spot. |
| Converter | 2 cm tungsten | **Partly confirmed**: tungsten is provided, thickness unknown |
| Shield | 10 cm lead or polyethylene | **Open**: blocks possible after RP review; materials and sizes unknown |
| Board 30–50 cm from the converter, at 90° | | **Fits**: the area is about 1 m × 1 m, so 50 cm to the side is near the edge. The converter, lead and boards must all fit inside it. |
| Concrete hall in the room-return estimate | 10 × 4 × 3 m, 50 cm walls | **Unknown**: ask for the CLEAR hall size and wall material |

## 4. Questions still to send

1. May the readout controller sit in a shielded box 2–3 m from the beam (Option C), or must everything except the memory boards stay 20 m away (Option B)?
2. What cabling exists between the beam area and the control room (type, length, free channels)? Can we lay four Cat6 cables and one power cable?
3. Which R2E papers did you mean (author Lerner)?
4. Is a trigger or timing signal available to users, and is the per-pulse charge logged to a file we can get afterwards?
5. What does Radiation Protection need in the proposal?
6. What thickness and size are the tungsten converters? Which shielding blocks exist (lead, polyethylene, borated polyethylene, boron carbide or cadmium sheet) and in what sizes?
7. Can the beam be defocused to about 1 cm diameter at the board for the direct-beam run, and can the charge be set reliably at 0.01–0.05 nC per pulse?
8. Inside the 1 m × 1 m area: may the boards sit about 30–50 cm to the side of the converter, and can lead or polyethylene blocks stand between them?
9. What are the inside dimensions of the CLEAR experimental hall and what are its walls made of (standard or borated concrete)? We need this to estimate neutrons scattered back from the walls.
10. How much beam time does a team typically get?
