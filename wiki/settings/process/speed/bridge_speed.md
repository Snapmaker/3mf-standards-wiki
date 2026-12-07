# bridge_speed

> Location: Process → Speed → Overhang speed → External

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `bridge_speed`.  
[Type](../../../general_settings/option_type.md#list-types): `Float list`.  
[Default](../../../general_settings/option_type.md#default-value): `25`.  
[Unit](../../../general_settings/option_type.md#unit): `mm/s`.  
[Range](../../../general_settings/option_type.md#range): `≥ 1`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--bridge-speed=1`.  

Speed of the externally visible bridge extrusions. It is usually recommended to reduce the external bridge speed to improve print quality, while the [internal bridge speed](internal_bridge_speed.md) can be increased to reduce print time; the internal bridge speed can be set as a percentage of this value.

The external bridge speed is also limited by the filament's [max volumetric speed](../../filament/filament/filament_max_volumetric_speed.md).
