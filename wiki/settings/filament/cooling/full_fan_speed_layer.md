# full_fan_speed_layer

> Location: Filament → Cooling → Cooling for specific layer → Full fan speed at layer

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `full_fan_speed_layer`.  
[Type](../../../general_settings/option_type.md#list-types): `Integer list`.  
[Default](../../../general_settings/option_type.md#default-value): `0`.  
[Unit](../../../general_settings/option_type.md#unit): `layer`.  
[Range](../../../general_settings/option_type.md#range): `[0, 1000]`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--full-fan-speed-layer=1`.  

Fan speed is increased linearly from 0% starting at the layer specified by [close_fan_the_first_x_layers](close_fan_the_first_x_layers.md) up to the maximum part-cooling speed at this specified layer.  
If this layer is less than or equal to [close_fan_the_first_x_layers](close_fan_the_first_x_layers.md), it is ignored and the fan will reach the maximum allowed speed on the layer immediately after [close_fan_the_first_x_layers](close_fan_the_first_x_layers.md) (i.e. at layer [close_fan_the_first_x_layers](close_fan_the_first_x_layers.md) + 1).  
Set this option to `0` to disable the automatic ramp.
