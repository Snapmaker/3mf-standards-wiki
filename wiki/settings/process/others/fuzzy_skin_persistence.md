# fuzzy_skin_persistence

> Location: Process → Others → Fuzzy Skin → Skin Noise Persistence

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `fuzzy_skin_persistence`.  
[Type](../../../general_settings/option_type.md#integer-float-percentage): `Float`.  
[Default](../../../general_settings/option_type.md#default-value): `0.5`.  
[Range](../../../general_settings/option_type.md#range): `≤ 1`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--fuzzy-skin-persistence=1`.  

Controls how amplitude decays across octaves. Lower persistence results in smoother noise; higher persistence keeps finer-scale detail stronger.
