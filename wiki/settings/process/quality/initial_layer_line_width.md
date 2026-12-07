# initial_layer_line_width

> Location: Process → Quality → Line width → First Layer

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `initial_layer_line_width`.  
[Type](../../../general_settings/option_type.md#integer-float-percentage): `Float or Percentage`.  
[Default](../../../general_settings/option_type.md#default-value): `0`.  
[Unit](../../../general_settings/option_type.md#unit): `mm or %`.  
[Range](../../../general_settings/option_type.md#range): `[0, 1000]`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--initial-layer-line-width=20%`.  

A wider first layer (with a higher [first layer height](../../process/quality/initial_layer_print_height.md)) improves bed adhesion and compensates for uneven build surfaces.  
First layer line width also overrides [Brim's](../../process/others/brim_type.md) and [Skirt's](../../process/others/skirt_loops.md) line width.
