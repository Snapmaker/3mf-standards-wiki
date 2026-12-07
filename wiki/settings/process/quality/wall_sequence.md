# wall_sequence

> Location: Process → Quality → Walls and surfaces → Walls printing order

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `wall_sequence`.  
[Type](../../../general_settings/option_type.md#choice): `Choice`.  
[Default](../../../general_settings/option_type.md#default-value): `WallSequence::InnerOuter`.  
[Options](../../../general_settings/option_type.md#choice): `inner wall/outer wall, outer wall/inner wall, inner-outer-inner wall`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--wall-sequence="inner wall/outer wall"`.  

Print sequence of the internal (inner) and external (outer) walls.  
The order applies to each side of a wall on its own: the walls around a hole follow it just like the walls around the contour.

> [!NOTE]
> Under an [Outer](../../process/others/brim_type.md), [Outer and Inner](../../process/others/brim_type.md) or [Leading edge only](../../process/others/brim_type.md) brim, the first layer prints its outer walls first whatever this setting, so the brim runs straight on into the outer wall.  
> [Auto](../../process/others/brim_type.md), [Mouse Ears](../../process/others/brim_ears_detection_length.md) and [Painted](../../process/others/brim_type.md) brims may leave the outer walls bare, so they keep this order.
