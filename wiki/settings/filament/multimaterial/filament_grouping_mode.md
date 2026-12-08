# filament_grouping_mode

> Location: Filament → Multimaterial → Slice button pop-up → —
> Visibility: not shown in the user interface; no control writes this key in Snapmaker Orca 2.4.x (see below).

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Develop`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `filament_grouping_mode`.  
[Type](../../../general_settings/option_type.md#text): `Text`.  
[Default](../../../general_settings/option_type.md#default-value): `standard`.  

Chooses how filaments are grouped when the nozzles of the printer mix flow types. The value is a single word:

- `standard` (default): every filament is sliced with the Standard values, whatever the nozzles are set to.
- `custom`: the per-filament assignment of the **Custom Filament Grouping** dialog ([`filament_volume_type`](filament_volume_type.md)) is used.

Any other value is read as `standard`. The setting belongs to the project and is not available on the command line.

> [!NOTE]
> Snapmaker Orca 2.4.x has no control for this setting. The small Standard Mode / Custom Mode pop-up it belongs to is not shown next to the Slice button, nothing else writes the value, and the slicer does not read it. It always stays `standard` and has no effect in this version.

See the [Flow type reference](flow_type_reference.md) for how the flow-type settings work together.
