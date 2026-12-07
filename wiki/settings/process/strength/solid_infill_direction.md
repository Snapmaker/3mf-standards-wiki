# solid_infill_direction

> Location: Process → Strength → Infill → Direction
> Also in this section: `infill_direction` (each documented on its own page).

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `solid_infill_direction`.  
[Type](../../../general_settings/option_type.md#integer-float-percentage): `Float`.  
[Default](../../../general_settings/option_type.md#default-value): `45`.  
[Unit](../../../general_settings/option_type.md#unit): `°`.  
[Range](../../../general_settings/option_type.md#range): `[0, 360]`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--solid-infill-direction=1`.  

Controls the direction of the infill lines to optimize or strengthen the print.

[Adaptive Cubic](../../process/strength/infill_patterns_reference.md) and [Support Cubic](../../process/strength/infill_patterns_reference.md) do not support rotation, so the sparse infill direction and the sparse infill [rotation template](solid_infill_rotate_template.md) are disabled for them. The solid infill direction and rotation template are not affected.

![fill-direction](../../../images/fill/fill-direction.png)

> [!TIP]
> Enable [Align directions to model](../../process/strength/align_infill_direction_to_model.md) to make this direction follow the model's orientation on the build plate.
