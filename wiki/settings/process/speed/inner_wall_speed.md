# inner_wall_speed

> Location: Process → Speed → Other layers speed → Inner wall

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `inner_wall_speed`.  
[Type](../../../general_settings/option_type.md#list-types): `Float list`.  
[Default](../../../general_settings/option_type.md#default-value): `60`.  
[Unit](../../../general_settings/option_type.md#unit): `mm/s`.  
[Range](../../../general_settings/option_type.md#range): `≥ 1`.  
[Aliases](../../../general_settings/option_type.md#aliases): `perimeter_feed_rate`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--inner-wall-speed=1`.  

Speed of the inner walls, which are printed faster than the outer wall to reduce print time. Their flow is still recommended to stay well below the [maximum volumetric speed](../../filament/filament/filament_max_volumetric_speed.md) to ensure good layer adhesion and reduce internal stresses in the material.
