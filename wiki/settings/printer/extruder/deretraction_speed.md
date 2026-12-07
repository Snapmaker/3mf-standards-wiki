# deretraction_speed

> Location: Printer → Extruder N → Retraction → Deretraction speed

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `deretraction_speed[extruder_idx]`.  
[Type](../../../general_settings/option_type.md#list-types): `Float list`.  
[Default](../../../general_settings/option_type.md#default-value): `0`.  
[Unit](../../../general_settings/option_type.md#unit): `mm/s`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--deretraction-speed=1`.  

Speed for reloading filament into the nozzle. Zero means same speed of retraction.
