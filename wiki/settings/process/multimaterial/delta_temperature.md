# delta_temperature

> Location: Process → Multimaterial → Ooze prevention → Temperature variation
> Also in this section: `standby_temperature_delta` (each documented on its own page).

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `delta_temperature`.  
[Type](../../../general_settings/option_type.md#integer-float-percentage): `Integer`.  
[Default](../../../general_settings/option_type.md#default-value): `0`.  
[Unit](../../../general_settings/option_type.md#unit): `∆°C`.  
[Range](../../../general_settings/option_type.md#range): `[-50, 50]`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--delta-temperature=1`.  

Temperature difference to be applied when an extruder is not active. The value is not used when [Idle temperature](../../filament/filament/idle_temperature.md) in the filament settings is set to a non-zero value.
