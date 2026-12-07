# detect_narrow_internal_solid_infill

> Location: Process → Strength → Advanced → Detect narrow internal solid infill

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `detect_narrow_internal_solid_infill`.  
[Type](../../../general_settings/option_type.md#boolean): `Boolean`.  
[Default](../../../general_settings/option_type.md#default-value): `true`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--detect-narrow-internal-solid-infill=1`.  

This option auto-detects narrow internal solid infill areas. If enabled, the [concentric pattern](../../process/strength/infill_patterns_reference.md) will be used in those areas to speed up printing. Otherwise, they use the selected [internal solid infill](../../process/strength/internal_solid_infill_pattern.md) pattern (for example, the [rectilinear pattern](../../process/strength/infill_patterns_reference.md)).
