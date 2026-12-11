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

| 2026-12-11 | May the readout controller sit in a shielded box 2–3 m from the beam? | "It is OK to have a laptop close to the memory boards." How close, and behind what shielding, is not stated. | M. Joos, same ticket (reply to our 21 Nov follow-up) |
| 2026-12-11 | What cabling exists to the control room? | CERN provides the cabling; there is also WiFi | same |
| 2026-12-11 | Which R2E papers? | Giuseppe Lerner's publications ([ResearchGate profile](https://www.researchgate.net/profile/Giuseppe-Lerner)). We already use Lerner et al. 2023 (IEEE TNS 70(8) 1572) for validation. | same |
| 2026-12-11 | Trigger signal and per-pulse charge file? | A trigger is available. The charge per pulse comes from the CLEAR settings, within some error range, so it is not a measured value for each pulse. Total dose can be measured with radiochromic films. | same |
| 2026-12-11 | What does Radiation Protection need? | The total dose is the most important parameter | same |

### What the 11 Dec answers change

- **Readout placement:** Option C (controller next to the boards, outside the direct beam) is now possible, since a laptop may sit close to the boards and CERN provides cabling and WiFi. The team chose Option C on 11 Dec without asking how close is allowed; see `hardware/OPTION_B.md` for the risks and the fallback.
- **Per-pulse charge:** each pulse's charge is known only from the machine settings, not measured. Our time test assumed measured per-pulse charge: without it, pulse-to-pulse jitter can fake clustering in time (preliminary results, section 1). The spatial test, which carries the experiment, does not depend on it. We should ask how large the jitter is and whether any per-pulse monitor reading can be logged.
- **Trigger:** available, so the firmware can count pulses from it. We still need its type (TTL or NIM) and timing.
- **Radiation Protection:** total dose comes first. The "dose per hour at the board" task (issue 03) becomes the priority simulation, and the radiochromic films let us check it against a measurement.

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
| Trigger or timing signal for users | not stated in the document; the ticket (11 Dec) says a trigger is available | – |
| Cable distance to the control room | not stated; the ticket says about 20 m, and CERN provides the cabling | – |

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

## 4. Questions we did not send

Questions 1–5 of the earlier list were sent on 21 Nov and answered on 11 Dec (section 1).

**Not sent.** On 11 Dec the team decided to stop contacting CERN and to go ahead with Option C (`hardware/OPTION_B.md`). The questions below stay unanswered, so our values for them remain assumptions:

1. How close to the boards may the controller and laptop be, and behind what shielding? Would they be declared radioactive afterwards?
2. How large is the pulse-to-pulse charge variation at fixed settings? Can any per-pulse beam monitor reading be logged with a timestamp?
3. What kind of trigger signal is it (TTL or NIM, pulse width, timing relative to the beam)?
4. What thickness and size are the tungsten converters? Which shielding blocks exist (lead, polyethylene, borated polyethylene, boron carbide or cadmium sheet) and in what sizes?
5. Can the beam be defocused to about 1 cm diameter at the board for the direct-beam run, and can the charge be set reliably at 0.01–0.05 nC per pulse?
6. Inside the 1 m × 1 m area: may the boards sit about 30–50 cm to the side of the converter, with lead or polyethylene blocks between them?
7. What are the inside dimensions of the CLEAR experimental hall, and what are its walls made of (standard or borated concrete)?
8. How much beam time does a team typically get?
