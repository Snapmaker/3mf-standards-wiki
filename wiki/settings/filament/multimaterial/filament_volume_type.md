# filament_volume_type

> Location: Filament → Multimaterial → Custom Filament Grouping → Standard Nozzle / High Flow Nozzle
> Visibility: no input field of its own; Snapmaker Orca writes it before slicing (see below).

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Develop`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `filament_volume_type`.  
[Type](../../../general_settings/option_type.md#list-types): `Choice list`.  
[Default](../../../general_settings/option_type.md#default-value): `standard`.  
[Options](../../../general_settings/option_type.md#choice): `standard, high_flow`.  

Records the flow type of each filament: one entry per filament, in filament order, and each entry is `standard` or `high_flow`.

You never type this value. Snapmaker Orca sets it for you before slicing:

- **No nozzle is set to High Flow**: every filament is set to `standard`.
- **At least one nozzle is set to High Flow** (see [`nozzle_volume_type`](../../printer/basic_information/nozzle_volume_type.md)): the **Custom Filament Grouping** dialog opens when you press **Slice**. Drag each filament into the **Standard Nozzle** or the **High Flow Nozzle** group and press **Confirm**. The result is stored here. **Cancel** stores nothing and stops slicing.
    - If every nozzle is High Flow, the dialog starts with all filaments in the High Flow Nozzle group. If the nozzles are mixed, it starts from the current assignment.
    - Only filaments that are used by objects in the scene are listed. An empty scene lists every filament of the project.
    - The dialog warns about filaments that are not recommended for High Flow nozzles and refuses those that cannot be printed with one.

## What it is used for

Filament and process presets can hold separate values for Standard and for High Flow, for example speeds, temperatures, retraction and flow ratio. For each filament, this setting decides which of those values is used. A filament whose preset has no High Flow values keeps its Standard values even when it is assigned to a High Flow nozzle.

The value is saved with the project. The [Flow type reference](flow_type_reference.md) explains the whole mechanism.
