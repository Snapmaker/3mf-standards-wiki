# slicing_mode

> Location: Process → Others → Special mode → Slicing Mode

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `slicing_mode`.  
[Type](../../../general_settings/option_type.md#choice): `Choice`.  
[Default](../../../general_settings/option_type.md#default-value): `SlicingMode::Regular`.  
[Options](../../../general_settings/option_type.md#choice): `regular, even_odd, close_holes`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--slicing-mode=regular`.  

The slicing mode determines how the outlines found in each layer of the model are interpreted as solid areas or holes. Different modes can be used for models that need special handling.
