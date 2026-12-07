# accel_to_decel_factor

> Location: Process → Speed → Acceleration → Accel to decel
> Visibility (preliminary, pending review): Shown only with Klipper firmware

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `accel_to_decel_factor`.  
[Type](../../../general_settings/option_type.md#integer-float-percentage): `Percentage`.  
[Default](../../../general_settings/option_type.md#default-value): `50`.  
[Unit](../../../general_settings/option_type.md#unit): `%`.  
[Range](../../../general_settings/option_type.md#range): `[1, 100]`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--accel-to-decel-factor=20%`.  

Percentage of the acceleration that Klipper's `max_accel_to_decel` is set to, from 1% to 100% (default 50%).  
For example, at 5000 mm/s² and 50%, Orca sends `SET_VELOCITY_LIMIT ACCEL=5000 ACCEL_TO_DECEL=2500`.  
It can only be edited when [Enable accel to decel](accel_to_decel_enable.md) is checked.
