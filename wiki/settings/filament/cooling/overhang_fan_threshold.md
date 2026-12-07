# overhang_fan_threshold

> Location: Filament → Cooling → Part cooling fan → Overhang cooling activation threshold
> Visibility (preliminary, pending review): Shown after enable_overhang_bridge_fan is enabled

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `overhang_fan_threshold`.  
[Type](../../../general_settings/option_type.md#list-types): `Choice list`.  
[Default](../../../general_settings/option_type.md#default-value): `95%`.  
[Options](../../../general_settings/option_type.md#choice): `0%, 10%, 25%, 50%, 75%, 95%`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--overhang-fan-threshold=0%`.  

When the overhang exceeds this specified threshold, force the cooling fan to run at the 'Overhang Fan Speed' set below. This threshold is expressed as a percentage, indicating the portion of each line's width that is unsupported by the layer beneath it. Setting this value to 0% forces the cooling fan to run for all outer walls, regardless of the overhang degree.
