# cooling_perimeter_transition_distance

> Location: Filament → Cooling → Part cooling fan → Perimeter transition distance
> Visibility: [`cooling_slowdown_logic`](cooling_slowdown_logic.md) is set to Consistent surface.

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Develop`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `cooling_perimeter_transition_distance`.  
[Type](../../../general_settings/option_type.md#list-types): `Float list`.  
[Default](../../../general_settings/option_type.md#default-value): `10.0`.  
[Unit](../../../general_settings/option_type.md#unit): `mm`.  
[Range](../../../general_settings/option_type.md#range): `[0, 50]`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--cooling-perimeter-transition-distance=1`.  

Length, in millimetres, at the end of every perimeter loop that is excluded from the cooling slowdown and keeps its original feedrate. The slowdown logic moves the speed transition away from the loop end, so the wall does not finish with a visible speed-step mark at the seam.

A value of `0` disables the protected segment: the whole loop can be slowed. The default is `10` mm and the range is `0–50` mm. The setting only applies when [`cooling_slowdown_logic`](cooling_slowdown_logic.md) is set to **Consistent surface**.

Larger values keep more of each loop at full speed, reducing the part of the wall that benefits from the slowdown; smaller values let the slowdown continue closer to the end. No official recommendation is published. Inspect the Preview speed view for a visible step near the end of outer walls, and the printed surface for marks, then adjust in small steps.
