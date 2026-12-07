# travel_acceleration

> Location: Process → Speed → Acceleration → Travel

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `travel_acceleration`.  
[Type](../../../general_settings/option_type.md#list-types): `Float list`.  
[Default](../../../general_settings/option_type.md#default-value): `10000`.  
[Unit](../../../general_settings/option_type.md#unit): `mm/s²`.  
[Range](../../../general_settings/option_type.md#range): `≥ 0`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--travel-acceleration=1`.  

Acceleration of [travel](../../process/speed/travel_speed.md) moves. This is usually set to a higher value than normal printing to reduce travel time.
