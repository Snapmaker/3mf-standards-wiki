# sparse_infill_rotate_template

> Location: Process → Strength → Infill → Infill rotation template metalanguage
> Also in this section: `solid_infill_rotate_template` (each documented on its own page).

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `sparse_infill_rotate_template`.  
[Type](../../../general_settings/option_type.md#text): `Text`.  
[Default](../../../general_settings/option_type.md#default-value): `(empty)`.  
[Unit](../../../general_settings/option_type.md#unit): `°`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--sparse-infill-rotate-template=value`.  

`sparse_infill_rotate_template` sets the rotation angle of the sparse infill layer by layer from a template. A plain comma-separated list such as `0, 90` alternates fixed angles; an instruction such as `+45` or `+45/10#` rotates the infill progressively over the print. While the template is non-empty it overrides [`infill_direction`](infill_direction.md); an empty value disables the template and the direction setting applies again. The control is shown when sparse infill density is above 0.

Only internal sparse infill follows this template; solid infill uses [`solid_infill_rotate_template`](solid_infill_rotate_template.md). Some patterns control their own direction, so Snapmaker Orca warns when the template is used with a pattern outside Rectilinear, Line, Zig Zag, Cross Zag and Locked Zag.

For the full syntax, joint signs, modifiers and examples, see the [infill rotation reference](infill_rotation_reference.md).

