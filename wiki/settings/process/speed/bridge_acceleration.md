# bridge_acceleration

> Location: Process → Speed → Acceleration → Bridge

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `bridge_acceleration`.  
[Type](../../../general_settings/option_type.md#list-types): `Float or Percentage list`.  
[Default](../../../general_settings/option_type.md#default-value): `50%`.  
[Unit](../../../general_settings/option_type.md#unit): `mm/s² or %`.  
[Range](../../../general_settings/option_type.md#range): `≥ 0`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--bridge-acceleration=20%`.  

Acceleration of [bridges](../../process/speed/bridge_speed.md). If the value is expressed as a percentage (e.g. 50%), it will be calculated based on the outer wall acceleration.
