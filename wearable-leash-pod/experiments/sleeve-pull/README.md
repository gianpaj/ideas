# Pulling a 2.2 m leash from a harness sleeve

**The straight pull cleared all six test packs. The sideways pull stalled in two runs of the same twisted pack.** Opening the side seam all the way released the pack quickly and left long bights of loose webbing.

## Experiment log

1. The first model used 14 folded layers of 20 × 1 mm webbing, with contact between the layers. A spring-backed roof presses on the packet. The ring end stays on the fixture and a force-limited virtual hand draws the other end. Only the target for the hand is driven. The solver determines which links move.
2. The first 1 ms pilot became unstable during settling. Adding angular inertia delayed the instability until the pull began. I discarded both runs. Solver resets can make a failed simulation look like a leash that stayed packed.
3. A softer-contact pilot let some panels penetrate by several webbing thicknesses. I tightened the contact solver and shortened the time step. I also found that the initially twisted upper layer intersected the roof. I raised the platen 10 mm for loading that pack, then let the same spring close it before pulling. The results below exclude those pilots.
4. The straight pull cleared in the first accepted run. I repeated it with half the time step and with six panels per layer in place of four. I added side openings of 40 and 162 mm to compare sideways payout against the end-opening sleeve. I recorded loose length as well as the last fold clearing. The results include 18 direction, friction and twist combinations, six side-opening variants and eight refinement runs.

## Results

[Play the measured trajectories at half speed](replay.html) or [inspect every trial](results.csv). Time below starts when the hand begins moving.

| Pull on the end-opening sleeve | What happened |
| --- | --- |
| Straight back | All six packs cleared in 4.00–4.36 s across three friction settings, including the top-layer half twist. All six met the numerical checks below. At middle friction the flat pack cleared in 4.14 s, in 4.07 s with half the time step and in 4.23 s with finer panels. |
| Straight up | All six emptied in the solver. Four met the numerical checks. The other two exceeded the 1 mm contact-overlap check. The flat, middle-friction repeat with half the time step also cleared and met the checks. |
| Sideways | At low friction, a twisted pack still held 1.66 m after the full pull. Layers 1–12, counting from the ring end, remained partly inside. The amount inside varied by only 0.3 mm in the last half-second. With half the time step the same trial stalled again, this time with 0.87 m inside across layers 1–6. Both runs met the numerical checks. The stall repeated, but its precise location did not. The other five main sideways runs exceeded one or more numerical limits. Their apparent clearances and stalls need a bench test. |

The long open side gave the clearest trade-off. In a sideways pull at middle friction, the 162 mm opening emptied in 2.11 s. At one point the sleeve had released **1.20 m more strap than the straight-line distance between ring and grip**. The half-step repeat gave 2.10 s and 1.20 m. Across all three friction settings the peak excess ranged from 0.92 to 1.37 m. The held end can stay in the hand while a large loose bight falls out beside the dog. The model contains no legs or ground, so it gives no entanglement probability.

Opening just the first 40 mm of the side gave one usable result. At low friction it emptied in 3.90 s with 0.35 m peak excess. The middle- and high-friction cases exceeded the contact or joint tolerances, as did the middle-friction repeats with a smaller time step and finer panels. These results leave the short opening's advantage unresolved.

## What to try on the bench

Start with the end-opening sleeve. Mark the webbing every 100 mm and put a second mark at each fold. On a padded harness fixture, film an axial pull, then a 90° side pull with the upper layer deliberately half-twisted. Compare the loose length on the floor and the fold at the mouth when payout stops. Then unpick 40 mm of the side seam and repeat on the same sleeve. The long open side is a comparison for excessive spill. The test should reward controlled payout as well as clearance.

## Model and checks

- The strap has 14 layers, 20 mm width, 1 mm thickness and 12 g/m linear density. Its 71 rigid panel centreline lengths sum to 2.200 m. The two exposed ends start 12 mm outside the sleeve mouth. Neighbouring panels share a ball-like point constraint and a weak torque that aligns their width axes. MuJoCo supplies gravity, contact and sliding friction. The material can bend at joints. The shape of an individual panel stays flat.
- The fixture has a 162 × 25 mm interior footprint. A 6 g roof on a 35 N/m spring stands in for fabric pressing on the pack. It can lift and lower as folds pass. The floor and side walls stay fixed. A sewn sleeve can pucker, turn inside out and catch on seams, which this fixture cannot reproduce. The twist trial puts a half-turn into the uppermost layer during loading. The width axes at its two ends still differed by 177–179° when the draw started.
- After 0.35 s of settling, the hand target moves 2.199 m at 0.5 m/s and holds. A spring of 120 N/m couples the target to the handle end, with a 5 N force cap. The held end can lag or stall under load. Grip slip and ring detachment are excluded by construction. The force cap is a trial setting. The model supplies no canine or human force limit.
- Friction coefficients of 0.15, 0.35 and 0.60 apply to the strap and sleeve contacts. They are sensitivity settings. Measuring wet and dry samples would be necessary to assign them to real materials. The sleeve is fixed in space for each run. The straight, upward and sideways directions are separate trials.
- At 10 ms intervals the program clips each panel centreline against the current sleeve volume. Clearance requires less than 1 mm inside continuously for at least 0.10 s. Every reported clearance also finished with zero inside. Excess is the positive part of total strap length minus length inside minus direct ring-to-held-end distance. It measures how far payout can get ahead of the handler.
- I screened the outputs for solver warnings, contact penetration over one webbing thickness (1 mm), individual joint gaps or fixed-end drift over 0.5 mm, and summed joint gaps over 11 mm (0.5% of strap length). I also flagged unaccounted wall excursions over 0.5 mm before a tracked point first reached a permitted opening. The tracker samples panel ends and midpoints every 10 ms and can miss a brief exit. Contact depth is checked at every solver step. A flagged run stays in the data. These are numerical checks, not product acceptance limits. [MuJoCo contact model](https://mujoco.readthedocs.io/en/stable/modeling.html#contact-parameters)

## Reproduce a pull

The experiment used Python 3.12, MuJoCo 4.0.1 and NumPy 2.5.5. From this directory:

```sh
uv run --python 3.12 --with mujoco==4.0.1 --with numpy==2.5.5 pull.py --direction straight --mu .35
uv run --python 3.12 --with mujoco==4.0.1 --with numpy==2.5.5 pull.py --direction side --mu .15 --twist --trace /tmp/sleeve-twist.json
```

Use `--side-opening-mm 40` or `162` for the side-opening variants. The base time step is 0.000125 s with four panels per straight run. The refinements use `--dt .0000625` or `--sections 6`. Optional trace files contain coordinates in millimetres at 20 ms intervals, and time from the start of settling. The replay samples those coordinates every 40 ms.
