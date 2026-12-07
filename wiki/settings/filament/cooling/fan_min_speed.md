# fan_min_speed

> Location: Filament → Cooling → Part cooling fan → Material Part Cooling Fan
> Also in this section: `fan_cooling_layer_time`, `fan_max_speed`, `slow_down_layer_time` (each documented on its own page).

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Simple`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `fan_min_speed`.  
[Type](../../../general_settings/option_type.md#list-types): `Float list`.  
[Default](../../../general_settings/option_type.md#default-value): `20`.  
[Unit](../../../general_settings/option_type.md#unit): `%`.  
[Range](../../../general_settings/option_type.md#range): `[0, 100]`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--fan-min-speed=1`.  

Minimum part-cooling fan speed, in %. When a layer takes less time than the [Layer time](fan_cooling_layer_time.md) threshold, the fan speed is interpolated between this minimum and [fan_max_speed](fan_max_speed.md), depending on how short the layer time is: the shorter the layer, the closer to the maximum.

The layer time is estimated like the Preview, including acceleration, cornering and the printer's motion limits; see [slow_down_layer_time](slow_down_layer_time.md) for the details of how it is measured.
