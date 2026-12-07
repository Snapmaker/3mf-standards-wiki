# overhang_4_4_speed

> Location: Process → Speed → Overhang speed → 75%
> Also in this section: `overhang_1_4_speed`, `overhang_2_4_speed`, `overhang_3_4_speed`, `overhang_totally_speed` (each documented on its own page).

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `overhang_4_4_speed`.  
[Type](../../../general_settings/option_type.md#list-types): `Float or Percentage list`.  
[Default](../../../general_settings/option_type.md#default-value): `0`.  
[Unit](../../../general_settings/option_type.md#unit): `mm/s or %`.  
[Range](../../../general_settings/option_type.md#range): `≥ 0`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--overhang-4-4-speed=1`.  

This field sets the speed at 75% overhang; Snapmaker Orca blends linearly between it and the speeds at the neighbouring levels, including the 100% level ([overhang_totally_speed](overhang_totally_speed.md)). See [overhang_1_4_speed](overhang_1_4_speed.md) for the full explanation of how the overhang speeds are applied.

Overhang degrees are expressed as a percentage of [line width](../../process/quality/line_width.md). If the value is expressed as a percentage, the speed is calculated from the [outer wall speed](outer_wall_speed.md) for outer walls and from the [inner wall speed](inner_wall_speed.md) for inner walls.

> [!NOTE]
> A speed of `0` keeps the wall speed at this level.
