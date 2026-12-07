# symmetric_infill_y_axis

> Location: Process → Strength → Infill → Symmetric infill Y axis

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `symmetric_infill_y_axis`.  
[Type](../../../general_settings/option_type.md#boolean): `Boolean`.  
[Default](../../../general_settings/option_type.md#default-value): `false`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--symmetric-infill-y-axis=1`.  

When enabled, the infill pattern is mirrored about an axis parallel to the Y axis that passes through the center of the object. This is useful for symmetric components: the mirrored infill keeps the texture of matching sides consistent.

In Snapmaker Orca the option applies only to the Zig Zag, Cross Zag, and Locked Zag patterns. With any other sparse infill pattern the setting has no effect.
