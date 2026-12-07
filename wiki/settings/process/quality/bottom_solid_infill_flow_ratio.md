# bottom_solid_infill_flow_ratio

> Location: Process → Quality → Walls and surfaces → Surface flow ratio
> Also in this section: `print_flow_ratio`, `top_solid_infill_flow_ratio` (each documented on its own page).

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `bottom_solid_infill_flow_ratio`.  
[Type](../../../general_settings/option_type.md#integer-float-percentage): `Float`.  
[Default](../../../general_settings/option_type.md#default-value): `1`.  
[Range](../../../general_settings/option_type.md#range): `[0, 2]`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--bottom-solid-infill-flow-ratio=1`.  

The Flow ratio (`print_flow_ratio`) scales all extrusion flow of the object proportionally.

The top and bottom surface flow ratios affect the amount of material for [top or bottom solid infill](../../process/strength/top_shell_thickness.md). You can decrease them slightly to get a smoother surface finish.  
The actual top or bottom surface flow used is calculated by multiplying this value by the [filament flow ratio](../../filament/filament/filament_flow_ratio.md), and if set, the object's flow ratio.

> [!TIP]
> Before using a value other than 1, it is recommended to calibrate the flow ratio to ensure that the flow ratio is set correctly for your printer and filament.
