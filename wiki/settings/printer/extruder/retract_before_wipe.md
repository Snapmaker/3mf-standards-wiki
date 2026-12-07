# retract_before_wipe

> Location: Printer → Extruder N → Retraction → Retract amount before wipe

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `retract_before_wipe[extruder_idx]`.  
[Type](../../../general_settings/option_type.md#list-types): `Percentage list`.  
[Default](../../../general_settings/option_type.md#default-value): `100`.  
[Unit](../../../general_settings/option_type.md#unit): `%`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--retract-before-wipe=20%`.  

This is the length of fast retraction before a wipe, relative to retraction length.
