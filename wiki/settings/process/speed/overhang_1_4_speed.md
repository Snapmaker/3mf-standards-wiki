# overhang_1_4_speed

> Location: Process → Speed → Overhang speed → 10%
> Also in this section: `overhang_2_4_speed`, `overhang_3_4_speed`, `overhang_4_4_speed`, `overhang_totally_speed` (each documented on its own page).

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `overhang_1_4_speed`.  
[Type](../../../general_settings/option_type.md#list-types): `Float or Percentage list`.  
[Default](../../../general_settings/option_type.md#default-value): `0`.  
[Unit](../../../general_settings/option_type.md#unit): `mm/s or %`.  
[Range](../../../general_settings/option_type.md#range): `≥ 0`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--overhang-1-4-speed=20%`.  

When [Slow down for overhang](enable_overhang_speed.md) is enabled, these speeds are applied to walls that overhang the layer below, by how much of their [line width](../../process/quality/line_width.md) is unsupported. Each field sets the speed at one overhang level, and the print speed blends linearly between neighbouring levels:

| Field | Applied at | Blends from |
| --- | --- | --- |
| 10% | 10% overhang | the wall speed, at 0% overhang |
| 25% | 25% overhang | the 10% speed |
| 50% | 50% overhang | the 25% speed |
| 75% | 75% overhang | the 50% speed |
| 100% ([overhang_totally_speed](overhang_totally_speed.md)) | 100% overhang | the 75% speed |

If expressed as a percentage, the speed is calculated from the [outer wall speed](outer_wall_speed.md) for outer walls and from the [inner wall speed](inner_wall_speed.md) for inner walls.

> [!NOTE]
> Upstream OrcaSlicer 2.5 documentation describes a different four-band model (10-25%, 25-50%, 50-75%, 75-87%, blending into the external bridge speed above 87%). Do not apply that model to Snapmaker Orca: this software uses the five anchors above, with the 100% level controlled by [overhang_totally_speed](overhang_totally_speed.md).

> [!NOTE]
> A speed of `0` at the 10%, 25%, 50% or 75% level keeps the wall speed there, so the speed blends toward the wall speed instead of slowing down. The 100% level has its own fallback, described on [overhang_totally_speed](overhang_totally_speed.md).
> [Slow down for curled perimeters](slowdown_for_curled_perimeters.md) extends the same slowdown to areas where walls have curled upwards.

> [!TIP]
> See the [Overhang speed reference](overhang_speed_reference.md) for how the five anchors, the bridge speeds and the curled-perimeter slowdown interact.
