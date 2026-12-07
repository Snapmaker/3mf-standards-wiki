# support_interface_reference

← [Process settings overview](../process_overview.md)

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

A support is not printed the same way all the way up. Its body is a sparse scaffold, while the last few layers that meet the model form a dense **interface** that carries the supported surface. This page explains how the interface keys work as one system: layer counts, Z gaps, pattern and spacing, filament assignment, the tree-only contact-area filter and support ironing. Each key still has its own page.

## Contents

- [Interface versus support body](#interface-versus-support-body)
- [Top and bottom interface layers](#top-and-bottom-interface-layers)
- [Z distances](#z-distances)
- [Interface pattern and spacing](#interface-pattern-and-spacing)
- [Interface filament](#interface-filament)
- [Minimum contact area for tree supports](#minimum-contact-area-for-tree-supports)
- [Support ironing](#support-ironing)
- [Normal versus tree supports](#normal-versus-tree-supports)
- [A practical tuning order](#a-practical-tuning-order)

## Interface versus support body

For normal supports the body is printed with the [base pattern](support_base_pattern.md) and [base pattern spacing](support_base_pattern_spacing.md) — 2.5 mm between lines by default. Tree supports leave the branches hollow by default, with only their walls printed. Sparse fill is fast, uses little material and peels away easily, but a surface printed directly on it would sag between the lines.

The interface is a denser stack placed exactly where support touches the model. It has its own pattern and its own spacing, and it can use its own filament. Less spacing means a denser interface; spacing `0` makes it solid. The interface, not the body, decides how smooth the supported surface is and how easily the support detaches.

Interface settings only apply when support is enabled with [`enable_support`](enable_support.md) and a support type is chosen with [`support_type`](support_type.md).

## Top and bottom interface layers

[`support_interface_top_layers`](support_interface_top_layers.md) sets the number of dense layers under an overhang, below the [Z distance](#z-distances) gap. The default is `3`. These layers face the model surface and mostly determine its finish.

[`support_interface_bottom_layers`](support_interface_bottom_layers.md) sets the dense layers where a support stands on the model, protecting that surface from the support body. The default is `0`; the value `-1` means **Same as top** and reuses the top count. A bottom interface can be used on its own with top layers set to `0`.

The layer count is the total interface thickness, counted in printed layers and including the layer that touches the model. More layers give a flatter, better supported surface, but take longer and are harder to peel off. With both values at `0` there is no interface at all: the base pattern runs all the way to the model, which is fastest and easiest to remove but leaves the roughest overhang.

When the interface has its own filament assigned, this number also decides how many layers use that filament before the body material takes over — see [Interface filament](#interface-filament).

## Z distances

[`support_top_z_distance`](support_top_z_distance.md) is the vertical gap between the top of the support interface and the overhang above it. [`support_bottom_z_distance`](support_bottom_z_distance.md) is the gap between the model and a support resting on it. Both default to `0.2` mm.

Both values are rounded to a multiple of the layer height unless [Independent support layer height](independent_support_layer_height.md) is enabled, which lets support layers use their own height. That option changes the height of the support layers, not the number of interface layers, and it is not available with the Organic tree style.

A top Z distance of `0` is intended for soluble supports: the interface is printed in direct contact with the model so the two materials bond. In that case the bottom Z distance is ignored when bottom interface layers exist.

The gap is a trade-off. A smaller gap supports the overhang more accurately and leaves a smoother underside, but the support is harder to remove and may fuse to the model. A larger gap is easier to peel but lets the overhang sag.

## Interface pattern and spacing

[`support_interface_pattern`](support_interface_pattern.md) chooses how the interface lines are laid out. The default `auto` prints straight lines at 90° to [Pattern angle](support_angle.md) and switches to concentric loops when the interface touches the model — the usual case for soluble supports. `rectilinear` keeps straight lines; with the Snug style they are rotated a further 45°. `concentric` follows the interface outline and peels off in one piece. `rectilinear_interlaced` alternates ±45° on successive layers, which ties the stack together and makes it stiffer. `grid` crosses two line sets on every layer, one aligned with the base pattern.

The same pattern rules apply to normal and tree supports. If the spacing is wide enough that the interface is no longer solid, `auto` and `rectilinear` fall back to the base support pattern so the sparse lines still anchor to each other.

[`support_interface_spacing`](support_interface_spacing.md) is the top interface line spacing; [`support_bottom_interface_spacing`](support_bottom_interface_spacing.md) is the bottom one. Both default to `0.5` mm, and `0` means a solid interface. The two values are independent, so a bottom interface keeps its own spacing even when top interfaces are turned off.

When [support ironing](#support-ironing) is enabled, the top interface is forced solid and the top interface spacing is hidden and ignored.

## Interface filament

[`support_interface_filament`](support_interface_filament.md) assigns a filament to the interface only; `Default` means the current filament is used. The body is controlled separately by [`support_filament`](support_filament.md). When the two differ, the [interface layer count](#top-and-bottom-interface-layers) also sets how many layers switch to the interface material before the body material resumes.

[`support_interface_not_for_body`](support_interface_not_for_body.md) keeps the interface filament out of the support body when possible. The option is shown only when an interface filament is selected and the base is `Default`, and it defaults to on. This saves a special — often expensive or soluble — filament for the layers where it does the work.

A typical use is a soluble interface filament with a cheap body filament, or a PLA/PETG pair that does not bond, so the interface separates cleanly.

## Minimum contact area for tree supports

[`support_interface_min_area`](support_interface_min_area.md) is a tree-only filter. It is hidden for normal supports, and normal supports always generate their interface without this test.

The value is an area threshold in mm², applied to each overhang region on each layer — the projected area where the support would meet the model. The size of the support column below it does not matter. The default is `0.25` mm²; lowering it gives more regions a dense interface, and `0` removes the filter entirely.

With the Tree Slim, Tree Strong and Tree Hybrid styles, a region larger than the value gets the top interface layers; a region at or below it is supported directly by the branches. Tree Hybrid keeps the interface on the overhangs printed as polygon columns regardless of the value. With Organic supports, the value controls how far the interface stack is extended downward: it continues while the remaining overhang area on the next lower layer is at least the value, and a branch tip becomes interface only when its round contact area is larger than the value.

The filter needs [`support_interface_top_layers`](support_interface_top_layers.md) above `0`; bottom interface layers are not filtered. The interface pattern and spacing only decide how a qualifying interface is printed. Two exceptions matter: with top layers above `0` and [top Z distance](support_top_z_distance.md) at `0`, every tree contact gets an interface and the area test is bypassed; and with the Slim, Strong and Hybrid styles, very small pointed overhang fragments under 4 mm² are supported without an interface even when the value is `0`.

## Support ironing

[`support_ironing`](support_ironing.md) re-prints over the top support interface at the same height with a small flow to smooth it, in the same way ironing smooths a top surface. Enabling it also prints the top interface and the raft interface solid.

The option is available when the support has top interface layers or a raft is used. Once it is on, three keys become visible:

- [`support_ironing_pattern`](support_ironing_pattern.md): `rectilinear` (default) or `concentric`.
- [`support_ironing_flow`](support_ironing_flow.md): material extruded relative to a normal interface layer, default `10%`, range 0-100%.
- [`support_ironing_spacing`](support_ironing_spacing.md): distance between ironing lines, default `0.1` mm, range 0-1 mm.

Ironing acts on the top interface, not on a bottom interface. It costs extra time and material, and too high a flow causes over-extrusion on the interface surface.

## Normal versus tree supports

Normal supports print vertical columns and put the interface on top of each column. The area filter does not apply, and the base pattern and spacing describe the column fill.

Tree supports grow branches that reach the model, so the contact area varies from branch to branch. The minimum contact area decides which contacts receive a dense interface, while [`tree_support_tip_diameter`](tree_support_tip_diameter.md) and [`tree_support_top_rate`](tree_support_top_rate.md) shape the branch tips themselves. When a denser contact is needed, prefer interface layers over a very high branch density — see [Tree supports](support_tree_reference.md) and [`support_style`](support_style.md).

The interface pattern rules and the interface filament behaviour are the same for both families. The differences are the tree-only area filter, the branch geometry keys, and the fact that [Independent support layer height](independent_support_layer_height.md) is unavailable with the Organic style.

## A practical tuning order

1. Enable support and choose the support type and style; decide whether this is a normal or tree problem before touching interface values.
2. Set the top interface layers (three is a good default) and, when the support lands on the model, the bottom interface layers.
3. Set the top Z distance. About 0.2 mm is a good starting point; go lower for a smoother underside, and use `0` only with soluble supports.
4. Set the interface spacing. `0.5` mm peels easily; `0` gives the best surface. If ironing is enabled, the top spacing is ignored.
5. Pick the interface pattern; `auto` is a safe default. For tree supports, adjust the minimum contact area so small contacts skip the dense interface.
6. If the supported surface is still rough, enable support ironing and tune its flow and spacing.
7. If the interface sticks or leaves marks, raise the Z distance or the interface spacing; if the model sags, do the opposite.
