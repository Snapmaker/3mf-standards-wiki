# enable_change_pressure_when_wiping

> Location: Printer → Multimaterial → Wipe tower → Enable change pressure advance when wiping

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `enable_change_pressure_when_wiping`.  
[Type](../../../general_settings/option_type.md#boolean): `Boolean`.  
[Default](../../../general_settings/option_type.md#default-value): `true`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--enable-change-pressure-when-wiping=1`.  

This option is intended to control whether pressure advance is changed while the nozzle wipes on the wipe tower. According to its description, switching it off should leave the pressure advance value unchanged.

In the current Snapmaker Orca version, the option is defined, saved in the printer preset, and shown in the interface, but the slicing and G-code generation code does not read its value. Its only observable effect is in the interface: switching it off disables the [Pressure advance value when ramming](ramming_pressure_advance_value.md) field. It does not change the generated G-code.

Pressure advance during a wipe-tower tool change is currently handled independently of this option: when the outgoing filament is rammed, Snapmaker Orca temporarily disables pressure advance (on Klipper printers it emits `SET_PRESSURE_ADVANCE ADVANCE=0`), and after the tool change it restores the configured pressure advance of the new filament when pressure advance is enabled for that filament.

> [!NOTE]
> Changing this option has no effect on slicing in the current version.
