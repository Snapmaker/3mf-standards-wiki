# curr_bed_type

> Location: Process → Plate Settings → Plate Settings → Bed type

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Simple`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `curr_bed_type`.  
[Type](../../../general_settings/option_type.md#choice): `Choice`.  
[Default](../../../general_settings/option_type.md#default-value): `Cool Plate`.  
[Options](../../../general_settings/option_type.md#choice): `Cool Plate, Engineering Plate, High Temp Plate, Textured PEI Plate, Textured Cool Plate, Supertack Plate`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--curr-bed-type=value`.  

Bed types supported by the printer.

| 枚举值 | G-code 中的 `curr_bed_type` | 英文界面名称 | 中文界面名称 |
|---|---|---|---|
| 0 | `Default Plate` | Same as Global Plate Type | 跟随全局打印板类型 |
| 1 | `Cool Plate` | Smooth Cool Plate | 光滑的低温打印床 |
| 2 | `Engineering Plate` | Engineering Plate | 工程材料热床 |
| 3 | `High Temp Plate` | Smooth PEI Plate | 光面PEI热床 |
| 4 | `Textured PEI Plate` | Textured PEI Plate | 纹理PEI热床 |
| 5 | `Textured Cool Plate` | Textured Cool Plate | 纹理的低温打印床 |
| 6 | `Graphic Effect Plate` | Graphic Effect Plate | 特效纹理热床 |
| 7 | `Supertack Plate` | Cool Steel Plate | 低温冷打钢板 |
