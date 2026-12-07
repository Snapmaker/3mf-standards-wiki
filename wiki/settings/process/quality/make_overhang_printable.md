# make_overhang_printable

> Location: Process → Quality → Overhangs → Make overhang printable

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `make_overhang_printable`.  
[Type](../../../general_settings/option_type.md#boolean): `Boolean`.  
[Default](../../../general_settings/option_type.md#default-value): `false`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--make-overhang-printable=1`.  

This setting will modify the geometry to print overhangs without support material.  
Every overhang exceeding the [maximum angle](make_overhang_printable_angle.md) will be modified to be printable.
