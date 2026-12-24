# Couch wedge

A 3D-printed wedge that stops a couch sliding on carpet. It pushes in under the edge of a couch with a gap of about 2.5 in (63.5 mm).

![Couch wedge v8](final/couch-wedge-v8.png)

**Don't print v5.** The first design was reported to rock on medium-pile carpet, and in simulation v5 is worse. v8 fixes that in simulation, but hasn't been printed yet. Skip v7 too: its taller arch is weaker, and its edges have small hooks where the ribs meet the body.

## Print it

Open [`final/couch-wedge-v8-one.3mf`](final/couch-wedge-v8-one.3mf) in Bambu Studio and print one wedge first, to check it on your carpet. The settings are saved in the file. If it works, [`final/couch-wedge-v8-pair.3mf`](final/couch-wedge-v8-pair.3mf) prints two at once.

| Setting | Value |
|---|---|
| Orientation | On its side, no supports |
| Walls, infill, layers | 5 walls, 15% cubic, 0.2 mm |
| Set up for | Bambu Lab X1 Carbon, 0.4 mm nozzle, PLA+ |
| One wedge | 167 g, 3.2 hours |
| Pair | 333 g, about 6.4 hours |

For other slicers use the `.stl`; to edit the shape use the `.step` or the SolidCraft `.sc` file.

**Fit:** four steps suit gaps of about 58-70 mm. Push it in, steps first, until a step catches the couch's edge. Seating it can lift the couch by up to 3 mm. It reaches about 72 mm under the couch's edge, so check that nothing is in the way.

## Versions

| | First design | v4 | v5 |
|---|---|---|---|
| Plastic, one | 202 g | 99.5 g | 104.7 g |
| Time, one | 4.2 h | 2.0 h | 2.1 h |
| Underside | 65 pointed teeth | 25 pointed teeth | 7 full-width ribs |
| Simulated carpet grip | not run | baseline | +69% |
| Peak stress (limit 21 MPa) | not compared | 21.1 MPa | 18.6 MPa |

v8 (two ribbed feet, 80 mm wide): 167 g and 3.2 h. Peak stress is 15.7 MPa with 1000 N on one wedge (limit 21), and about 35 MPa if a 20 kg couch corner drops 10 mm onto it. Printed PLA usually breaks at 40-55, so a 25 mm drop could break it. On medium pile over a foam pad it rocks 1.0 degree in simulation, against 6.0 for the first design; v5 tips until the couch stops it. Pad softness was assumed. Plan and results: [ROUNDS-6-7.md](ROUNDS-6-7.md).

## How sure is this?

The grip gain is **simulated, not measured**. Ribs beat the v4 teeth on 20 of 20 fresh random carpets (97.5% interval 65-73%), and still won when friction, load and tuft strength
were changed. The simulation ranks designs; it doesn't give the real holding force. v8's five wider ribs grip about as well as v5's seven (99% on average), but 88% in one case: short pile, 800 N, no push. Not tested yet: v8 on a real carpet, pushes from the side, and months of load.

## What's here

- `final/`: v8, ready to print or edit, with v5 and v7 for the record
- `couch-wedge.*`, `make_wedge.py`: the first design
- `refine/`: the cycles that led to v4, with scripts and results
- `teeth/`: the carpet simulation and experiment. [`PROTOCOL.md`](teeth/PROTOCOL.md) has the plan, changes and results. Run it with `cargo build --release`, then `node experiment.mjs` (about 4 minutes). `build_v8.py` makes the part, `rock.py` is the rocking model and `drop.py` the drop estimate.
- `infographic/`: the whole story as a [poster](infographic/couch-wedge-poster.png), a long picture and a web page
- `slicer/`: the Bambu Studio presets used

The Python scripts expect Windows, SolidCraft and Bambu Studio. The stress runs also use `section_stress.py` from a separate skill that isn't included here.
