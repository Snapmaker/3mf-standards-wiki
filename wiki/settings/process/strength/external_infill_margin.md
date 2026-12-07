# external_infill_margin

> Location: Process → Strength → Infill → Anchor solid infill by X mm

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `external_infill_margin`.  
[Type](../../../general_settings/option_type.md#integer-float-percentage): `Float or Percentage`.  
[Default](../../../general_settings/option_type.md#default-value): `(empty)`.  
[Unit](../../../general_settings/option_type.md#unit): `mm or %`.  
[Range](../../../general_settings/option_type.md#range): `≥ 0`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--external-infill-margin=1`.  

Grows the top, bottom and internal solid infill areas outward by the given margin, so that solid infill reaches into the neighboring sparse infill. This anchors solid infill into the sparse infill and supports the walls printed above the edge of a solid area.

The value can be a length in millimeters or a percentage. A percentage is derived from the combined width of the walls (perimeters), so the effective margin grows with the wall count and their line width. It is not a percentage of [`line_width`](../quality/line_width.md) or of the sparse infill line width.

An empty value (or `0`) does not switch the feature off: top and bottom surfaces fall back to a built-in margin derived from the wall width, while internal solid infill receives no extra growth. Enter an explicit value to set the margin yourself.

Snapmaker Orca does not publish a recommended value for this setting. Check the result in Preview: the Top surface, Bottom surface and Internal solid infill line types show how far solid infill extends into the surrounding sparse infill. A margin that is too small leaves the solid infill weakly anchored; a margin that is too large converts much of the surrounding sparse infill into solid infill and adds print time and material use.

> [!NOTE]
> Do not confuse this with [`infill_anchor`](infill_anchor.md) and [`infill_anchor_max`](infill_anchor_max.md). Those settings control how far an individual sparse infill line may run into the inner wall; this setting enlarges the solid infill areas themselves. The settings are independent.
>
> In custom G-code, the `{external_infill_margin}` placeholder uses the same combined perimeter-width basis as slicing, so a percentage has the same meaning in both places.
