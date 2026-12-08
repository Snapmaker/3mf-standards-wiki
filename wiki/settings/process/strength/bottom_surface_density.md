# bottom_surface_density

> Location: Process → Strength → Top/bottom shells → Bottom surface density
> Visibility: not shown in the Process tab; set it per object or part in the Objects view (see below).

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Simple`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `bottom_surface_density`.  
[Type](../../../general_settings/option_type.md#integer-float-percentage): `Percentage`.  
[Default](../../../general_settings/option_type.md#default-value): `100`.  
[Unit](../../../general_settings/option_type.md#unit): `%`.  
[Range](../../../general_settings/option_type.md#range): `[10, 100]`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--bottom-surface-density=value`.  

Sets how much material is laid down on the bottom surface of the print, as a percentage. The bottom surface is the skin that faces the build plate, including the first layer.

- **100%** (default): the bottom surface is printed fully solid.
- **Below 100%**: the bottom surface lines are spaced further apart and follow the [bottom surface pattern](bottom_surface_pattern.md), which gives a more open underside.

The lowest value is 10%, so the bottom surface cannot be switched off completely. Only the outermost bottom skin is affected; the internal solid infill and the bridges keep their own density.

> [!WARNING]
> Lowering this value can reduce bed adhesion, because wider gaps between the lines mean that less material touches the plate. Use it only for a deliberate effect. It is not a fix for over-extrusion; for that, calibrate the [flow ratio](../quality/print_flow_ratio.md) instead.

## Where to set it

Snapmaker Orca 2.4.x has no **Bottom surface density** field in the Process tab. The value is still part of the process settings and can be changed for one object or part:

1. Switch the process settings from **Global** to **Objects**.
2. Select the row of the object or part in the **Wall loops** or **Infill density(%)** column. The **Strength** settings open in the panel next to the table.
3. Change **Bottom Surface Density**.

The field is greyed out while [Bottom shell layers](bottom_shell_layers.md) is 0. The command line accepts the value as well, for example `--bottom-surface-density=40%`.
