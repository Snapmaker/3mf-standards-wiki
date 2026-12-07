# machine_max_jerk_z

> Location: Printer → Motion ability → Jerk limitation → Z

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Simple`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `machine_max_jerk_z`.  
[Type](../../../general_settings/option_type.md#list-types): `Float list`.  
[Default](../../../general_settings/option_type.md#default-value): `0.2, 0.4`.  
[Unit](../../../general_settings/option_type.md#unit): `mm/s`.  
[Range](../../../general_settings/option_type.md#range): `≥ 0`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--machine-max-jerk-z=1`.  

Maximum jerk for the Z axis (M205 Z), written into the G-code machine envelope when the firmware flavor supports it and machine limits emission is enabled. On Marlin 2 it only applies when junction deviation is 0; when junction deviation is used instead, that value controls cornering.
