# bottom_surface_pattern

> Location: Process → Strength → Top/bottom shells → Surface Pattern
> Also in this section: `top_surface_pattern` (each documented on its own page).

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Simple`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `bottom_surface_pattern`.  
[Type](../../../general_settings/option_type.md#choice): `Choice`.  
[Default](../../../general_settings/option_type.md#default-value): `ipMonotonic`.  
[Options](../../../general_settings/option_type.md#choice): `monotonic, monotonicline, rectilinear, alignedrectilinear, concentric, hilbertcurve, archimedeanchords, octagramspiral`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--bottom-surface-pattern=monotonic`.  

This setting controls the pattern of the surfaces.  
If [Shell Layers](bottom_shell_layers.md) is greater than 1, the surface pattern will be applied to the outermost shell layer only and the rest will use [Internal Solid Infill Pattern](../../process/strength/internal_solid_infill_pattern.md).

> [!TIP]
> See [Infill patterns reference](infill_patterns_reference.md) for the pattern families and their trade-offs, including typical strengths and weaknesses.

The surface patterns are:

- **[Concentric](infill_patterns_reference.md)**
- **[Rectilinear](infill_patterns_reference.md)**
- **[Monotonic](infill_patterns_reference.md)**
- **[Monotonic line](infill_patterns_reference.md)**: usually recommended for top surfaces.
- **[Aligned Rectilinear](infill_patterns_reference.md)**
- **[Hilbert Curve](infill_patterns_reference.md)**
- **[Archimedean Chords](infill_patterns_reference.md)**
- **[Octagram Spiral](infill_patterns_reference.md)**

> [!TIP]
> Enable [Align directions to model](../../process/strength/align_infill_direction_to_model.md) to make the top/bottom surface fill direction follow the model's orientation on the build plate.
