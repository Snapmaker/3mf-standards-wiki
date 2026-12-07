# fill_multiline

> Location: Process → Strength → Infill → Fill Multiline

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Simple`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `fill_multiline`.  
[Type](../../../general_settings/option_type.md#integer-float-percentage): `Integer`.  
[Default](../../../general_settings/option_type.md#default-value): `1`.  
[Range](../../../general_settings/option_type.md#range): `[1, 5]`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--fill-multiline=1`.  

This setting allows the selected [infill pattern](sparse_infill_pattern.md) to be generated using up to 5 parallel extrusion lines per path, while preserving both the defined [infill density](sparse_infill_density.md) and the overall material usage.

To check which patterns support multiline infill, see [Multiline infill](infill_patterns_reference.md#multiline-infill) in the [Infill patterns reference](infill_patterns_reference.md).

![multiline-infill](../../../images/fill/multiline-infill.png)

> [!NOTE]
> Snapmaker Orca's approach is different from other slicers that simply multiply the number of lines and material usage, generating a denser infill than expected.  
> Snapmaker Orca keeps the cross-section constant for the set density.
>
>| Infill   Density % | Infill Lines | Snapmaker Orca Density | Other Slicers Density |
>|--------------------|--------------|--------------|-----------------------|
>| 10%                | 2            | 10%          | 20%                   |
>| 25%                | 2            | 25%          | 50%                   |
>| 40%                | 2            | 40%          | 80%                   |
>| 10%                | 3            | 10%          | 30%                   |
>| 25%                | 3            | 25%          | 75%                   |
>| 40%                | 3            | 40%          | 100%                  |
>| 10%                | 5            | 10%          | 50%                   |
>| 25%                | 5            | 25%          | 100%                  |
>| 40%                | 5            | 40%          | 100%                  |
