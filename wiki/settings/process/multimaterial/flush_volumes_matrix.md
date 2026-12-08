# flush_volumes_matrix

> Location: Process → Multimaterial → Flushing volumes → Flushing volume (mm³) for each filament pair
> Also in this section: `flush_multiplier` (each documented on its own page).
> Visibility: not shown in the Process tab; it is the from/to table of the Flushing volumes dialog (see below).

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Simple`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `flush_volumes_matrix`.  
[Type](../../../general_settings/option_type.md#list-types): `Float list`.  
[Default](../../../general_settings/option_type.md#default-value): `0, 280, 280, 280, 280, 0, 280, 280, 280, 280, 0, 280, 280, 280, 280, 0`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--flush-volumes-matrix=1`.  

The flushing table for multi-material prints: one volume in mm³ for every ordered pair of filaments. When the printer switches from filament A to filament B, the value in row A, column B is flushed before B continues to print the model. The amount actually used is that value multiplied by the [`flush_multiplier`](flush_multiplier.md).

- The table is stored as one flat list, read row by row. With n filaments it holds n × n values. The built-in default is written for four filaments, with 280 mm³ for every change.
- The diagonal is always 0, because no flushing is needed when a filament follows itself.
- Snapmaker Orca also uses the table to choose the filament order on a layer: when several filaments are due on the same layer, it takes the one that needs the least flushing from the current filament. Soluble filaments are not picked this way.

## Where to edit it

1. On the Prepare page, press **Flushing volumes** in the title row of the filament panel. The button appears only when the plate uses more than one filament.
2. Edit the cells of the from/to table. Each cell is a whole number in mm³. Cells below the suggested minimum or above 800 mm³ are shown in red.
3. Press **OK**. **Cancel** discards your changes.

**Re-calculate** estimates every cell from the filament colours, so a high-contrast pair gets more volume than a similar pair. Snapmaker Orca also runs this estimate by itself when a filament's colour or filament preset changes; both automatic updates can be switched off in Preferences.

## Good to know

- Snapmaker Orca 2.4.x always opens the dialog with the from/to table. The page with one unload and one load volume per filament ([`flush_volumes_vector`](flush_volumes_vector.md)) is not available in this version.
- The table is saved with the project and is also remembered per printer in the application settings. Opening a project restores the table stored in that project.
- When a filament is added to the project, the new row and column are filled from the unload and load volumes of the two filaments involved.
- The table stores the values before the multiplier is applied. The dialog shows them already multiplied.

The table drives the prime tower only when the printer is set up as [single extruder multi-material](../../printer/multimaterial/single_extruder_multi_material.md) with [Purge in prime tower](../../printer/multimaterial/purge_in_prime_tower.md) enabled. Otherwise the tower purges the larger of the fixed [Prime volume](prime_volume.md) and the filament's [minimal purge on the wipe tower](../../filament/multimaterial/filament_minimal_purge_on_wipe_tower.md). The [Flushing reference](flushing_reference.md) explains how the pieces fit together.
