# internal_solid_infill_pattern

> Location: Process → Strength → Infill → Internal Solid Infill

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Simple`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `internal_solid_infill_pattern`.  
[Type](../../../general_settings/option_type.md#choice): `Choice`.  
[Default](../../../general_settings/option_type.md#default-value): `ipMonotonicLine`.  
[Options](../../../general_settings/option_type.md#choice): `monotonic, monotonicline, rectilinear, alignedrectilinear, concentric, hilbertcurve, archimedeanchords, octagramspiral`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--internal-solid-infill-pattern=monotonic`.  

Line pattern of internal solid infill. If [Detect narrow internal solid infill](../../process/strength/detect_narrow_internal_solid_infill.md) is enabled, the [Concentric pattern](../../process/strength/infill_patterns_reference.md) will be used for small areas.
