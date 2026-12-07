# mmu_segmented_region_interlocking_depth

> Location: Process → Multimaterial → Advanced → Interlocking depth of Segmented Region

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `mmu_segmented_region_interlocking_depth`.  
[Type](../../../general_settings/option_type.md#integer-float-percentage): `Float`.  
[Default](../../../general_settings/option_type.md#default-value): `0`.  
[Unit](../../../general_settings/option_type.md#unit): `mm`.  
[Range](../../../general_settings/option_type.md#range): `≥ 0`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--mmu-segmented-region-interlocking-depth=1`.  

Interlocking depth of a segmented region. On every other layer, the painted region reaches only this deep into the model instead of the [Maximum Width of Segmented Region](mmu_segmented_region_max_width.md), so consecutive layers interlock. Zero disables this feature. Hidden and ignored when [Interlocking Beam](interlocking_beam.md) is enabled.
