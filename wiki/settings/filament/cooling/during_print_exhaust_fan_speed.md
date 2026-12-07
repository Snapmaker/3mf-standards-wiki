# during_print_exhaust_fan_speed

> Location: Filament → Cooling → Exhaust fan → During print

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Simple`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `during_print_exhaust_fan_speed`.  
[Type](../../../general_settings/option_type.md): Integer list.  
[Default](../../../general_settings/option_type.md#default-value): `60`.  
[Unit](../../../general_settings/option_type.md#unit): `%`.  
[Range](../../../general_settings/option_type.md#range): `[0, 100]`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--during-print-exhaust-fan-speed=1`.  

Speed of exhaust fan during printing. This speed will override the speed in filament custom G-code.
