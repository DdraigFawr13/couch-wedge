# Rounds 6 and 7: plan (written 2026-12-23, before any new shape was scored)

**Physical result:** the user's wedge rocks a little on medium pile. Version not confirmed; the first design is the only one known to have been printed.

**Why it was missed:** tipping score on a solid floor; carpet model held level; weight never applied without the push; the stress tool's contact output (30% touching for v5, weight only) not read; score paid for a shorter base.

## Round 6: rocking
**Model.** Rigid wedge on carpet that only pushes back, free to sink, pitch (front to back) and roll (side to side). The pressure against squash curve comes from the tuft simulation of the ribbed base, not a guess.
**Must first reproduce the fault:** first design and v5 must visibly rock. If not, the model is wrong.
**Primary measure.** Rock = largest minus smallest pitch over the load cycle: weight 100, 200, 400, 800 N, each with sideways push 0, 0.2 and 0.4 of it. Worst of three carpets, load anywhere on the tread.
**Pass.** On medium pile: rock 1.5 degrees or less and at least half the first design's; base at least 95% touching; also better on low and plush. Roll 1.5 degrees or less with the load 10 mm off-centre.
**Also held:** stress 21 MPa or less with weight only AND with push, on 1 and 0.5 mm meshes; grip per weight not lower than v5's ribs; gaps 60-70 mm; tipping score 1 or more; prints on its side with no supports.
**Cost:** grams, hours, how far it sticks out behind the couch.

## Round 7: miss hunt
Fill the life table and six movements in the skill's miss-hunt.md. Check every blank row on first design, v5 and v6. Fix what fails.

### Amendment 1 (after a first screening, which had been seen)
At light load the ribs perch on top of the pile and one end can drop in alone, so bigger bases did not always score better. Use beds the ribs in, so the main case is now "bedded": pressed with 100 kPa once, then unloaded, simulated and not assumed. Fresh carpet is reported too. Roll is reported against the first design; the couch's long edge also resists it, which the model leaves out.

## Round 6 result
Solver first gave up on many cases (shown as 99 and as blank rolls); replaced, then matched a hand calculation (4.576 v 4.574 degrees). It reproduces the user's rocking: first design 2.2 degrees on bedded medium pile.
A bigger solid base helps, but two separate feet with an arch between do better: 0.4 degrees. Weight-only stress was 26 MPa in the first two-footed shape (limit 21), 19 with the push. Wide roots fixed it.

## Round 7: life table
| State | First design | v5 | v7 | How |
|---|---|---|---|---|
| Rock, medium pile, no foam pad | 2.2 | 4.3 | 0.5 | simulated |
| Rock, medium pile on a foam pad (assumed softness) | 6.0 | tips | 1.0 | simulated |
| Rock, plush on a soft pad | 7.5 | tips | 1.5 | simulated |
| Rock, worst gap 60-70 mm, on a pad | tips | tips | 1.5 | simulated |
| Rock, couch pulled back (0.2 of the weight) | tips | tips | 1.7 | simulated |
| Couch pressing off-centre before an 8 degree lean, on a pad | 4 mm | 0 | 10 mm | simulated |
| Step grip, level and at worst lean (couch edge radius 5) | 1.02, 0.82 | 2.29, 0.93 | 2.29, 2.17 | calculated |
| Peak stress, worst of weight, weight + push, push back | not rerun | not rerun | 20.1 MPa at 0.5 mm mesh, limit 21 | calculated |
| Push along the ribs (couch sliding sideways) | friction only | friction only | friction only | **not solved** |
| Couch lifts and jumps a step | 1.5 mm | 3 mm | 3 mm, two more steps behind it at a 63.5 mm gap | geometry |
| Months under load, warm room | - | - | not tested: PLA creeps | home check |
Same ranking on four sets of simulated carpet (new seeds, tufts half and twice as stiff). "Tips" means it leans until the couch stops it.
Final: 156 g and 3.1 h each, 80 mm wide, 156 mm long. Reaches 72 mm under the couch edge, sticks out 84 mm.
Tuft grip for the five ribs: see round 8.

## Round 8: strength and sudden loads (rules written before the runs)
Why: v7's tall arch was cut to save plastic. It left 19.3 MPa at 1000 N, and a dropped couch had never been checked.
Rules: two feet kept as v7. Stress at 1000 N 16 MPa or less in all three load mixes, 1 and 0.5 mm meshes. A 20 kg couch corner dropped 10 mm (worst carpet, about 2200 N) 35 MPa or less, under the low end of printed PLA's usual 40-55 MPa. Rock no worse than v7. The arch must stay clear of the pile. Least plastic that passes wins.

Result: `u` (arch 20) failed on the fine mesh (16.2 and 35.9 MPa). `s` (arch 18) passed: 15.7 and 34.6 MPa. `t` (arch 16) passed too, with 1.4% more section. **v8 = `s`**: 166.5 g, 3.2 h. Same feet as v7, so the same rocking result (1.0 degree on a pad). Filling the arch completely rocks 1.9 degrees, 4.2 on fresh pile. The arch top stays 17 mm or more above the backing in the 10 mm drop.
Drop estimate: energy balance, carpet and pad as the only cushion, so it errs high. A 25 mm drop gives 4600-5700 N, about 72-89 MPa: likely breaks.
Edge fault, reported by the user: the ribs were joined after the body was bevelled, which left hooks at every rib and small faces up to 50 degrees on v7 and the first v8. Body and ribs are now one outline with one 0.5 mm bevel; the steepest face left is 47 degrees, the bevel meshed round a corner.

Grip of the five ribs against v5's seven (`grip8.mjs`, 10 new carpets, 300 and 800 N, with and without a push). Rule: 95% on average, 90% everywhere. Result: 98.8% on average, but **one case fails**: 88% on low pile at 800 N with no push. With a push, the case that matters for sliding, it is 98-103%. The lowest grip found was 1.04 times the weight on it. Dragged at 800 N, tufts tear under both v5 (up to 10%) and v8 (up to 12% with a push, 54% under the front foot without one).
