# infill_combination

> Location: Process → Strength → Advanced → Infill Combination

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `infill_combination`.  
[Type](../../../general_settings/option_type.md#boolean): `Boolean`.  
[Default](../../../general_settings/option_type.md#default-value): `false`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--infill-combination=1`.  

Automatically combine [sparse infill](../../process/strength/sparse_infill_density.md) of several layers so they print together, reducing print time. Walls are still printed with the original [layer height](../../process/quality/layer_height.md).

![fill-combination](../../../images/fill/fill-combination.png)
