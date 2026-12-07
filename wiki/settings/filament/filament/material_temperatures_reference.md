# material_temperatures_reference

← [Filament settings overview](../filament_overview.md)

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

Filament temperature is not one number. Snapmaker Orca stores a first-layer nozzle temperature, a steady-state nozzle temperature, a recommended nozzle range, one bed temperature pair per plate type, and optional chamber and idle temperatures. This page explains what each group controls and how the settings interact. The values shipped with the U1 presets are listed on [nozzle_temperature](nozzle_temperature.md#temperature-reference-u1-presets); this page explains the system rather than repeating that table.

## Contents

- [The temperature groups](#the-temperature-groups)
- [Nozzle temperature](#nozzle-temperature)
- [Recommended nozzle range](#recommended-nozzle-range)
- [Bed temperature by plate type](#bed-temperature-by-plate-type)
- [Chamber temperature](#chamber-temperature)
- [Idle and softening temperatures](#idle-and-softening-temperatures)
- [Tuning order and common mistakes](#tuning-order-and-common-mistakes)

## The temperature groups

| What is heated | Keys | Stored in | When it applies |
|---|---|---|---|
| Nozzle, first layer | [`nozzle_temperature_initial_layer`](nozzle_temperature_initial_layer.md) | Filament preset | Layer 1 only |
| Nozzle, other layers | [`nozzle_temperature`](nozzle_temperature.md) | Filament preset | Layer 2 and above |
| Recommended nozzle range | [`nozzle_temperature_range_low`](nozzle_temperature_range_low.md), [`nozzle_temperature_range_high`](nozzle_temperature_range_high.md) | Filament preset | Advisory check, not a target |
| Build plate | One initial-layer key and one other-layer key from the plate table | Filament preset | The plate selected by [`curr_bed_type`](../../process/plate/curr_bed_type.md) |
| Chamber | [`activate_chamber_temp_control`](activate_chamber_temp_control.md), [`chamber_temperature`](chamber_temperature.md) | Filament preset, plus a printer capability switch | The whole print |
| Idle nozzle | [`idle_temperature`](idle_temperature.md) | Filament preset | An unused tool while ooze prevention is active |
| Softening point | [`temperature_vitrification`](temperature_vitrification.md) | Filament preset | Planning a safe bed/chamber limit; U1 purifier mode |

## Nozzle temperature

[`nozzle_temperature_initial_layer`](nozzle_temperature_initial_layer.md) is used for the first layer and [`nozzle_temperature`](nozzle_temperature.md) for every layer after it. Both are integer lists with one entry per filament, and both default to `200 °C`.

A hotter first layer can improve adhesion, but the usual reason for poor adhesion is the plate, the bed temperature or the first-layer height. A large first-layer nozzle step also increases the risk of [elephant foot](../../process/quality/elefant_foot_compensation.md) and can make the bottom of the part look different from the rest. Keep the step small unless the material really needs it.

The recommended starting values for each U1 material family are in the preset table on [nozzle_temperature](nozzle_temperature.md#temperature-reference-u1-presets). Actual best values still depend on brand, colour, pigment and batch, so treat the preset as a starting point and calibrate when a spool behaves differently.

## Recommended nozzle range

[`nozzle_temperature_range_low`](nozzle_temperature_range_low.md) and [`nozzle_temperature_range_high`](nozzle_temperature_range_high.md) describe the temperatures the filament maker considers safe. They do not clamp the nozzle temperature. If [`nozzle_temperature`](nozzle_temperature.md) or [`nozzle_temperature_initial_layer`](nozzle_temperature_initial_layer.md) is set outside the range, Snapmaker Orca shows a warning that the nozzle may block, but the value is kept as entered.

- A range that is too narrow produces warnings for perfectly usable temperatures.
- A range that is too wide removes the warning that would catch a mistyped temperature.
- When no reliable range is known, keep the preset range rather than inventing one.

The range is most useful when it comes from the filament datasheet. Change the actual print temperature on the nozzle keys, not on the range keys.

## Bed temperature by plate type

[`curr_bed_type`](../../process/plate/curr_bed_type.md) is a process setting that selects the plate installed on the printer. Each plate type has its own first-layer and other-layer temperature pair in the filament preset. Only the pair that belongs to the selected plate is used for the print; the other pairs stay stored for when that plate is selected.

| Plate type | First-layer key | Other-layer key |
|---|---|---|
| Cool Plate | [`cool_plate_temp_initial_layer`](cool_plate_temp_initial_layer.md) | [`cool_plate_temp`](cool_plate_temp.md) |
| Engineering Plate | [`eng_plate_temp_initial_layer`](eng_plate_temp_initial_layer.md) | [`eng_plate_temp`](eng_plate_temp.md) |
| High Temp Plate | [`hot_plate_temp_initial_layer`](hot_plate_temp_initial_layer.md) | [`hot_plate_temp`](hot_plate_temp.md) |
| Textured PEI Plate | [`textured_plate_temp_initial_layer`](textured_plate_temp_initial_layer.md) | [`textured_plate_temp`](textured_plate_temp.md) |
| Textured Cool Plate | [`textured_cool_plate_temp_initial_layer`](textured_cool_plate_temp_initial_layer.md) | [`textured_cool_plate_temp`](textured_cool_plate_temp.md) |
| Supertack Plate | [`supertack_plate_temp_initial_layer`](supertack_plate_temp_initial_layer.md) | [`supertack_plate_temp`](supertack_plate_temp.md) |
| Graphic Effect Plate | [`graphic_effect_plate_temp_initial_layer`](graphic_effect_plate_temp_initial_layer.md) | [`graphic_effect_plate_temp`](graphic_effect_plate_temp.md) |

On U1, the plate rows follow the plate names in the selector: High Temp Plate is shown as Smooth PEI Plate, and Supertack Plate is shown as Cool Steel Plate. Without [Support multi bed types](../../printer/basic_information/support_multi_bed_types.md), the filament page shows only the three U1 plates (Smooth PEI, Textured PEI and Graphic Effect); enabling that printer option exposes all seven rows.

Two details matter in practice:

- A value of `0` means the filament does not support printing on that plate. If every filament in the print has `0` for the selected plate, choose a supported plate or give the filament a real temperature before printing.
- With several filaments, the first-layer and other-layer bed temperatures are the maximum across the filaments used in the print. One high-temperature filament therefore raises the bed target for the whole print, even for the other materials.

[`support_multi_bed_types`](../../printer/basic_information/support_multi_bed_types.md) is the printer-side switch that enables the per-plate rows. It also makes the bed type selectable in the process settings. The plate choice belongs to the process; the temperatures belong to each filament.

## Chamber temperature

Chamber heating reduces warping and can improve layer bonding in high-temperature materials. It is controlled by two per-filament keys plus a printer capability:

- [`activate_chamber_temp_control`](activate_chamber_temp_control.md) turns chamber control on for the filament.
- [`chamber_temperature`](chamber_temperature.md) is the target temperature.
- [Support control chamber temperature](../../printer/basic_information/support_chamber_temp_control.md) declares that the machine can handle chamber-heating commands; keep it enabled on a printer with a chamber heater.

When at least one used filament activates control and the target is above `0`, Snapmaker Orca writes a chamber-heating command that waits for the target before the machine start G-code, and switches the heater off at the end of the print. With several filaments, the highest target among the used filaments is applied.

> [!IMPORTANT]
> Low-temperature filaments such as PLA, PETG, TPU and PVA should keep chamber control off. A warm chamber softens the filament in the heat break and can clog the nozzle.

For ABS, ASA, PC and PA, a warm chamber is usually helpful, but it also reduces the efficiency of air filtration for ABS and ASA. The target must stay below the material's softening temperature.

On U1 the shipped filament presets leave chamber control off, so the heater path above is not active by default. The U1 start G-code instead manages the chamber through purifier macros and chooses a cooling mode from the filaments' [`temperature_vitrification`](temperature_vitrification.md): 50 °C or below triggers strong cooling, 70 °C or below triggers weak cooling, and otherwise the chamber is kept warm. This behaviour is described in more detail on [chamber_temperature](chamber_temperature.md).

## Idle and softening temperatures

[`idle_temperature`](idle_temperature.md) is the nozzle temperature for a tool that is not currently printing, used in multi-tool setups while ooze prevention is active. It keeps idle nozzles cool enough to reduce oozing. `0` disables it. It is not a print temperature and does not affect the active nozzle.

[`temperature_vitrification`](temperature_vitrification.md) is the temperature at which the material softens. It is not a target value. It is used as a safe upper limit when planning bed and chamber temperatures, and on U1 it selects the purifier mode described above. When the bed temperature is at or above this value, the key page recommends opening the enclosure so heat can escape and the nozzle does not clog.

## Tuning order and common mistakes

1. Choose the material and the installed plate type first. The plate choice decides which bed temperature pair is in effect.
2. Set the nozzle temperatures, run the temperature calibration, then keep the value inside the recommended range.
3. Set both bed temperatures for the active plate. Use the first-layer value for adhesion and the other-layer value for warp and elephant-foot control. Make sure neither is `0` for a plate you intend to use.
4. Decide on chamber control: off for low-temperature materials, on for high-temperature materials when the printer supports it, with a target below the softening point.
5. If the first layer still fails, change the plate, bed temperature, first-layer height or Z offset before pushing the nozzle far outside its recommended range.
6. Recalibrate after changing material type, brand, colour, nozzle or plate. Plate temperatures are not transferable between plate types.

Common mistakes:

- Using a very hot first layer to compensate for a dirty or unsuitable plate. This hides the cause and adds elephant foot and colour differences.
- Expecting the recommended range to limit the temperature. It only warns; the nozzle key still controls the value.
- Reading `0` on a plate temperature as "unheated plate". It means the filament is not supported on that plate.
- Enabling chamber heating for PLA or PETG, or expecting the chamber heater path on U1 while the purifier macros are in charge.
- Confusing [`idle_temperature`](idle_temperature.md) with the normal print temperature, or [`temperature_vitrification`](temperature_vitrification.md) with a target temperature.
