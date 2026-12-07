# setting_overrides_reference

← [Filament settings overview](../filament_overview.md)

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

The **Setting Overrides** page in Filament settings lets an individual filament replace some of the printer's retraction values. Every field on the page has a checkbox in front of it, and the checkbox decides whether the filament stores its own value or follows the printer. This page explains that mechanism and groups the 18 retraction keys that exist in Snapmaker Orca; each key still has its own page with the full description, default and range.

## Contents

- [How the override mechanism works](#how-the-override-mechanism-works)
- [Per-extruder and per-flow values](#per-extruder-and-per-flow-values)
- [Retraction travel controls](#retraction-travel-controls)
- [Z-hop and lift controls](#z-hop-and-lift-controls)
- [Wipe controls](#wipe-controls)
- [Tool-change retractions](#tool-change-retractions)
- [Long retraction when cut (beta)](#long-retraction-when-cut-beta)
- [Ironing overrides are not in this version](#ironing-overrides-are-not-in-this-version)

## How the override mechanism works

The printer's Extruder settings define the retraction behavior used by default. Setting Overrides lets one material deviate from that default without editing the printer profile.

- **Unchecked**: the field is greyed out and shows the printer's current value. No value is stored for the filament — the preset file keeps `nil` — and the printer's value is used at print time.
- **Checked**: the field becomes editable. The value entered here is stored for this filament and used instead of the printer's value.

The checkbox state follows what is stored: a stored value means checked, `nil` means unchecked. Clearing the checkbox removes the stored value again, so the filament goes back to following the printer.

The page currently contains one group, **Retraction**. The keys are one-to-one counterparts of the printer's extruder retraction keys, so the same name without the `filament_` prefix appears on the printer side. The 18 keys fall into these families:

| Family | Keys |
|---|---|
| Retraction move | [`filament_retraction_length`](filament_retraction_length.md), [`filament_retraction_speed`](filament_retraction_speed.md), [`filament_deretraction_speed`](filament_deretraction_speed.md), [`filament_retract_restart_extra`](filament_retract_restart_extra.md) |
| Travel gating | [`filament_retraction_minimum_travel`](filament_retraction_minimum_travel.md), [`filament_retract_when_changing_layer`](filament_retract_when_changing_layer.md) |
| Z-hop and lift | [`filament_z_hop`](filament_z_hop.md), [`filament_z_hop_types`](filament_z_hop_types.md), [`filament_retract_lift_above`](filament_retract_lift_above.md), [`filament_retract_lift_below`](filament_retract_lift_below.md), [`filament_retract_lift_enforce`](filament_retract_lift_enforce.md) |
| Wipe | [`filament_wipe`](filament_wipe.md), [`filament_wipe_distance`](filament_wipe_distance.md), [`filament_retract_before_wipe`](filament_retract_before_wipe.md) |
| Tool change | [`filament_retract_length_toolchange`](filament_retract_length_toolchange.md), [`filament_retract_restart_extra_toolchange`](filament_retract_restart_extra_toolchange.md) |
| Cut on material change (beta) | [`filament_long_retractions_when_cut`](filament_long_retractions_when_cut.md), [`filament_retraction_distances_when_cut`](filament_retraction_distances_when_cut.md) |

## Per-extruder and per-flow values

Every override is stored as a list with one entry per extruder, not as a single number. On a multi-extruder printer each extruder gets its own entry, so the same filament can behave differently depending on the extruder position it is loaded in. The field shows the entry for the extruder currently being edited.

A filament that supports more than one flow type (for example standard and High Flow) keeps a separate value for each flow type. The entry belonging to the flow type selected for the extruder is the one that applies; the other entries stay stored but inactive. Switching the flow type therefore switches the effective override without losing the other value.

## Retraction travel controls

[`filament_retraction_length`](filament_retraction_length.md) is the distance the filament is pulled back at each retraction; the default is 0.8 mm. [`filament_retraction_speed`](filament_retraction_speed.md) sets how fast that pull-back happens (30 mm/s by default), and [`filament_deretraction_speed`](filament_deretraction_speed.md) sets the reload speed; 0 means "use the same speed as retraction". Together they define the shape and duration of the retraction move.

[`filament_retraction_minimum_travel`](filament_retraction_minimum_travel.md) gates the move: no retraction is made unless the travel is longer than this distance (2 mm by default). A larger value means fewer retractions and less wear, but more chance of stringing on medium travel moves. [`filament_retract_when_changing_layer`](filament_retract_when_changing_layer.md) adds a retraction on every layer change even when the travel is short.

[`filament_retract_restart_extra`](filament_retract_restart_extra.md) pushes a small extra amount of filament when extrusion restarts, to compensate for material lost to oozing during the retraction. It is measured in mm and is 0 by default.

## Z-hop and lift controls

[`filament_z_hop`](filament_z_hop.md) lifts the nozzle by the given height during a retraction, so the nozzle clears the printed surface while travelling; 0 disables the lift. [`filament_z_hop_types`](filament_z_hop_types.md) chooses the motion: `Auto Lift`, `Normal Lift`, `Slope Lift` or `Spiral Lift`. A Z-hop only happens when a retraction happens; the travel and layer-change controls above, and the tool-change settings below, decide when that is.

[`filament_retract_lift_above`](filament_retract_lift_above.md) and [`filament_retract_lift_below`](filament_retract_lift_below.md) restrict the lift to an absolute height band: above the lower limit and below the upper limit. A value of 0 means there is no limit on that side. [`filament_retract_lift_enforce`](filament_retract_lift_enforce.md) then selects which surfaces the lift applies to: `All Surfaces`, `Top Only`, `Bottom Only` or `Top and Bottom`.

## Wipe controls

[`filament_wipe`](filament_wipe.md) makes the nozzle travel along the last extrusion path while retracting, wiping leaked material off the nozzle. [`filament_wipe_distance`](filament_wipe_distance.md) is how far it travels during that wipe (1 mm by default). [`filament_retract_before_wipe`](filament_retract_before_wipe.md) splits the retraction: the percentage given is completed before the wipe starts, and the rest is done during the wipe; 100% means the whole retraction happens first. The two distance settings only matter when wipe is on.

## Tool-change retractions

A tool change is a special retraction. [`filament_retract_length_toolchange`](filament_retract_length_toolchange.md) is the pull-back distance used for that retraction instead of the regular retraction length; the default is 10 mm, and the distance is measured on the raw filament before it enters the extruder. [`filament_retract_restart_extra_toolchange`](filament_retract_restart_extra_toolchange.md) is the extra amount pushed when the new filament starts extruding after the change, to compensate for material lost during the swap.

## Long retraction when cut (beta)

[`filament_long_retractions_when_cut`](filament_long_retractions_when_cut.md) is an experimental option that retracts the filament over a longer distance and cuts it during a material change, greatly reducing the purge needed. The trade-off is a higher risk of nozzle clogs and other printing problems. It is only effective when the printer's long-retraction-on-cut setting is set to let the filament decide; otherwise the checkbox is greyed out.

[`filament_retraction_distances_when_cut`](filament_retraction_distances_when_cut.md) is the retraction distance used before the cut; the default is 18 mm and the range is 10-18 mm. It only takes effect when the printer allows the filament to decide and this filament's long retraction is enabled.

## Ironing overrides are not in this version

> [!NOTE]
> **No ironing override group in Snapmaker Orca**
> The Filament → Setting Overrides page contains only the Retraction group. There is no ironing override group and no ironing override keys in this version, so none are documented here. Ironing is configured in Process settings instead — see [`ironing_flow`](../../process/quality/ironing_flow.md) and [`ironing_spacing`](../../process/quality/ironing_spacing.md).
