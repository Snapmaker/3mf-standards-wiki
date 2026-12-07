# infill_patterns_reference

← [Process settings overview](../process_overview.md)

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

`sparse_infill_pattern` chooses the geometry of the sparse infill inside a part. The key page holds the authoritative `[Options]` list and the default; this page groups those patterns and explains how the pattern interacts with density, multiline, direction, symmetry, rotation and anchoring. Every setting still has its own key page.

## Contents

- [What the setting does](#what-the-setting-does)
- [Pattern families](#pattern-families)
- [Density and material use](#density-and-material-use)
- [Multiline infill](#multiline-infill)
- [Direction, rotation and symmetry](#direction-rotation-and-symmetry)
- [Anchoring infill to walls](#anchoring-infill-to-walls)
- [Choosing a pattern](#choosing-a-pattern)

## What the setting does

[`sparse_infill_pattern`](sparse_infill_pattern.md) selects the path geometry that fills the internal sparse region. It does not set how much material is used; that is the job of [`sparse_infill_density`](sparse_infill_density.md). Changing the pattern at the same density changes the shape and direction of the internal structure, and it also enables or disables several related controls.

The default in Snapmaker Orca is Cross Hatch. At 100% density the sparse infill becomes solid and the [`internal_solid_infill_pattern`](internal_solid_infill_pattern.md) is used instead, so the sparse pattern no longer applies.

## Pattern families

The patterns available in Snapmaker Orca can be grouped by the kind of path they generate. The names below are the UI names.

| Family | Patterns | Character |
|---|---|---|
| Straight-line | Rectilinear, Aligned Rectilinear, Line | Parallel straight lines. Rectilinear alternates the line angle between layers; Aligned Rectilinear keeps one angle; Line is the plain straight-line variant and does not use the anchor settings. |
| Zig-zag | Zig Zag, Cross Zag, Locked Zag | A continuous zig-zag path. Cross Zag and Locked Zag are variants that make successive layers interlock. |
| Grid and triangular | Grid, Triangles, Tri-hexagon | Several straight-line directions in the same layer, forming a lattice. |
| 3D volumetric | Cubic, Adaptive Cubic, Quarter Cubic, Support Cubic, 3D Honeycomb, Lateral Honeycomb, Lateral Lattice, Cross Hatch, TPMS-D, TPMS-FK, Gyroid | Structured in three dimensions, so the same layer supports loads from more than one direction. |
| Curved and continuous | Concentric, Honeycomb, Hilbert Curve, Archimedean Chords, Octagram Spiral | Curved or single continuous paths. Concentric follows the inner outline of the part. |
| Lightning | Lightning | Branches only where the top surfaces need support and leaves large open volumes elsewhere. |

Most patterns use the same density percentage differently, so the same value does not guarantee the same material consumption. Two patterns may also fill the same volume with a very different number of path turns and travel moves.

## Density and material use

[`sparse_infill_density`](sparse_infill_density.md) is the requested fill fraction, from 0% to 100%. It is independent of the pattern, but the pattern decides how that fraction is distributed:

- A line-based pattern concentrates material along one or two directions.
- A 3D pattern spreads it over several directions.
- A curved or concentric pattern follows the shape of the part.

At 100% the slicer switches to solid infill and uses [`internal_solid_infill_pattern`](internal_solid_infill_pattern.md). If material use matters, compare candidate patterns on a test model at the density you actually print; the percentage alone is not a reliable predictor of filament consumption.

## Multiline infill

[`fill_multiline`](fill_multiline.md) turns one infill path into a small group of parallel extrusion lines. In Snapmaker Orca the range is 1 to 5 lines per path. The spacing is widened so that the requested density and the total material use stay the same; the line count changes the structure, not the amount of filament.

Multiline is supported by most straight-line patterns, all grid and triangular patterns, all 3D patterns, and by Honeycomb and Lightning. It has no effect on Zig Zag, Cross Zag, Locked Zag, Line, Concentric, Hilbert Curve, Archimedean Chords or Octagram Spiral. When anchoring is enabled, an anchor stops short of the other lines in its group instead of printing over them.

## Direction, rotation and symmetry

[`infill_direction`](infill_direction.md) sets the base angle of the sparse infill, from 0° to 360°, with a default of 45°. For the straight-line patterns it is the direction of the lines; Rectilinear flips that direction by 90° on alternate layers, while Aligned Rectilinear keeps it fixed. [`align_infill_direction_to_model`](align_infill_direction_to_model.md) makes the angle follow the model's rotation on the build plate.

[`sparse_infill_rotate_template`](sparse_infill_rotate_template.md) rotates the sparse direction per layer and overrides `infill_direction` while it is set. The template can be a comma-separated list of angles such as `0,30,60,90`, a relative step such as `+5`, or a step repeated every N layers such as `+5#5`. Some patterns control rotation themselves, so a template may not produce the expected result with them.

Adaptive Cubic and Support Cubic do not support sparse rotation: both `infill_direction` and the rotation template are ignored for those two patterns. Their solid-infill counterparts are not affected.

[`symmetric_infill_y_axis`](symmetric_infill_y_axis.md) mirrors the generated pattern about an axis parallel to Y through the center of the object. It is available for Zig Zag, Cross Zag and Locked Zag only; with any other pattern it has no effect.

## Anchoring infill to walls

[`infill_anchor`](infill_anchor.md) and [`infill_anchor_max`](infill_anchor_max.md) connect the ends of infill lines to an internal perimeter with a short segment of perimeter path. This avoids loose line ends and improves the bond between infill and walls.

- `infill_anchor` is the normal anchor length. Its default is 400% of the sparse infill line width; a value in millimeters is also accepted.
- `infill_anchor_max` limits how long the connecting segment may become. Its default is 20 mm. Setting it to 0 falls back to the legacy connection algorithm.
- When two line ends are close, the slicer may join them with a short straight segment instead of running each anchor to the wall.

The controls are pattern-dependent. Concentric hides both settings because its loops follow the outline and have no line ends to anchor. Line disables both settings. Multiline infill keeps anchors from crossing the sibling lines of the same path group.

## Choosing a pattern

There is no universal best pattern. A practical starting point is to decide what the internal structure has to do:

- Straight lines are easy to inspect and predictable; use them when a simple direction is enough.
- Grid, triangular and 3D patterns add support in more directions.
- Concentric follows round or flexible parts and keeps the infill parallel to the outline.
- Lightning is for parts that only need the top surfaces supported and can accept large internal voids.

Check the result on your own model at your print density. Strength, material use and print time depend on the combination of pattern, density, multiline count and part shape, so a rating measured on another model does not transfer directly.
