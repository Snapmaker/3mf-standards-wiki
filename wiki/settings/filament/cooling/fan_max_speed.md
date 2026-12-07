# fan_max_speed

> Location: Filament → Cooling → Part cooling fan → Material Part Cooling Fan
> Also in this section: `fan_min_speed`, `fan_cooling_layer_time`, `slow_down_layer_time` (each documented on its own page).

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Simple`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `fan_max_speed`.  
[Type](../../../general_settings/option_type.md#list-types): `Float list`.  
[Default](../../../general_settings/option_type.md#default-value): `100`.  
[Unit](../../../general_settings/option_type.md#unit): `%`.  
[Range](../../../general_settings/option_type.md#range): `[0, 100]`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--fan-max-speed=1`.  

These settings control the behavior of the part cooling fan during printing. Proper configuration of these parameters can significantly enhance print quality by optimizing cooling for different features and layer times.
