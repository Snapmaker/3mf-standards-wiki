# internal_bridge_speed

> Location: Process → Speed → Overhang speed → Internal

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `internal_bridge_speed`.  
[Type](../../../general_settings/option_type.md#list-types): `Float or Percentage list`.  
[Default](../../../general_settings/option_type.md#default-value): `150%`.  
[Unit](../../../general_settings/option_type.md#unit): `mm/s or %`.  
[Range](../../../general_settings/option_type.md#range): `≥ 1`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--internal-bridge-speed=1`.  

Speed of internal bridges. It can be set in mm/s or as a percentage of the [external bridge speed](bridge_speed.md); the default value is 150%.

It is usually recommended to increase the internal bridge speed to reduce print time, while keeping the external bridge speed low to improve print quality.
