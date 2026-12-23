# Couch wedge

A 3D-printed wedge that stops a couch sliding on carpet. It pushes in under the edge of a couch with a gap of about 2.5 in (63.5 mm).

![Couch wedge v5](final/couch-wedge-v5.png)

## Print it

Open [`final/couch-wedge-v5-pair.3mf`](final/couch-wedge-v5-pair.3mf) in Bambu Studio. It holds two wedges with the settings saved.

| Setting | Value |
|---|---|
| Orientation | On its side, no supports |
| Walls, infill, layers | 5 walls, 15% cubic, 0.2 mm |
| Set up for | Bambu Lab X1 Carbon, 0.4 mm nozzle, PLA+ |
| One wedge | 105 g, 2.1 hours |
| Pair | 209 g, about 4.4 hours with warm-up |

For other slicers use the `.stl`; to edit the shape use the `.step` or the SolidCraft `.sc` file.

**Fit:** four steps suit gaps of about 58-70 mm. Push it in, steps first, until a step catches the couch's edge. Seating it can lift the couch by up to 3 mm.

## Versions

| | First design | v4 | v5 |
|---|---|---|---|
| Plastic, one | 202 g | 99.5 g | 104.7 g |
| Time, one | 4.2 h | 2.0 h | 2.1 h |
| Underside | 65 pointed teeth | 25 pointed teeth | 7 full-width ribs |
| Simulated carpet grip | not run | baseline | +69% |
| Peak stress (limit 21 MPa) | not compared | 21.1 MPa | 18.6 MPa |

## How sure is this?

The grip gain is **simulated, not measured**. Ribs beat the v4 teeth on 20 of 20 fresh random carpets (97.5% interval 65-73%), and still won when friction, load and tuft strength
were changed. The simulation ranks designs; it doesn't give the real holding force. Not tested yet: a real carpet, and pushes from the side.

## What's here

- `final/`: v5, ready to print or edit
- `couch-wedge.*`, `make_wedge.py`: the first design
- `refine/`: the cycles that led to v4, with scripts and results
- `teeth/`: the carpet simulation and experiment. [`PROTOCOL.md`](teeth/PROTOCOL.md) has the plan, changes and results. Run it with `cargo build --release`, then `node experiment.mjs` (about 4 minutes). `build_v5.py` makes the part.
- `slicer/`: the Bambu Studio presets used

The Python scripts expect Windows, SolidCraft and Bambu Studio. The stress runs also use `section_stress.py` from a separate skill that isn't included here.
