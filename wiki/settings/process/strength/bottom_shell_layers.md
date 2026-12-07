# bottom_shell_layers

> Location: Process → Strength → Top/bottom shells → Shell Layers
> Also in this section: `top_shell_layers` (each documented on its own page).

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Simple`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `bottom_shell_layers`.  
[Type](../../../general_settings/option_type.md#integer-float-percentage): `Integer`.  
[Default](../../../general_settings/option_type.md#default-value): `3`.  
[Unit](../../../general_settings/option_type.md#unit): `layers`.  
[Range](../../../general_settings/option_type.md#range): `≥ 0`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--bottom-shell-layers=1`.  

This is the number of solid shell layers, including the surface layer.  
When the thickness calculated from this value is less than [shell thickness](bottom_shell_thickness.md), the shell layers will be increased.

These layers are printed over the [sparse infill](../../process/strength/sparse_infill_density.md), so increasing **shell layers** will increase overall part strength and top surface quality.
It's usually recommended to have at least 3 shell layers for most prints.
