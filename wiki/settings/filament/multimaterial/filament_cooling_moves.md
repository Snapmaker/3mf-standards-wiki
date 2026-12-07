# filament_cooling_moves

> Location: Filament → Multimaterial → Tool change parameters with single extruder MM printers → Number of cooling moves

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `filament_cooling_moves`.  
[Type](../../../general_settings/option_type.md#list-types): `Integer list`.  
[Default](../../../general_settings/option_type.md#default-value): `4`.  
[Range](../../../general_settings/option_type.md#range): `≤ 20`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--filament-cooling-moves=1`.  

Filament is cooled by being moved back and forth in the cooling tubes. Specify desired number of these moves.
