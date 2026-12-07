# pressure_advance

> Location: Filament → Filament → Flow ratio and Pressure Advance → Pressure Advance
> Visibility (preliminary, pending review): Shown after Enable pressure advance is checked
> Also in this section: `enable_pressure_advance` (each documented on its own page).

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `pressure_advance`.  
[Type](../../../general_settings/option_type.md): Float list.  
[Default](../../../general_settings/option_type.md#default-value): `0.02`.  
[Range](../../../general_settings/option_type.md#range): `≤ 2`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--pressure-advance=1`.  

Pressure advance [Klipper](https://www.klipper3d.org/Pressure_Advance.html) and [RepRap](https://docs.duet3d.com/User_manual/Tuning/Pressure_advance) AKA [Linear advance (Marlin)](https://marlinfw.org/docs/features/lin_advance.html) is a feature that compensates for the lag in filament pressure within the nozzle during acceleration and deceleration. It helps improve print quality by reducing issues like blobs, oozing, and inconsistent extrusion, especially at corners or during fast movements.

> [!NOTE]
> Auto calibration result will be overwritten once enabled

> [!TIP]
> Check the Pressure Advance Calibration guide.
