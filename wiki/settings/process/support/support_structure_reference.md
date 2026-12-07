# support_structure_reference

← [Process settings overview](../process_overview.md)

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

Support structure is the scaffold that holds up overhangs. The first decision is whether to use normal supports or tree supports; the rest of the keys then control where support is generated, how dense it is, how it touches the model and how easily it comes off. This page covers the shared structure keys. Interface layers and tree-specific branches have their own pages.

## Contents

- [Normal versus tree](#normal-versus-tree)
- [Where support is generated](#where-support-is-generated)
- [Density and pattern](#density-and-pattern)
- [Contact and removal](#contact-and-removal)
- [Bridging and small overhangs](#bridging-and-small-overhangs)
- [A practical tuning order](#a-practical-tuning-order)

## Normal versus tree

[`support_type`](support_type.md) selects the family:

| Value | Behavior | Typical use |
|---|---|---|
| `normal(auto)` | Vertical pillars under overhangs, generated automatically | General supports; predictable and easy to inspect |
| `tree(auto)` | Branches grow from the plate and merge into trunks | Less material, fewer marks, complex organic shapes |
| `normal(manual)` | Normal supports only where painted | Local control |
| `tree(manual)` | Tree supports only where painted | Local control with tree geometry |

Start with `normal(auto)` unless the part has large open areas or you need to minimize marks. Tree supports are covered in [Tree support reference](support_tree_reference.md); interface layers are covered in [Support interface reference](support_interface_reference.md).

## Where support is generated

- [`enable_support`](enable_support.md) is the master switch.
- [`support_threshold_angle`](support_threshold_angle.md) sets the overhang angle above which support is generated. Smaller values support more surfaces.
- [`support_on_build_plate_only`](support_on_build_plate_only.md) prevents support from starting on the model; it must grow from the plate.
- [`support_critical_regions_only`](support_critical_regions_only.md) limits support to areas that would otherwise fail, reducing material and marks.
- [`support_remove_small_overhang`](support_remove_small_overhang.md) skips tiny overhangs that can print without support.
- [`support_expansion`](support_expansion.md) grows or shrinks the support area horizontally; positive values can improve contact but make removal harder.

## Density and pattern

- [`support_base_pattern`](support_base_pattern.md) sets the line pattern of the support body. `Default` uses rectilinear for normal supports and hollow branches for tree supports.
- [`support_base_pattern_spacing`](support_base_pattern_spacing.md) sets the spacing between base lines. Larger spacing uses less material and is easier to remove; too large weakens the support.
- [`support_angle`](support_angle.md) rotates the support pattern in the horizontal plane; it does not change the overhang threshold.
- Support density is the result of pattern plus spacing; there is no single "density" percentage for normal supports.

## Contact and removal

- [`support_top_z_distance`](support_top_z_distance.md): vertical gap between support and the model's top surface. Too small fuses the support to the part; too large lets the overhang sag.
- [`support_bottom_z_distance`](support_bottom_z_distance.md): gap between support and the model below it when support starts on the model.
- [`support_object_xy_distance`](support_object_xy_distance.md): horizontal clearance between support and the object; prevents the support wall from fusing to the part.
- [`support_object_first_layer_gap`](support_object_first_layer_gap.md): clearance at the first layer when support starts on the model.
- [`support_interface_top_layers`](support_interface_top_layers.md) and related interface keys control the dense layer that actually touches the overhang; see the interface page.

As a rule: reduce Z gaps for better overhang quality, increase them for easier removal. Change one gap at a time and inspect the underside.

## Bridging and small overhangs

- [`bridge_no_support`](bridge_no_support.md) disables support under bridges that can be printed across.
- [`max_bridge_length`](max_bridge_length.md) sets the maximum bridge span that is printed without support.
- [`support_threshold_overlap`](support_threshold_overlap.md) controls how much support may overlap the model outline.

If a bridge prints cleanly, supporting it usually makes the underside worse. Test the bridge first, then add support only where it sags.

## A practical tuning order

1. Decide `support_type`: normal for predictable support, tree for material/marks.
2. Set `support_threshold_angle` and enable `support_critical_regions_only` if you want less support.
3. Choose `support_base_pattern` and `support_base_pattern_spacing`.
4. Tune `support_top_z_distance` and `support_object_xy_distance` for the balance between surface quality and removal.
5. Tune the interface layers last (see the interface page).
6. For tree supports, switch to the tree page for branch angle, diameter and tip settings.

## Related settings

- [Support type](support_type.md)
- [Enable support](enable_support.md)
- [Support threshold angle](support_threshold_angle.md)
- [Support base pattern](support_base_pattern.md)
- [Support base pattern spacing](support_base_pattern_spacing.md)
- [Support top Z distance](support_top_z_distance.md)
- [Support object XY distance](support_object_xy_distance.md)
- [Tree support reference](support_tree_reference.md)
- [Support interface reference](support_interface_reference.md)
