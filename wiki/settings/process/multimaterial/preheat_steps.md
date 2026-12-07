# preheat_steps

> Location: Process → Multimaterial → Ooze prevention → Preheat steps

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Develop`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `preheat_steps`.  
[Type](../../../general_settings/option_type.md#integer-float-percentage): `Integer`.  
[Default](../../../general_settings/option_type.md#default-value): `1`.  
[Range](../../../general_settings/option_type.md#range): `[1, 10]`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--preheat-steps=1`.  

Inserts multiple preheat commands (e.g. M104.1). Only useful for the Prusa XL. For other printers, set it to 1.
