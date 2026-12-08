# flush_volumes_vector

> Location: Process → Multimaterial → Flushing volumes → —
> Visibility: not shown in the user interface; only stored with the project (see below).

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Simple`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `flush_volumes_vector`.  
[Type](../../../general_settings/option_type.md#list-types): `Float list`.  
[Default](../../../general_settings/option_type.md#default-value): `140, 140, 140, 140, 140, 140, 140, 140`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--flush-volumes-vector=1`.  

Two volumes in mm³ for each filament: how much is flushed when that filament is unloaded, and how much when it is loaded. With n filaments the list holds 2 × n values in the order unload 1, load 1, unload 2, load 2, and so on. The built-in default is 140 mm³ for every entry.

The list is only a starting aid for the flushing table ([`flush_volumes_matrix`](flush_volumes_matrix.md)):

- When a filament is added to a project, each new cell of the table is filled with the unload volume of the filament that is left plus the load volume of the filament that is picked up.
- The list grows and shrinks with the number of filaments. New entries copy the values of the first filament.
- The project file stores the list together with the table.

## Not editable in this version

The Flushing volumes dialog contains a page with one **unloaded** and one **loaded** value per filament that fills the table with their sum. Snapmaker Orca 2.4.x opens the dialog directly with the from/to table and offers no way to show that page, so these values cannot be viewed or changed in the user interface. They can only be read or changed through the project file or the command line.

In practice there is no need to. Change the table itself, or the [`flush_multiplier`](flush_multiplier.md), and leave this list alone. The [Flushing reference](flushing_reference.md) explains how the pieces fit together.
