# line_width_reference

← [Process settings overview](../process_overview.md)

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

Line width is not one value. Snapmaker Orca starts from a global width, then lets each extrusion role override it. The slicer converts the chosen width and layer height into extruded volume, so changing a width also changes flow, cooling and strength. This page explains the fallback chain and how the per-feature keys interact. Each key still has its own page.

## Contents

- [The fallback chain](#the-fallback-chain)
- [Millimetres versus percentage](#millimetres-versus-percentage)
- [Per-feature widths](#per-feature-widths)
- [Width, layer height and flow](#width-layer-height-and-flow)
- [Arachne and Classic](#arachne-and-classic)
- [A practical tuning order](#a-practical-tuning-order)

## The fallback chain

[`line_width`](line_width.md) is the default. A per-feature key set to `0` means "use the default"; a non-zero value overrides it for that feature only.

```text
line_width (default)
  ├── initial_layer_line_width
  ├── outer_wall_line_width
  ├── inner_wall_line_width
  ├── sparse_infill_line_width
  ├── internal_solid_infill_line_width
  ├── top_surface_line_width
  ├── support_line_width
  ├── skin_infill_line_width
  └── skeleton_infill_line_width
```

The fallback is per feature, not per object. Setting `outer_wall_line_width` does not change infill or support width.

## Millimetres versus percentage

Every line-width key accepts a fixed millimetre value or a percentage of the nozzle diameter.

- A fixed value is predictable but must be revisited when the nozzle changes.
- A percentage follows the nozzle: `100%` on a 0.4 mm nozzle is 0.4 mm, and on a 0.6 mm nozzle it becomes 0.6 mm.
- `0` is not "zero width"; it means "not set, use the fallback".

A useful starting point is `100%` of the nozzle diameter. Values well below that can under-extrude thin walls; values much above `150%` can over-extrude and produce rough surfaces or blobs. Slightly wider internal lines often improve bonding and strength.

## Per-feature widths

| Key | Feature | Practical note |
|---|---|---|
| [`initial_layer_line_width`](initial_layer_line_width.md) | First layer | Wider first-layer lines improve adhesion; keep within what the nozzle can squish |
| [`outer_wall_line_width`](outer_wall_line_width.md) | Visible outer wall | Controls surface finish and dimensional accuracy; often slightly wider than the nozzle |
| [`inner_wall_line_width`](inner_wall_line_width.md) | Inner walls | Can be wider for strength without affecting the visible surface |
| [`sparse_infill_line_width`](sparse_infill_line_width.md) | Sparse infill | Wider lines print faster; too wide reduces fine detail |
| [`internal_solid_infill_line_width`](internal_solid_infill_line_width.md) | Solid infill inside the part | Wider lines speed up large solid areas |
| [`top_surface_line_width`](top_surface_line_width.md) | Top solid surface | Narrower lines usually give a smoother top |
| [`support_line_width`](support_line_width.md) | Support body | Wider lines make supports stronger and easier to remove in one piece |
| [`skin_infill_line_width`](../strength/skin_infill_line_width.md) | Skin infill | Width of the skin lines that form outer surfaces |
| [`skeleton_infill_line_width`](../strength/skeleton_infill_line_width.md) | Skeleton infill | Width of the skeleton lines inside the skin |

## Width, layer height and flow

Extruded volume is approximately:

```text
volume per mm = line width × layer height
```

Changing line width without changing flow ratio keeps the requested bead shape, but it changes how much material is demanded from the hotend. A very wide line at a high layer height can exceed the filament's maximum volumetric speed; the print then under-extrudes or the slicer slows down. Check [`filament_max_volumetric_speed`](../../filament/filament/filament_max_volumetric_speed.md) when increasing width and layer height together.

Width also affects the minimum feature size. A wall thinner than one line width cannot be printed as a full wall; the slicer may thin it, gap-fill it or leave it out.

## Arachne and Classic

With the [Classic wall generator](wall_generator_reference.md), the configured width is used directly for perimeter lines. With Arachne, the configured widths are targets: Arachne varies the actual bead width to fit the model geometry, so thin features may print narrower than the nominal value. The same per-feature keys still set the intended width range.

## A practical tuning order

1. Leave `line_width` at `0` (auto) or set a nozzle-relative default such as `100%`.
2. Set `outer_wall_line_width` for surface and dimensional accuracy.
3. Set `inner_wall_line_width` and infill widths for strength and speed.
4. Set `top_surface_line_width` if the top finish matters.
5. Set `support_line_width` only if supports need to be stronger or easier to remove.
6. Recheck flow and maximum volumetric speed after large width changes.

## Related settings

- [Line width](line_width.md)
- [Outer wall line width](outer_wall_line_width.md)
- [Inner wall line width](inner_wall_line_width.md)
- [Sparse infill line width](sparse_infill_line_width.md)
- [Internal solid infill line width](internal_solid_infill_line_width.md)
- [Top surface line width](top_surface_line_width.md)
- [Support line width](support_line_width.md)
- [Wall generator reference](wall_generator_reference.md)
