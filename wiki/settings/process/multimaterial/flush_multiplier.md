# flush_multiplier

> Location: Process → Multimaterial → Flushing volumes → Multiplier
> Also in this section: `flush_volumes_matrix` (each documented on its own page).
> Visibility: not shown in the Process tab; it is the Multiplier field of the Flushing volumes dialog (see below).

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Simple`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `flush_multiplier`.  
[Type](../../../general_settings/option_type.md#integer-float-percentage): `Float`.  
[Default](../../../general_settings/option_type.md#default-value): `0.3`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--flush-multiplier=1`.  

Scales the whole flushing table. When the printer switches from one filament to another, the amount flushed is the value stored in [`flush_volumes_matrix`](flush_volumes_matrix.md) for that pair, multiplied by this number.

- **Below 1**: less flushing. Saves filament and time, but makes colour bleeding more likely.
- **1**: the table values are used as they are.
- **Above 1**: more flushing. Gives cleaner colour changes, but more waste and a larger prime tower.

The multiplier belongs to the project, not to a preset. It is saved with the project, and Snapmaker Orca also remembers the last value in its application settings and uses it again for the next project.

## Where to set it

1. On the Prepare page, press **Flushing volumes** in the title row of the filament panel. The button appears only when the plate uses more than one filament.
2. Find **Multiplier** under the from/to table and enter a value from 0 to 3.
3. Press **OK**. **Cancel** discards your changes.

The numbers shown in the table already include the multiplier. Changing the multiplier rescales every cell on screen, so set the multiplier first and fine-tune single cells afterwards.

> [!NOTE]
> Keep the multiplier above 0. Pressing **OK** with a multiplier of 0 stores every cell of the table as 0, and raising the multiplier afterwards does not bring the old values back. Use **Re-calculate** or enter the values again to rebuild the table.

The table and this multiplier drive the prime tower only when the printer is set up as [single extruder multi-material](../../printer/multimaterial/single_extruder_multi_material.md) with [Purge in prime tower](../../printer/multimaterial/purge_in_prime_tower.md) enabled. Otherwise the tower purges the larger of the fixed [Prime volume](prime_volume.md) and the filament's [minimal purge on the wipe tower](../../filament/multimaterial/filament_minimal_purge_on_wipe_tower.md). The [Flushing reference](flushing_reference.md) explains how the pieces fit together.
