# precision_reference

← [Process settings overview](../process_overview.md)

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

The Precision group holds the tolerances and corrections that decide how faithfully Snapmaker Orca reproduces the model. Some keys shape the sliced geometry, one changes how the path is written into G-code, and the rest correct systematic size errors. They are all accuracy-versus-cost switches: a more faithful result costs slicing time, G-code size, or a calibration print. Each key keeps its own page with the exact type, default, range and CLI example.

## Contents

- [The keys at a glance](#the-keys-at-a-glance)
- [Path simplification](#path-simplification)
- [Arc fitting](#arc-fitting)
- [Slice gap closing](#slice-gap-closing)
- [Polyholes](#polyholes)
- [X-Y compensation](#x-y-compensation)
- [Elephant foot compensation](#elephant-foot-compensation)
- [Precise wall and precise Z height](#precise-wall-and-precise-z-height)
- [How the tolerances interact](#how-the-tolerances-interact)
- [Suggested tuning order](#suggested-tuning-order)
- [When to leave the defaults](#when-to-leave-the-defaults)
- [Related settings](#related-settings)

## The keys at a glance

| Key | Default | Role |
|---|---|---|
| [`slice_closing_radius`](slice_closing_radius.md) | 0.049 mm | Fills small cracks in the sliced mesh |
| [`resolution`](resolution.md) | 0.01 mm | Simplifies contours before G-code is written |
| [`enable_arc_fitting`](enable_arc_fitting.md) | off | Writes G2/G3 arcs instead of runs of G1 lines |
| [`xy_hole_compensation`](xy_hole_compensation.md) | 0 mm | Grows or shrinks holes in the XY plane |
| [`xy_contour_compensation`](xy_contour_compensation.md) | 0 mm | Grows or shrinks outer contours in the XY plane |
| [`elefant_foot_compensation`](elefant_foot_compensation.md) | 0 mm | Shrinks the first layer on the build plate |
| [`elefant_foot_compensation_layers`](elefant_foot_compensation_layers.md) | 1 layer | Number of layers the shrink fades over |
| [`precise_outer_wall`](precise_outer_wall.md) | on | Adjusts the spacing of the outer wall |
| [`precise_z_height`](precise_z_height.md) | off | Trims the last layers to hit the model height |
| [`hole_to_polyhole`](hole_to_polyhole.md) | off | Converts round holes to polygons |
| [`hole_to_polyhole_threshold`](hole_to_polyhole_threshold.md) | 0.01 mm or % | Circularity tolerance used to detect holes |
| [`hole_to_polyhole_twisted`](hole_to_polyhole_twisted.md) | on | Rotates the polygon on every layer |

## Path simplification

[`resolution`](resolution.md) (default 0.01 mm, range ≥ 0) is the master tolerance of the group. Before a path is turned into G-code, the sliced contour is simplified to remove points that lie within this distance of a straight line. The value is a real length, so its effect depends on the model size and on how fine the model mesh is:

- Smaller values keep more points. Curves and small features stay faithful, but slicing takes longer and the G-code grows.
- Larger values remove more points. Slicing gets faster and the file smaller, but curves become visibly faceted and small features can disappear.

The default suits most models. Raise it only when slicing time is a real constraint, such as large models on a slow computer, and change it in small steps. The same value is reused by arc fitting, which gives it a second effect described below.

## Arc fitting

[`enable_arc_fitting`](enable_arc_fitting.md) (off by default) replaces runs of short straight G1 moves with fewer G2/G3 arc commands. It changes how the toolpath is encoded, not how the model is sliced, so it is not a quality setting: a print does not become better just because it is on.

Use it when G-code size matters and the printer firmware understands G2/G3:

- Smaller files: faster upload, less storage, fewer memory writes, which is useful for SD cards.
- Fewer moves for the firmware planner, which helps slow controllers and tasks such as power-loss recovery.
- Smoother curves when the model has few polygons.

Risks and limits:

- Firmware that ignores or poorly supports G2/G3 can print the file incorrectly or slowly.
- An arc keeps one radius, so a curve that tightens or loosens meets the next move at a sharper change of direction; the firmware splits the arc back into segments and may slow down there.
- The final smoothness depends on the firmware's arc segmentation resolution; a coarse value can make curves look faceted.
- On Klipper-based printers the usual recommendation is to leave it off, because the firmware splits arcs back into line segments anyway.
- It is not available on belt printers or while [Extrusion rate smoothing](../speed/max_volumetric_extrusion_rate_slope.md) is enabled; enabling extrusion rate smoothing also turns arc fitting off.

## Slice gap closing

[`slice_closing_radius`](slice_closing_radius.md) (default 0.049 mm, range ≥ 0) repairs the triangle mesh before slicing: cracks narrower than twice this radius are closed, so they do not become gaps in the layers. It is a mesh-repair step, not a path tolerance, but the default is deliberately small because closing a gap can merge nearby walls and reduce the effective resolution. Raise it only when a model slices with unwanted gaps caused by a defective mesh; a large value can also close real narrow slots.

## Polyholes

Round holes are the weakest shape in FFF printing: a circle exported as many tiny segments, or as a coarse polygon, often prints undersized. [`hole_to_polyhole`](hole_to_polyhole.md) (off by default) replaces almost-circular holes with a polygon computed from the nozzle size and the largest diameter of the hole. The polygon sits on the outer boundary of the hole, and its flat sides are printed as straight segments, so the opening matches the intended diameter more closely. The conversion applies to holes, not to outer contours.

Two keys refine it:

- [`hole_to_polyhole_threshold`](hole_to_polyhole_threshold.md) (default 0.01 mm or % of the radius) is the detection margin: how far a point may deviate from the estimated circle and still count as part of a circular hole. A larger margin accepts holes from coarse CAD exports. Only convex holes with more than eight points are considered; the same margin matches a hole from one layer to the next, and a hole is converted only if it spans at least two layers or sits on the first layer. It is shown only while conversion is enabled.
- [`hole_to_polyhole_twisted`](hole_to_polyhole_twisted.md) (on by default) rotates the polygon slightly on every layer through five orientations, so its corners do not form continuous vertical lines. Turned off, every layer uses the same orientation and the corners line up over the full height of the hole.

Polyholes correct roundness and diameter; they do not compensate material shrinkage. If a hole is uniformly too small after conversion, measure it and use [`xy_hole_compensation`](xy_hole_compensation.md) instead of loosening the detection margin.

## X-Y compensation

Two keys apply a fixed size offset in the XY plane, in millimeters:

- [`xy_hole_compensation`](xy_hole_compensation.md) (default 0) changes hole size: positive values make holes bigger, negative values make them smaller.
- [`xy_contour_compensation`](xy_contour_compensation.md) (default 0) changes outer contour size: positive values make contours bigger, negative values make them smaller.

They exist because printed dimensions drift from the model: filament shrinkage or expansion, temperature, and calibration errors all shift the result. The right value comes from a test print of the exact printer and filament combination, not from a rule of thumb. Keep both at 0 until a measured error is available, and change one key at a time so the effect can be attributed. Both are all-layer corrections; for a first-layer-only error use elephant foot compensation instead.

## Elephant foot compensation

The first layers of a print often bulge outwards because of the weight above, thermal expansion, a high bed temperature or imperfect bed leveling. [`elefant_foot_compensation`](elefant_foot_compensation.md) (default 0 mm, range ≥ 0) shrinks the first layer by the given distance, and [`elefant_foot_compensation_layers`](elefant_foot_compensation_layers.md) (default 1, range ≥ 1) sets how many layers the correction fades over. The first layer gets the full value, each following layer gets less, and layers above the chosen count get no compensation.

A few practical points:

- The compensation applies only when the object sits directly on the build plate; it is skipped when a raft is used.
- The preview shows a slightly smaller footprint, and a brim can look detached from the object; in the printed part the brim is still attached.
- With a large compensation value, enable [Brim use EFC outline](../others/brim_type.md) so the brim follows the compensated outline.
- Do not use this key to fix global shrinkage; it would make every layer except the first ones wrong.

## Precise wall and precise Z height

[`precise_outer_wall`](precise_outer_wall.md) (on by default, Simple mode) slightly increases the spacing between the outer wall and the adjacent inner wall when [walls print inner-first](wall_sequence.md). The slicer normally assumes the extruded bead has an oval cross-section with overlap; removing that overlap on the outer wall improves dimensional accuracy and layer consistency. It has no effect with the outer-inner and inner-outer-inner wall sequences.

[`precise_z_height`](precise_z_height.md) (off by default) adjusts the height of the last layers so the finished object matches the model height even when that height is not a multiple of the layer height. For example, a 20.1 mm cube sliced at 0.2 mm would normally end at 20.2 mm; with the key on, the top layers are shortened and the print ends at 20.1 mm. Enable it only when the exact height matters; otherwise the normal rounded-up height is harmless.

## How the tolerances interact

- **Resolution and arc fitting share one tolerance.** Arc fitting uses the resolution value as its fitting tolerance. Tightening resolution makes the arcs follow the path more closely but produces more and shorter arcs; loosening it coarsens both the simplified contours and the arcs. When both keys are active, tune them together.
- **Resolution does not fix holes.** The polyhole detection margin decides which holes are recognized and converted; it does not simplify walls, and a finer resolution does not make an out-of-round hole round. Hole diameter is corrected by X-Y compensation.
- **Earlier steps cannot be undone later.** Slice gap closing repairs the mesh before paths exist. If it merges a real narrow slot, no resolution value brings the slot back; if a step skips geometry, later tolerances cannot restore it. Keep the aggressive steps small and targeted.
- **X-Y compensation and elephant foot compensation work at different scopes.** X-Y compensation applies to every layer; elephant foot compensation applies only to the first layers on the build plate. Using elephant foot compensation for a global size error makes the rest of the part wrong.

## Suggested tuning order

Work from the cheapest and most reversible change to the most specific:

1. **Start from the defaults and identify the problem on a print,** not in the preview: slow slicing, large G-code, undersized holes, wrong outer size, first-layer bulge, or wrong height.
2. **Slicing speed or detail:** adjust [`resolution`](resolution.md) in small steps while the remaining settings are stable, because arc fitting inherits the new tolerance.
3. **G-code size:** if the firmware supports G2/G3, enable [`enable_arc_fitting`](enable_arc_fitting.md). On Klipper-based printers, leave it off. Do not expect it to speed up slicing.
4. **Mesh gaps:** if defective meshes slice with unwanted gaps, raise [`slice_closing_radius`](slice_closing_radius.md) only as far as needed.
5. **Hole fit:** for round holes, try [`hole_to_polyhole`](hole_to_polyhole.md) first; adjust [`hole_to_polyhole_threshold`](hole_to_polyhole_threshold.md) only if a hole is not detected. If the hole is still consistently too small or too large, measure it and use [`xy_hole_compensation`](xy_hole_compensation.md).
6. **Outer size:** measure a test print and use [`xy_contour_compensation`](xy_contour_compensation.md). Keep the value per filament, since shrinkage differs.
7. **First layer:** if the bottom edge bulges, set [`elefant_foot_compensation`](elefant_foot_compensation.md) and choose the fade-out with [`elefant_foot_compensation_layers`](elefant_foot_compensation_layers.md). Enable Brim use EFC outline for large values.
8. **Height:** only when the exact model height matters, enable [`precise_z_height`](precise_z_height.md).
9. **Wall accuracy:** keep [`precise_outer_wall`](precise_outer_wall.md) on unless the wall sequence ignores it or a test shows a problem.

## When to leave the defaults

The default set is already neutral, and most prints never need it changed:

- [`resolution`](resolution.md) at 0.01 mm and [`slice_closing_radius`](slice_closing_radius.md) at 0.049 mm are fine unless slicing is slow or the mesh is broken.
- [`enable_arc_fitting`](enable_arc_fitting.md), [`hole_to_polyhole`](hole_to_polyhole.md), [`xy_hole_compensation`](xy_hole_compensation.md), [`xy_contour_compensation`](xy_contour_compensation.md) and [`elefant_foot_compensation`](elefant_foot_compensation.md) are opt-in corrections; turning them on without a reason adds risk or time.
- [`precise_outer_wall`](precise_outer_wall.md) is a safe default; leave it on.
- [`elefant_foot_compensation_layers`](elefant_foot_compensation_layers.md) and [`hole_to_polyhole_twisted`](hole_to_polyhole_twisted.md) only matter while their master keys are active.
- [`precise_z_height`](precise_z_height.md) is worth enabling only for height-critical parts.

Change a key only after observing the problem it solves, and change one at a time.

## Related settings

- Path and output: [`resolution`](resolution.md), [`enable_arc_fitting`](enable_arc_fitting.md), [`slice_closing_radius`](slice_closing_radius.md)
- Holes: [`hole_to_polyhole`](hole_to_polyhole.md), [`hole_to_polyhole_threshold`](hole_to_polyhole_threshold.md), [`hole_to_polyhole_twisted`](hole_to_polyhole_twisted.md), [`xy_hole_compensation`](xy_hole_compensation.md)
- Size and first layer: [`xy_contour_compensation`](xy_contour_compensation.md), [`elefant_foot_compensation`](elefant_foot_compensation.md), [`elefant_foot_compensation_layers`](elefant_foot_compensation_layers.md)
- Walls and height: [`precise_outer_wall`](precise_outer_wall.md), [`precise_z_height`](precise_z_height.md), [`wall_sequence`](wall_sequence.md)
