# top_surface_density

> Location: Process → Strength → Top/bottom shells → Top surface density
> Visibility: not shown in the Process tab; set it per object or part in the Objects view (see below).

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Simple`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `top_surface_density`.  
[Type](../../../general_settings/option_type.md#integer-float-percentage): `Percentage`.  
[Default](../../../general_settings/option_type.md#default-value): `100`.  
[Unit](../../../general_settings/option_type.md#unit): `%`.  
[Range](../../../general_settings/option_type.md#range): `[0, 100]`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--top-surface-density=value`.  

Sets how much material is laid down on the top surface of the print, as a percentage.

- **100%** (default): the top surface is printed fully solid, which gives a smooth, closed top.
- **Below 100%**: the top surface lines are spaced further apart, so the [top surface pattern](top_surface_pattern.md) stays visible as a texture. How strong the texture looks depends on the pattern; see [Density and material use](infill_patterns_reference.md#density-and-material-use).
- **0%**: no top surface lines are printed; only the walls are left on the top layer.

Only the outermost top skin is affected. The solid layers underneath it and the internal solid infill stay at 100%, and bridges keep their own [bridge density](../quality/bridge_density.md).

Use it for a deliberate look or function, for example a top that grips better. It is not a fix for over-extrusion; for that, calibrate the [flow ratio](../quality/print_flow_ratio.md) instead. The sibling setting [bottom_surface_density](bottom_surface_density.md) does the same for the bottom surface.

## Where to set it

Snapmaker Orca 2.4.x has no **Top surface density** field in the Process tab. The value is still part of the process settings and can be changed for one object or part:

1. Switch the process settings from **Global** to **Objects**.
2. Select the row of the object or part in the **Wall loops** or **Infill density(%)** column. The **Strength** settings open in the panel next to the table.
3. Change **Top Surface Density**.

The field is greyed out while [Top shell layers](top_shell_layers.md) is 0, because then the object has no top shell. The command line accepts the value as well, for example `--top-surface-density=40%`.

> [!NOTE]
> Below 100% the top is no longer closed. The gaps between the lines let the layers underneath show through.
