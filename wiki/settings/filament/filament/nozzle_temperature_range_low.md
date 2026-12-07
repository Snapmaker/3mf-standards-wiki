# nozzle_temperature_range_low

> Location: Filament → Filament → Basic information → Min

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Simple`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `nozzle_temperature_range_low`.  
[Type](../../../general_settings/option_type.md#list-types): `Integer list`.  
[Default](../../../general_settings/option_type.md#default-value): `190`.  
[Unit](../../../general_settings/option_type.md#unit): `℃`.  
[Range](../../../general_settings/option_type.md#range): `≥ 0`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--nozzle-temperature-range-low=1`.  

Minimum nozzle temperature allowed for this filament. Together with [nozzle_temperature_range_high](nozzle_temperature_range_high.md) it defines the allowed nozzle temperature range for the filament preset.
