# machine_end_gcode

> Location: Printer → Machine G-code → Machine end G-code → Machine end G-code

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `machine_end_gcode`.  
[Type](../../../general_settings/option_type.md#text): `Text`.  
[Default](../../../general_settings/option_type.md#default-value): `M104 S0 ; turn off temperature\nG28 X0  ; home X axis\nM84     ; disable motors\n`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--machine-end-gcode=value`.  

This G-code is executed at the end of a print job, after all printing is complete. It is typically used to turn off heaters, move the print head away from the print, and perform any necessary post-print actions.
