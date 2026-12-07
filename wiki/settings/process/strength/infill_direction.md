# infill_direction

> Location: Process → Strength → Infill → Direction
> Also in this section: `solid_infill_direction` (each documented on its own page).

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `infill_direction`.  
[Type](../../../general_settings/option_type.md#integer-float-percentage): `Float`.  
[Default](../../../general_settings/option_type.md#default-value): `45`.  
[Unit](../../../general_settings/option_type.md#unit): `°`.  
[Range](../../../general_settings/option_type.md#range): `[0, 360]`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--infill-direction=1`.  

Controls the direction of the infill lines to optimize or strengthen the print.

[Adaptive Cubic](infill_patterns_reference.md) and [Support Cubic](infill_patterns_reference.md) do not support rotation, so the sparse infill direction and the sparse infill [rotation template](sparse_infill_rotate_template.md) are disabled for them. The solid infill direction and rotation template are not affected.

See [Infill patterns reference](infill_patterns_reference.md) for how the pattern families respond to the infill direction and rotation.

![fill-direction](../../../images/fill/fill-direction.png)

> [!TIP]
> Enable [Align directions to model](../../process/strength/align_infill_direction_to_model.md) to make this direction follow the model's orientation on the build plate.
