# flow_type_reference

← [Filament settings overview](../filament_overview.md)

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

Snapmaker Orca can keep two sets of values in one preset: one for a **Standard** nozzle and one for a **High Flow** nozzle. This page explains what a flow type is, which three settings hold the flow-type choices, and what happens when you slice. Each setting has its own page.

## Contents

- [Flow types and per-flow values](#flow-types-and-per-flow-values)
- [The three settings](#the-three-settings)
- [Where each setting is changed](#where-each-setting-is-changed)
- [What happens when you slice](#what-happens-when-you-slice)
- [What is not available in this version](#what-is-not-available-in-this-version)

## Flow types and per-flow values

A flow type is either `standard` or `high_flow`. A preset that supports both says so, and the settings that depend on the flow type then hold one value per flow type, in that order: the first value belongs to Standard, the second to High Flow. Examples:

- **Filament presets**: flow ratio, Pressure Advance, print temperatures, maximum volumetric speed, part cooling fan settings, retraction and Z-hop, tool-change and ramming values.
- **Process presets**: the speed, acceleration and jerk settings.

In the Filament tab (Filament, Cooling, Setting Overrides and Multimaterial pages) and on the Speed page of the Process tab, a **[Standard flow] / [High flow]** switch then appears at the top of the page, and the fields show the values of the selected flow type. Printer presets have no per-flow settings in Snapmaker Orca 2.4.x. The [Setting overrides reference](../setting_overrides/setting_overrides_reference.md#per-extruder-and-per-flow-values) shows the effect on one family of settings.

## The three settings

All three are project values: they are saved with the project and are not part of any preset.

| Setting | One entry per | Changed by |
|---|---|---|
| [`nozzle_volume_type`](../../printer/basic_information/nozzle_volume_type.md) | nozzle | the **Flow** drop-down of each Nozzle tab in the printer panel |
| [`filament_volume_type`](filament_volume_type.md) | filament | the **Custom Filament Grouping** dialog, or automatically before slicing |
| [`filament_grouping_mode`](filament_grouping_mode.md) | whole project | nothing in Snapmaker Orca 2.4.x; stays `standard` |

They are independent: changing one never rewrites another.

## Where each setting is changed

- **Nozzle flow type**: on the Prepare page, open the **Printer** section of the left panel. Each Nozzle tab has a **Diameter** and a **Flow** drop-down. **Flow** offers **Standard** and **High Flow** only when the selected printer preset supports High Flow nozzles; otherwise it is disabled and shows Standard. Among the machine presets bundled with Snapmaker Orca 2.4.x, only Snapmaker U1 (0.4 nozzle) declares High Flow support.
- **Filament flow type**: there is no field for it. It follows from the nozzle flow types, as described below.
- **Grouping mode**: no control exists in this version.

## What happens when you slice

Snapmaker Orca fixes the flow type of every filament before it starts slicing:

- **No nozzle is set to High Flow**: nothing asks you anything. Every filament is set to `standard`.
- **At least one nozzle is set to High Flow**: the **Custom Filament Grouping** dialog opens when you press **Slice**. It also opens when you switch to the Preview page, and when you select a sliced plate after a nozzle's flow type was changed. Drag the filament chips between the **Standard Nozzle** and the **High Flow Nozzle** group, or use the swap button between the two groups, and press **Confirm**. **Cancel** stops without slicing.
    - If every nozzle is High Flow, the dialog starts with all filaments in the High Flow Nozzle group. If the nozzles are mixed, it starts from the current assignment.
    - Only filaments that are used by objects in the scene are listed. An empty scene lists every filament of the project.
    - The dialog warns about filaments that are not recommended for High Flow nozzles, such as carbon- or glass-fibre filled materials. It refuses to confirm a filament that cannot be printed with a High Flow nozzle at all.

During slicing, each filament reads the values of its own flow type from its filament preset and from the process preset. A filament whose preset has no High Flow values keeps its Standard values even when it is assigned to a High Flow nozzle.

## What is not available in this version

The small **Standard Mode / Custom Mode** pop-up that [`filament_grouping_mode`](filament_grouping_mode.md) belongs to is not shown next to the Slice button, and nothing else writes that setting. It always stays `standard` and has no effect on slicing.
