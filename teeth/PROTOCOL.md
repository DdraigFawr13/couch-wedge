# Tooth experiment: plan (written before any tooth comparison was run)

**Question.** Which underside grips carpet best when the couch pushes the wedge sideways?
**Null hypothesis.** No candidate grips better than the v4 tooth.
**Alternatives.** H1 deeper teeth, H2 more or fewer teeth, H3 full-width ribs instead of pointed teeth, H4 forward-leaning (hooked) teeth, H5 blunt or rounded tips.

**Primary measure.** Grip = sideways force / weight, averaged over 8-14 mm of drag. **Secondary (reported, not used to pick).** Grip over the first 1-3 mm, pull on tufts (carpet wear).
**Controls.** Negative: flat underside, must read its friction input (0.25) within 5%. Reference: v4. Direction control: v4 dragged backwards must grip less.
**Blocking.** Every design meets the same random carpets (same seeds), so comparisons are paired.
**Held constant.** 400 N per wedge, friction 0.25, same patch 32 x 15 mm, same solver settings. All candidates must print on their side without supports.

**Stage 1, screening.** All designs x 3 carpets (6 mm low, 10 mm medium, 15 mm plush) x 3 seeds (1-3). Rank by the average of ratio to v4 over carpets. Screening only picks finalists; its gains are NOT claimed (winner's curse).
**Stage 2, confirmation.** Best 2 non-v4 designs, v4 and flat, on 10 NEW seeds (101-110) x 3 carpets.
**Pass rule.** Beats v4 only if, on stage 2 data: (a) mean paired gain >= 10%, (b) the 97.5% one-sided-corrected (Bonferroni, 2 finalists) confidence interval excludes zero, and (c) it is not worse than v4 by more than 5% on any single carpet.
**Stage 3, robustness.** Winner against v4 with changed assumptions: friction 0.15 and 0.35, load 150 and 800 N, backing friction 0.6, half speed, half time step. The ranking must hold in each; any flip is reported.
**Limits known in advance.** Tufts are modelled as single round 2 mm yarns, so differences in tip sharpness below about 2 mm cannot be resolved. Yarn stiffness is tuned to a plausible squash, not measured on this couch's carpet. A simulation ranks designs; only a pull test on the real carpet confirms them.

## Amendment 1 (after a first screening run that was thrown out; kept as screen-invalid-v1.json)
That run failed review: the flat control read 0.19-0.23 instead of 0.25 on tall pile (drag too short), and hooked teeth pulled tufts with 78 N, which real tufts can't hold.
Because of this, some results had been SEEN before this amendment (ribs ahead of points), so only stage 2 on new seeds counts as evidence.
1. Tufts tear out at 13.3 N root pull (3.0 lbf, the HUD minimum for cut pile, ASTM D1335). 2. Drag is 2 x pile + 8 mm; grip is averaged over the last 8 mm.
3. New limit: a finalist may not tear out over 5 percentage points more tufts than v4. 4. Added upright fins (H6: grip both ways). 5. Seeds raised to 6 for screening (1-6) and 20 for confirmation (101-120).
6. Solver rewritten in Rust and compared with the first version. The script picks the finalists by the rule, not a person. 7. Robustness adds tuft strength 27 N.

## Edge experiment (written before running)
H7: rounding inside corners lowers peak stress. H8: rounding the step noses (where the couch edge catches) weakens the hold. H9: a rounded front lead-in costs nothing.
Stress: worst of three gap positions, 1000 N down and 500 N sideways, solved at 1, 0.5 and 0.35 mm. A gain counts only if it is over 5% and has the same sign on all three meshes. Limit 21 MPa.
Hold: sideways force to climb a 3 mm step, couch edge radius 3-8 mm, nose radius q: tan(acos(1 - 3/(r+q))).
Rule: an edge stays sharp only where rounding it measurably costs function; every other edge a hand, foot or couch can touch is rounded or chamfered.

## Results
Teeth: H3 supported (ribs p16 +69%, CI 65..73%, 20/20, held in all 8 robustness runs). H1 not separable (7 v 10 mm). H4 rejected (tears out 41-98% of tufts). H5 rejected (blunt tips weaker). H2 mixed. Keep 7 mm ribs: same fit in the gap as v4.
Edges: H7 supported at the heel only (21.1 -> 18.6 MPa, R10 = R20). H8 supported (R1 nose loses 10-24% hold), so noses stay sharp.
