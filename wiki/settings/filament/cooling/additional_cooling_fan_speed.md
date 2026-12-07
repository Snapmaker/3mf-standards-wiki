# additional_cooling_fan_speed

> Location: Filament → Cooling → Auxiliary part cooling fan → Auxiliary part cooling fan
> Visibility (preliminary, pending review): Shown only when the printer has an auxiliary fan enabled

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Simple`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `additional_cooling_fan_speed`.  
[Type](../../../general_settings/option_type.md#list-types): `Integer list`.  
[Default](../../../general_settings/option_type.md#default-value): `0`.  
[Unit](../../../general_settings/option_type.md#unit): `%`.  
[Range](../../../general_settings/option_type.md#range): `[0, 100]`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--additional-cooling-fan-speed=1`.  

Set the speed for the auxiliary part-cooling fan if your printer provides one (see [auxiliary part-cooling fan](../../printer/basic_information/auxiliary_fan.md)). The auxiliary fan runs during printing but is disabled for the initial layers defined by [No cooling for the first](close_fan_the_first_x_layers.md).

G-code command: `M106 P2 S(0-255)`
