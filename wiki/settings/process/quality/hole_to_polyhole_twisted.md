# hole_to_polyhole_twisted

> Location: Process → Quality → Precision → Polyholes
> Also in this section: `hole_to_polyhole`, `hole_to_polyhole_threshold` (each documented on its own page).

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `hole_to_polyhole_twisted`.  
[Type](../../../general_settings/option_type.md#boolean): `Boolean`.  
[Default](../../../general_settings/option_type.md#default-value): `true`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--hole-to-polyhole-twisted=1`.  

A polyhole replaces a round hole with a polygon so the slicer emits straight segments that print more reliably; see [Convert holes to polyholes](hole_to_polyhole.md) for the conversion itself. This option controls how the polygon is oriented from layer to layer.

When enabled, the polyhole is twisted: every layer uses a slightly rotated copy of the polygon, so its corners do not line up vertically from one layer to the next. Five orientations are used, spaced one-fifth of the corner angle apart, and the sequence repeats every five layers.

When disabled, every layer prints the same polygon in the same orientation, so the corners form continuous vertical lines over the full height of the hole.

> [!NOTE]
> The twist only applies when [Convert holes to polyholes](hole_to_polyhole.md) is enabled; with the conversion switched off, holes are printed as modeled and this option has no effect.
