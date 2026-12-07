# make_overhang_printable_angle

> Location: Process → Quality → Overhangs → Maximum angle

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `make_overhang_printable_angle`.  
[Type](../../../general_settings/option_type.md#integer-float-percentage): `Float`.  
[Default](../../../general_settings/option_type.md#default-value): `55`.  
[Unit](../../../general_settings/option_type.md#unit): `°`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--make-overhang-printable-angle=1`.  

Maximum angle of overhangs to allow after making steeper overhangs printable.  
90° will not change the model at all and allow any overhang, while 0 will replace all overhangs with conical material.

![overhang-printable](../../../images/overhangs/overhang-printable.png)

> [!TIP]
> Usually, a value between 45° and 60° works well for most printers and models.
