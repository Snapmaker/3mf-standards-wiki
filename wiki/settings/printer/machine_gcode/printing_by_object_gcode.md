# printing_by_object_gcode

> Location: Printer → Machine G-code → Printing by object G-code → Printing by object G-code

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `printing_by_object_gcode`.  
[Type](../../../general_settings/option_type.md#text): `Text`.  
[Default](../../../general_settings/option_type.md#default-value): `(empty)`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--printing-by-object-gcode=value`.  

This G-code is executed at the start of each subsequent object in a by-object (sequential) print job; the first object is covered by the machine start G-code. It can be used to set specific parameters or perform actions for each object.
