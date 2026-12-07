# nozzle_temperature_range_high

> Location: Filament → Filament → Basic information → Max

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Simple`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `nozzle_temperature_range_high`.  
[Type](../../../general_settings/option_type.md#list-types): `Integer list`.  
[Default](../../../general_settings/option_type.md#default-value): `240`.  
[Unit](../../../general_settings/option_type.md#unit): `℃`.  
[Range](../../../general_settings/option_type.md#range): `≥ 0`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--nozzle-temperature-range-high=1`.  

Maximum nozzle temperature allowed for this filament. Together with [nozzle_temperature_range_low](nozzle_temperature_range_low.md) it defines the allowed nozzle temperature range for the filament preset.
