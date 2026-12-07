# ooze_prevention

> Location: Process → Multimaterial → Ooze prevention → Ooze prevention
> Visibility (preliminary, pending review): Shown only in multi-material printing

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `ooze_prevention`.  
[Type](../../../general_settings/option_type.md#boolean): `Boolean`.  
[Default](../../../general_settings/option_type.md#default-value): `false`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--ooze-prevention=1`.  

This option will drop the temperature of the inactive extruders to prevent oozing.
