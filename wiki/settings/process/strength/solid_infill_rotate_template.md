# solid_infill_rotate_template

> Location: Process → Strength → Infill → Infill rotation template metalanguage
> Also in this section: `sparse_infill_rotate_template` (each documented on its own page).

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `solid_infill_rotate_template`.  
[Type](../../../general_settings/option_type.md#text): `Text`.  
[Default](../../../general_settings/option_type.md#default-value): `(empty)`.  
[Unit](../../../general_settings/option_type.md#unit): `°`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--solid-infill-rotate-template=1`.  

`solid_infill_rotate_template` sets the rotation angle of the solid infill layer by layer from a template. It uses the same syntax as the sparse version: a comma-separated list such as `0, 90` alternates fixed angles, while `+45` or `+45/10#` rotates progressively. While the template is non-empty it overrides [`solid_infill_direction`](solid_infill_direction.md); an empty value disables the template and the direction setting applies again.

The template covers top, bottom and internal solid infill. Not every solid infill pattern supports rotation, so check the layer preview after enabling it. For the full syntax, joint signs, modifiers and examples, see the [infill rotation reference](infill_rotation_reference.md).

