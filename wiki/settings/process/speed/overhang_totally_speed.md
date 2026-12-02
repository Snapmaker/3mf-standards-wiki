# overhang_totally_speed

> Location: Process → Speed → Overhang speed → 100%
> Also in this section: `overhang_1_4_speed`, `overhang_2_4_speed`, `overhang_3_4_speed`, `overhang_4_4_speed` (each documented on its own page).

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `overhang_totally_speed`.  
[Type](../../../general_settings/option_type.md#list-types): `Float or Percentage list`.  
[Default](../../../general_settings/option_type.md#default-value): `10`.  
[Unit](../../../general_settings/option_type.md#unit): `mm/s or %`.  
[Range](../../../general_settings/option_type.md#range): `≥ 0`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--overhang-totally-speed=1`.  

Speed of a wall that overhangs the layer below with no support at all (100% overhang, 0 overlap with the lower layer). It is the last level of the overhang speed curve: the speed blends linearly from the 75% level ([overhang_4_4_speed](overhang_4_4_speed.md)) at 75% overhang to this value at 100% overhang. See [overhang_1_4_speed](overhang_1_4_speed.md) for how the levels blend.

If the value is expressed as a percentage, it is calculated from the [outer wall speed](outer_wall_speed.md).

Fully unsupported walls are printed as overhang walls, whose base speed is the external [bridge speed](bridge_speed.md), so the actual speed never exceeds the external bridge speed.

This level is a Snapmaker Orca extension: upstream OrcaSlicer has no separate 100% field and treats fully unsupported walls as bridges, applying the 75% overhang level capped at the external bridge speed (or the bridge speed itself when [Slow down for curled perimeters](slowdown_for_curled_perimeters.md) is disabled).

> [!NOTE]
> A value of `0` falls back to the 75% level; if [overhang_4_4_speed](overhang_4_4_speed.md) is also `0`, the wall speed is used.
