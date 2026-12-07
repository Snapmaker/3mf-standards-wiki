# extra_perimeters_on_overhangs

> Location: Process → Quality → Overhangs → Extra perimeters on overhangs

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `extra_perimeters_on_overhangs`.  
[Type](../../../general_settings/option_type.md#boolean): `Boolean`.  
[Default](../../../general_settings/option_type.md#default-value): `false`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--extra-perimeters-on-overhangs=1`.  

Create additional perimeter (overhang wall) paths over steep overhangs and areas where bridges cannot be anchored.

This option only works when [Detect overhang walls](detect_overhang_wall.md) is enabled, even though it stays visible and editable when that option is off.

![extra-perimeters-on-overhangs](../../../images/overhangs/extra-perimeters-on-overhangs.png)
