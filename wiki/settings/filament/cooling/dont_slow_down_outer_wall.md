# dont_slow_down_outer_wall

> Location: Filament → Cooling → Part cooling fan → Don't slow down outer walls
> Visibility (preliminary, pending review): Shown after slow_down_for_layer_cooling is enabled

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Simple`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `dont_slow_down_outer_wall`.  
[Type](../../../general_settings/option_type.md#list-types): `Boolean list`.  
[Default](../../../general_settings/option_type.md#default-value): `false`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--dont-slow-down-outer-wall=1`.  

If enabled, this setting will ensure external perimeters are not slowed down to meet the minimum layer time. This is particularly helpful in the below scenarios:

1. To avoid changes in shine when printing glossy filaments
2. To avoid changes in external wall speed which may create slight wall artifacts that appear like Z banding
3. To avoid printing at speeds which cause VFAs (fine artifacts) on the external walls

When enabled, the outer walls are left out of the slowdown: they always print at their [outer wall speed](../../process/speed/outer_wall_acceleration.md) and their time counts as fixed time, like travels.

The whole missing time is then taken from the rest of the extrusions, so:

- Inner walls, infill and other features are slowed down more than they would be otherwise, and can end up slower than the outer wall.
- [Min print speed](slow_down_min_speed.md) is reached sooner, so small layers are more likely to finish faster than the Layer time.
- Overhang walls are still slowed down, as they are a different feature from the outer wall.

Using a Layer time of 22 s (12 s missing):

| Feature | Without the option | With the option |
| --- | --- | --- |
| Outer wall | 95.2 mm/s | 100 mm/s |
| Inner wall | 95.2 mm/s | 94.7 mm/s |
| Sparse infill | 95.2 mm/s | 94.7 mm/s |

Without the option, the cap reaches the outer wall and all three print at $\frac{2000}{9 + 12} \approx 95.2$ mm/s.  
With it, the outer wall keeps its 100 mm/s and the inner wall and infill drop to $\frac{1800}{7 + 12} \approx 94.7$ mm/s.

This keeps the outer surface consistent between layers at the cost of less cooling time on small layers.
