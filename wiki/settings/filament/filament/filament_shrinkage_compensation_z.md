# filament_shrinkage_compensation_z

> Location: Filament → Filament → Basic information → Shrinkage (Z)

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `filament_shrinkage_compensation_z`.  
[Type](../../../general_settings/option_type.md#list-types): `Percentage list`.  
[Default](../../../general_settings/option_type.md#default-value): `100`.  
[Unit](../../../general_settings/option_type.md#unit): `%`.  
[Range](../../../general_settings/option_type.md#range): `≥ 10`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--filament-shrinkage-compensation-z=20%`.  

Enter the shrinkage percentage that the filament will get after cooling (94% if you measure 94mm instead of 100mm). The part will be scaled in Z to compensate.
