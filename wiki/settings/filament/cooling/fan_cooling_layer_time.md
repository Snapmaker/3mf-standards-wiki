# fan_cooling_layer_time

> Location: Filament → Cooling → Part cooling fan → Material Part Cooling Fan
> Also in this section: `fan_min_speed`, `fan_max_speed`, `slow_down_layer_time` (each documented on its own page).

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Simple`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `fan_cooling_layer_time`.  
[Type](../../../general_settings/option_type.md#list-types): `Float list`.  
[Default](../../../general_settings/option_type.md#default-value): `60.0`.  
[Unit](../../../general_settings/option_type.md#unit): `s`.  
[Range](../../../general_settings/option_type.md#range): `[0, 1000]`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--fan-cooling-layer-time=1`.  

Layer time threshold for part cooling. Layers shorter than this value get extra part cooling: the fan speed is interpolated between [fan_min_speed](fan_min_speed.md) and [fan_max_speed](fan_max_speed.md) according to the layer time, and layers shorter than the [max fan speed threshold](slow_down_layer_time.md) get the maximum. Layers longer than this value run at the normal minimum fan speed, or with the fan off unless [Keep fan always on](reduce_fan_stop_start_freq.md) is enabled.

The layer time is estimated like the Preview, including acceleration, cornering and the printer's motion limits; see [slow_down_layer_time](slow_down_layer_time.md) for the details of how it is measured.
