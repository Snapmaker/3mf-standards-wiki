# default_junction_deviation

> Location: Process → Speed → Jerk(XY) → Junction Deviation
> Visibility (preliminary, pending review): Shown only on Marlin-class firmware (Jerk limitation group)

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `default_junction_deviation`.  
[Type](../../../general_settings/option_type.md#list-types): `Float list`.  
[Default](../../../general_settings/option_type.md#default-value): `0`.  
[Unit](../../../general_settings/option_type.md#unit): `mm`.  
[Range](../../../general_settings/option_type.md#range): `≥ 0`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--default-junction-deviation=1`.  

Alternative to Jerk, Junction Deviation is the default method for controlling cornering speed in Marlin 2 printers.  
Instead of setting a cornering speed for each line type, it calculates the cornering speed from [each line's acceleration](../../process/speed/default_acceleration.md) and the corner angle. A Junction Deviation equivalent to a given jerk value can be estimated with the formula:

$$
JD = 0.4 \cdot \frac{\text{Jerk}^2}{\text{Accel.}}
$$

Higher values result in faster and more aggressive cornering speeds, while lower values produce smoother, more controlled cornering.

> [!NOTE]
> Classic Jerk can still be used in Marlin 2, but it is deprecated in favor of Junction Deviation.  
> If your printer uses Classic Jerk, set [Maximum Junction Deviation](../../printer/motion_ability/machine_max_junction_deviation.md) to `0` in the printer settings to enable the Jerk settings.

This value is limited by [Printer settings > Motion ability > Maximum Junction Deviation](../../printer/motion_ability/machine_max_junction_deviation.md).
