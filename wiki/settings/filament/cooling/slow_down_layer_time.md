# slow_down_layer_time

> Location: Filament → Cooling → Part cooling fan → Material Part Cooling Fan
> Also in this section: `fan_min_speed`, `fan_cooling_layer_time`, `fan_max_speed` (each documented on its own page).

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Simple`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `slow_down_layer_time`.  
[Type](../../../general_settings/option_type.md#list-types): `Float list`.  
[Default](../../../general_settings/option_type.md#default-value): `5.0`.  
[Unit](../../../general_settings/option_type.md#unit): `s`.  
[Range](../../../general_settings/option_type.md#range): `[0, 1000]`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--slow-down-layer-time=1`.  

Layer time threshold. Layers whose estimated print time is shorter than this value are considered too fast to cool: the part-cooling fan is driven to [fan_max_speed](fan_max_speed.md), and, when [Slow down for layer cooling](slow_down_for_layer_cooling.md) is enabled, the print speed of the fastest extrusions is reduced to a speed cap that is refined until the layer takes at least this long.

The layer time is estimated like the Preview: every move counts with acceleration, cornering and the printer's motion limits. A layer that starts with a filament change is counted from its first extrusion, so a long change cannot hide a fast layer; travels and wipes keep their speed but still count toward the layer time.

> [!TIP]
> See the [Cooling reference](cooling_reference.md) for how this threshold fits into the full fan and slowdown chain.
