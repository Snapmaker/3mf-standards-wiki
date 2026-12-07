# sparse_infill_density

> Location: Process → Strength → Infill → Sparse infill density

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Simple`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `sparse_infill_density`.  
[Type](../../../general_settings/option_type.md#integer-float-percentage): `Percentage`.  
[Default](../../../general_settings/option_type.md#default-value): `20`.  
[Unit](../../../general_settings/option_type.md#unit): `%`.  
[Range](../../../general_settings/option_type.md#range): `[0, 100]`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--sparse-infill-density=20%`.  

Infill density determines the amount of material used to fill the interior of a 3D print. It is usually expressed as a percentage, with 100% being completely solid.

- Higher density increases
    - Strength
    - Material usage
    - Print time.

> [!NOTE]
> Density is usually calculated as a percentage of the total infill volume, not the total print volume.  
> Nevertheless, **not all patterns interpret density the same way**, so the actual material usage may vary.  
> You can see how patterns affect material usage in [Density and material use](../../process/strength/infill_patterns_reference.md#density-and-material-use).
