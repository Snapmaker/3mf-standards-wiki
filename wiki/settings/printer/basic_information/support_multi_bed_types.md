# support_multi_bed_types

> Location: Printer → Basic information → Printable space → Support multi bed types

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Simple`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `support_multi_bed_types`.  
[Type](../../../general_settings/option_type.md#boolean): `Boolean`.  
[Default](../../../general_settings/option_type.md#default-value): `false`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--support-multi-bed-types=1`.  

Once enabled, you can select the bed type in the drop-down menu, corresponding bed temperature will be set automatically.

![bed_type_selector](../../../images/bed/bed_type_selector.png)

This also enabled you to set each bed type in the [filament settings](../../filament/filament/cool_plate_temp.md).

![bed_type_material_temperature](../../../images/bed/bed_type_material_temperature.png)

Orca also support `curr_bed_type` variable in custom G-code.
For example, the following sample G-codes can detect the selected bed type and adjust the G-code offset accordingly for Klipper:

```c++
{if curr_bed_type=="Textured PEI Plate"}
  SET_GCODE_OFFSET Z=-0.05
{else}
  SET_GCODE_OFFSET Z=0.0
{endif}
```

Available bed types are:

- Smooth Cool Plate
- Smooth High Temp Plate
- Textured Cool Plate
- Textured PEI Plate
- Engineering Plate
- Cool Plate (SuperTack)
