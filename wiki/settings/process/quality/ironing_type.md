# ironing_type

> Location: Process → Quality → Ironing → Type

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `ironing_type`.  
[Type](../../../general_settings/option_type.md#choice): `Choice`.  
[Default](../../../general_settings/option_type.md#default-value): `IroningType::NoIroning`.  
[Options](../../../general_settings/option_type.md#choice): `no ironing, top, topmost, solid`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--ironing-type="no ironing"`.  

This setting controls which layers are ironed.

- **All top surfaces**: All [top surfaces](../../process/strength/top_shell_thickness.md) will be ironed. This is the most common setting and is used to smooth out the top layers of the print.  
  ![ironing-top-surfaces](../../../images/ironing/ironing-top-surfaces.png)
- **Topmost surface only**: Only the last [top layer](../../process/strength/top_shell_thickness.md) of each object will be ironed. This is useful for prints where only the last layer needs to be smoothed.  
  ![ironing-topmost-surface](../../../images/ironing/ironing-topmost-surface.png)
- **All solid layers**: All solid layers, including [internal solid infill](../../process/strength/internal_solid_infill_pattern.md) and [top layers](../../process/strength/top_shell_thickness.md), will be ironed. This can be useful for prints that require a very smooth finish on all solid surfaces but may increase print time significantly.  
    ![ironing-all-solid-layers](../../../images/ironing/ironing-all-solid-layers.png)
