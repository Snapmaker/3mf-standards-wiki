# wall_generator_reference

← [Process settings overview](../process_overview.md)

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

The wall generator decides how perimeters follow the model outline and how their extrusion width is chosen. This page compares the two generators and explains how the Arachne tuning keys interact. Each key has its own page for values, ranges and defaults.

## Contents

- [Classic vs Arachne](#classic-vs-arachne)
- [How Arachne handles wall width](#how-arachne-handles-wall-width)
- [Tuning wall transitions](#tuning-wall-transitions)
- [Thin features and bead width](#thin-features-and-bead-width)
- [Practical guidance](#practical-guidance)
- [Related settings](#related-settings)

## Classic vs Arachne

[`wall_generator`](wall_generator.md) selects the perimeter engine. Snapmaker Orca defaults to Arachne.

| Aspect | Classic | Arachne |
|---|---|---|
| Extrusion width | Constant, taken from the line width settings | Variable, adapted to the local geometry |
| Wall count | Fixed number of loops; thin areas get gap fill | Loops split and merge as the part gets thinner or thicker |
| Thin features | Gap fill, or a gap in the wall | Widened to a minimum bead width |
| Slicing speed | Faster and easy to predict | Slower, but smoother on organic shapes |
| Tuning keys below | No effect | Used by the engine |

## How Arachne handles wall width

Arachne measures the local thickness of the part and chooses the wall layout from it:

1. Features thinner than Minimum feature size are not printed.
2. Features between Minimum feature size and Minimum wall width are widened to the minimum wall width.
3. Thicker regions keep their own width; the engine splits or merges loops so that each bead stays close to the configured line width.

This is why the keys below are often described as one group: they all feed the same thickness decision.

## Tuning wall transitions

- [`wall_transition_angle`](wall_transition_angle.md) (default 10°, range 1-59°) is the wedge angle threshold for switching between an even and an odd number of walls. A wedge with an angle greater than this value gets no transition and no center walls. Lower values reduce the number and length of center walls, but can leave gaps or over-extrusion.
- [`wall_transition_filter_deviation`](wall_transition_filter_deviation.md) (default 25% of nozzle diameter) is a hysteresis margin around the minimum wall width. Widths inside the range from Minimum wall width minus the margin to twice Minimum wall width plus the margin keep their current wall count. A larger margin reduces wall-count changes, extrusion starts/stops and travel, but allows more width variation.
- [`wall_transition_length`](wall_transition_length.md) (default 100% of nozzle diameter) is the horizontal distance over which a split or merge is spread. Longer transitions are gentler; shorter ones change the wall count more abruptly.
- [`wall_distribution_count`](wall_distribution_count.md) (default 1) is the number of walls, counted from the center outwards, over which the width variation is shared. Lower values keep the outer walls at a more constant width.

## Thin features and bead width

| Key | Default | Role |
|---|---|---|
| [`min_bead_width`](min_bead_width.md) | 85% of nozzle diameter | Width used to widen thin features; also sets the thresholds for adding or splitting a middle wall |
| [`initial_layer_min_bead_width`](initial_layer_min_bead_width.md) | 85% of nozzle diameter | First-layer override; setting it to the nozzle diameter (100%) improves adhesion and gives a stable base |
| [`min_feature_size`](min_feature_size.md) | 25% of nozzle diameter | Features narrower than this are dropped from the print |
| [`min_length_factor`](min_length_factor.md) | 0.5 mm | Removes short, unclosed wall pieces; higher values remove more and longer pieces; top and bottom surfaces are not affected by this value |

All percentage values in this group are relative to the nozzle diameter.

## Practical guidance

- Keep Arachne for most models, especially those with thin walls, text or organic shapes. Choose Classic for constant-thickness parts where predictable width and fast slicing matter.
- If thin features disappear, lower Minimum feature size. If they become visibly fat, lower Minimum wall width.
- If the wall count flickers along a gradual taper, raise the transition filter margin or the transition length.
- If width variation on the outer surface becomes visible, lower the filter margin or keep the wall distribution count low.
- Set the first-layer minimum wall width to 100% of the nozzle diameter when first-layer adhesion matters.

## Related settings

- [`wall_generator`](wall_generator.md) — selects Classic or Arachne.
- [`wall_transition_angle`](wall_transition_angle.md), [`wall_transition_filter_deviation`](wall_transition_filter_deviation.md), [`wall_transition_length`](wall_transition_length.md), [`wall_distribution_count`](wall_distribution_count.md) — transition behavior.
- [`min_bead_width`](min_bead_width.md), [`initial_layer_min_bead_width`](initial_layer_min_bead_width.md), [`min_feature_size`](min_feature_size.md), [`min_length_factor`](min_length_factor.md) — thin-feature handling.
