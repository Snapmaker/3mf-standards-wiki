# infill_wall_overlap

> Location: Process → Strength → Infill → Infill Wall Overlap

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `infill_wall_overlap`.  
[Type](../../../general_settings/option_type.md#integer-float-percentage): `Percentage`.  
[Default](../../../general_settings/option_type.md#default-value): `15`.  
[Unit](../../../general_settings/option_type.md#unit): `%`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--infill-wall-overlap=20%`.  

Infill area is enlarged slightly to overlap with wall for better bonding. The percentage value is approximately relative to the inner wall line width. More precisely, it is relative to half the inner wall line spacing plus half the internal solid infill line spacing with the [Classic](../../process/quality/wall_generator.md) wall generator, and to the inner wall line spacing with [Arachne](../../process/quality/initial_layer_min_bead_width.md) (the outer wall line spacing in both cases where only one wall is printed). Set this value to ~10-15% to minimize potential over-extrusion and accumulation of material resulting in rough surfaces.

- **Infill Wall Overlap Off**

![InfillWallOverlapOff](../../../images/fill/InfillWallOverlapOff.svg)

- **Infill Wall Overlap On**

![InfillWallOverlapOn](../../../images/fill/InfillWallOverlapOn.svg)
