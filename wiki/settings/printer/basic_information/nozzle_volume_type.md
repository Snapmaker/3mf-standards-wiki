# nozzle_volume_type

> Location: Printer → Basic information → Nozzle N → Flow
> Visibility: not shown in the Printer tab; it is the Flow drop-down of each Nozzle tab in the printer panel of the Prepare page (see below).

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Develop`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `nozzle_volume_type`.  
[Type](../../../general_settings/option_type.md#list-types): `Choice list`.  
[Default](../../../general_settings/option_type.md#default-value): `standard`.  
[Options](../../../general_settings/option_type.md#choice): `standard, high_flow`.  

Records which kind of nozzle is installed on each extruder of the printer. There is one entry per nozzle, in nozzle order, and each entry is `standard` or `high_flow`. The user interface shows the two values as **Standard** and **High Flow**.

It is a project value, not part of the printer preset. Snapmaker Orca remembers the last choice for each printer in its application settings and restores it when the program starts; **New Project** resets every nozzle to Standard. Do not confuse it with [Nozzle volume](nozzle_volume.md), which is the volume inside the nozzle in mm³.

## Where to set it

On the Prepare page, open the **Printer** section of the left panel. The nozzle tabs are called Nozzle for a single nozzle, Left Nozzle and Right Nozzle for two nozzles, and Nozzle 1, Nozzle 2, … for more. Each tab has a **Diameter** and a **Flow** drop-down. **Flow** is this setting.

- **Standard** is always available. **High Flow** is offered, and the drop-down enabled, only when the selected printer preset supports High Flow nozzles.
- **Synchronize nozzle information** in the title row of the printer panel also updates the flow types from what the printer reports.

## What it is used for

The nozzle flow types decide what happens before slicing:

- **No nozzle is set to High Flow**: every filament is sliced with the Standard values and no dialog appears.
- **At least one nozzle is set to High Flow**: the **Custom Filament Grouping** dialog opens before slicing, so that you can assign each filament to a Standard or a High Flow nozzle. The result is stored in [`filament_volume_type`](../../filament/multimaterial/filament_volume_type.md).

The [Flow type reference](../../filament/multimaterial/flow_type_reference.md) explains the whole mechanism.
