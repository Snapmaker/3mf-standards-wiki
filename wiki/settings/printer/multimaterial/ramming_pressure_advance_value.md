# ramming_pressure_advance_value

> Location: Printer → Multimaterial → Wipe tower → Pressure advance value when ramming

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `ramming_pressure_advance_value`.  
[Type](../../../general_settings/option_type.md#integer-float-percentage): `Float`.  
[Default](../../../general_settings/option_type.md#default-value): `0.0`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--ramming-pressure-advance-value=1`.  

This option sets the pressure advance value that should be used while the outgoing filament is rammed on the wipe tower. The value is a pressure advance value, not a length or a percentage; `0` would mean pressure advance is effectively off during ramming.

In the current Snapmaker Orca version, the option is defined, saved in the printer preset, and shown in the interface, but the slicing and G-code generation code does not read its value. Changing it does not change the generated G-code.

The actual behavior during ramming is fixed: pressure advance is temporarily disabled (on Klipper printers Snapmaker Orca emits `SET_PRESSURE_ADVANCE ADVANCE=0`) and is restored to the new filament's configured value after the tool change, when pressure advance is enabled for that filament. Switching [Enable change pressure advance when wiping](enable_change_pressure_when_wiping.md) off disables this field in the interface.

> [!NOTE]
> The built-in Snapmaker U1 printer profiles set this field to `0.02`, but because the value is not used by the current slicing code, it does not affect slicing or the generated G-code. The `[Default]` value above is the generic default used when a printer profile does not set the option.
