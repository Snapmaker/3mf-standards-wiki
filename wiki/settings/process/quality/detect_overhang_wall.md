# detect_overhang_wall

> Location: Process → Quality → Overhangs → Detect overhang wall

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `detect_overhang_wall`.  
[Type](../../../general_settings/option_type.md#boolean): `Boolean`.  
[Default](../../../general_settings/option_type.md#default-value): `true`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--detect-overhang-wall=1`.  

Detects the overhang percentage relative to the line width and uses a different speed to print.
Walls with 100% overhang are printed with the bridge settings.

![overhang](../../../images/overhangs/overhang.png)
