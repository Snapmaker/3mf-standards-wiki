# ironing_angle

> Location: Process → Quality → Ironing → Angle Offset

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `ironing_angle`.  
[Type](../../../general_settings/option_type.md#integer-float-percentage): `Float`.  
[Default](../../../general_settings/option_type.md#default-value): `-1`.  
[Unit](../../../general_settings/option_type.md#unit): `°`.  
[Range](../../../general_settings/option_type.md#range): `[-1, 359]`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--ironing-angle=1`.  

The angle of ironing lines offset relative to the top surface solid infill direction.  
This option can only be edited when the ironing [Pattern](ironing_pattern.md) is Rectilinear.

Commonly used ironing angle offsets are 0°, 45°, and 90°, each producing a different surface finish which will depend on your printer nozzle.

> [!TIP]
> Enable [Align directions to model](../../process/strength/align_infill_direction_to_model.md) to make the ironing direction follow the model's orientation on the build plate.
