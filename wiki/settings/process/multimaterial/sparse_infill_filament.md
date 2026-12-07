# sparse_infill_filament

> Location: Process → Multimaterial → Filament for Features → Sparse Infill
> Visibility (preliminary, pending review): Shown only in multi-material (not single-extruder multi-material) configurations

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `sparse_infill_filament`.  
[Type](../../../general_settings/option_type.md#integer-float-percentage): `Integer`.  
[Default](../../../general_settings/option_type.md#default-value): `1`.  
[Range](../../../general_settings/option_type.md#range): `≥ 1`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--sparse-infill-filament=1`.  

Filament to print internal sparse infill.  
When using a mixed nozzle size setup, you can use a larger nozzle for infill to speed up printing while maintaining good layer adhesion.
