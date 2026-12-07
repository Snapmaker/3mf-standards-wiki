# machine_max_acceleration_e

> Location: Printer → Motion ability → Acceleration limitation → E

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Simple`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `machine_max_acceleration_e`.  
[Type](../../../general_settings/option_type.md#list-types): `Float list`.  
[Default](../../../general_settings/option_type.md#default-value): `5000, 5000`.  
[Unit](../../../general_settings/option_type.md#unit): `mm/s²`.  
[Range](../../../general_settings/option_type.md#range): `≥ 0`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--machine-max-acceleration-e=1`.  

Safeguard maximum acceleration for the E axis (M201 E). It caps the acceleration set by the process when that value exceeds this limit, and the limit is written into the G-code machine envelope when the firmware flavor supports it and machine limits emission is enabled.
