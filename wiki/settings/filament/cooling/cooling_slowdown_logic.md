# cooling_slowdown_logic

> Location: Filament → Cooling → Part cooling fan → Cooling slowdown logic
> Visibility: shown after [`slow_down_for_layer_cooling`](slow_down_for_layer_cooling.md) is checked.

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Develop`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `cooling_slowdown_logic`.  
[Type](../../../general_settings/option_type.md#list-types): `Choice list (single choice: Uniform cooling / Consistent surface)`.  
[Default](../../../general_settings/option_type.md#default-value): `uniform_cooling`.  
[Options](../../../general_settings/option_type.md#choice): `uniform_cooling, consistent_surface`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--cooling-slowdown-logic=value`.  

Selects how Snapmaker Orca reaches the minimum layer time set by [`slow_down_layer_time`](slow_down_layer_time.md) when [Slow down for layer cooling](slow_down_for_layer_cooling.md) is enabled.

- **Uniform cooling** (default): the classic behavior. The extra time is taken from all adjustable extrusion features of the layer; the fastest moves are slowed first until the layer reaches the target time, so infill, inner walls and outer walls all participate.
- **Consistent surface**: a two-phase strategy. Phase 1 slows only non-visible features — sparse and solid infill and internal perimeters — until the layer reaches the target time. If that is not enough, phase 2 also allows external perimeters and the first internal perimeter to slow. The outer-wall speed is therefore preserved as long as possible, which keeps the surface speed and gloss more consistent and reduces VFA (Vertical Fine Artifacts). If the layer still cannot reach the target, the normal minimum-speed floor applies.

When **Consistent surface** is selected, [`cooling_perimeter_transition_distance`](cooling_perimeter_transition_distance.md) becomes available. It keeps the last part of each perimeter loop at the original speed so the slowdown does not end with a visible speed step at the loop end.

Typical use: glossy or visibly critical surfaces, where a uniform slowdown leaves speed marks or changes the surface sheen. Matte and functional parts usually gain little. No official filament-specific recommendation is published; use the Preview speed view and the printed surface to judge the result.
