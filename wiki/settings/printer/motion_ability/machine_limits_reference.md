# machine_limits_reference

← [Printer settings overview](../printer_overview.md)

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

The **Motion ability** page of a printer preset describes the motion envelope of the machine: how fast each axis may move, how hard it may accelerate, and how sharply it may take a corner without losing steps, grinding the extruder or shaking the frame. Process settings decide what a particular print asks for; the Motion ability values are the ceiling that those requests cannot exceed.

The envelope belongs to the hardware, not to a model or a filament, so it is stored in the printer preset. Every print made with that printer inherits it, while the same process and filament presets stay reusable on other printers.

## Contents

- [What this group is for](#what-this-group-is-for)
- [How the limits are used](#how-the-limits-are-used)
- [Emit limits to G-code](#emit-limits-to-g-code)
- [Speed limits](#speed-limits)
- [Acceleration limits](#acceleration-limits)
- [Jerk and junction deviation](#jerk-and-junction-deviation)
- [Resonance avoidance](#resonance-avoidance)
- [Setting and verifying the limits](#setting-and-verifying-the-limits)
- [Practical notes](#practical-notes)

## What this group is for

The page answers four questions for the printer:

- How fast may each axis move? The four [speed limitations](#speed-limits).
- How hard may each axis and each move type accelerate? The seven [acceleration limitations](#acceleration-limits).
- How sharply may the machine take a corner? The four [jerk limitations](#jerk-and-junction-deviation) and [maximum junction deviation](#jerk-and-junction-deviation).
- May Snapmaker Orca slow outer walls to keep the machine out of a resonating speed range? The [resonance avoidance](#resonance-avoidance) keys.

It also holds the switch that decides whether the envelope is written into the G-code file: [`emit_machine_limits_to_gcode`](emit_machine_limits_to_gcode.md).

The group is available for Marlin Legacy, Marlin 2, Klipper and RepRapFirmware printers. Values are stored per axis; a printer preset commonly holds different values from the software defaults listed on this page.

## How the limits are used

Machine limits and process values work as two layers:

- A process setting expresses what the print would like to do: [`default_acceleration`](../../process/speed/default_acceleration.md), [`travel_acceleration`](../../process/speed/travel_acceleration.md), [`default_jerk`](../../process/speed/default_jerk.md), [`travel_jerk`](../../process/speed/travel_jerk.md), or a feature speed such as [`outer_wall_speed`](../../process/speed/outer_wall_speed.md).
- A machine limit expresses what the printer can do safely. When a process request exceeds it, the request is reduced before the move is written, and the reduced value also feeds the print-time estimate.

The reduction is silent: nothing warns you that a process value was cut down. Raise the process value further and the output simply stays at the machine limit. The normal workflow is therefore to keep process values at or below the machine limits and to change the machine limits only when the hardware itself changes.

Speed is special in one detail. X, Y and E feedrates are not rewritten inside Snapmaker Orca; when emission is on, the limits are sent to the firmware as part of the envelope, and the firmware refuses to move an axis faster than its limit. Z is the exception: Snapmaker Orca also keeps every Z move within the Z speed limit while generating the file, including the vertical component of a diagonal travel move.

Each limit is stored as a list. When the printer preset declares silent-mode support, the page shows two columns, **Normal** and **Silent**, and the list holds one value for each. The Normal value is the one used in the generated G-code; the Silent value is used only by the silent-mode time estimate.

## Emit limits to G-code

[`emit_machine_limits_to_gcode`](emit_machine_limits_to_gcode.md) is the switch for the envelope block. It is on by default.

When it is on, the beginning of the G-code carries the machine envelope: M201 for per-axis acceleration, M203 for per-axis feedrate, M204 for print, retract and travel acceleration, and M205 for jerk or junction deviation. RepRapFirmware receives the equivalent commands in its own units (mm/min), converted automatically.

The envelope is emitted for Marlin Legacy, Marlin 2 and RepRapFirmware only. For Klipper the option is ignored: Klipper takes its velocity ceiling from its own printer configuration.

> [!NOTE]
> Turning emission off does not disable the limits inside Snapmaker Orca. Acceleration and cornering requests are still clamped to the machine values, and the time estimate still uses them. Only the M201/M203/M204/M205 block disappears from the file, so the firmware keeps whatever limits were already stored on the printer.

## Speed limits

Four keys set the maximum feedrate of the X, Y, Z and extruder axes.

| Setting | Axis | Unit | Software default |
|---|---|---|---|
| [`machine_max_speed_x`](machine_max_speed_x.md) | X | mm/s | `500, 200` |
| [`machine_max_speed_y`](machine_max_speed_y.md) | Y | mm/s | `500, 200` |
| [`machine_max_speed_z`](machine_max_speed_z.md) | Z | mm/s | `12, 12` |
| [`machine_max_speed_e`](machine_max_speed_e.md) | E | mm/s | `120, 120` |

X and Y move the tool horizontally, Z vertically, and E drives the extruder motor. On Marlin-class and RepRapFirmware printers the values are written as M203 and the firmware enforces them, so they cap every process speed: [`outer_wall_speed`](../../process/speed/outer_wall_speed.md), [`sparse_infill_speed`](../../process/speed/sparse_infill_speed.md), [`travel_speed`](../../process/speed/travel_speed.md) and the other feature speeds. Move generation itself keeps only Z inside its limit, on every flavor. Klipper ignores the emission; its own printer configuration owns the velocity ceiling.

The Z limit is deliberately much lower than X and Y: the bed or the gantry should not be thrown up and down at printing speeds.

## Acceleration limits

Seven keys cover two different ideas: a per-axis hardware ceiling and a per-move-type value.

Per-axis ceiling, written as M201:

| Setting | Axis | Unit | Software default |
|---|---|---|---|
| [`machine_max_acceleration_x`](machine_max_acceleration_x.md) | X | mm/s² | `1000, 1000` |
| [`machine_max_acceleration_y`](machine_max_acceleration_y.md) | Y | mm/s² | `1000, 1000` |
| [`machine_max_acceleration_z`](machine_max_acceleration_z.md) | Z | mm/s² | `500, 200` |
| [`machine_max_acceleration_e`](machine_max_acceleration_e.md) | E | mm/s² | `5000, 5000` |

Per move type, written as M204:

| Setting | Move type | Unit | Software default |
|---|---|---|---|
| [`machine_max_acceleration_extruding`](machine_max_acceleration_extruding.md) | Printing moves | mm/s² | `1500, 1250` |
| [`machine_max_acceleration_retracting`](machine_max_acceleration_retracting.md) | Retract and deretract moves | mm/s² | `1500, 1250` |
| [`machine_max_acceleration_travel`](machine_max_acceleration_travel.md) | Travel moves | mm/s² | `0, 0` |

Which value caps which:

- **Printing acceleration.** The process values ([`default_acceleration`](../../process/speed/default_acceleration.md) and the per-feature accelerations) are clamped to `machine_max_acceleration_extruding`. This is the limit that most often reduces a process request.
- **Travel acceleration.** Travel moves are clamped to `machine_max_acceleration_travel`. The row is shown on Marlin 2 and RepRapFirmware and hidden on Marlin Legacy and Klipper. The default `0` means no separate travel ceiling.
- **Retract acceleration.** Retractions are limited by `machine_max_acceleration_retracting`, written as M204 R on Marlin 2.
- **Per-axis ceiling.** The M201 values are the firmware's hard limit for each motor. Keep them at or above the move-type values; otherwise the firmware can still cut a move that the slicer already allowed.

## Jerk and junction deviation

Jerk is the largest instantaneous speed change the machine may ask for at a corner. Four keys set the per-axis ceiling, in mm/s:

| Setting | Axis | Software default |
|---|---|---|
| [`machine_max_jerk_x`](machine_max_jerk_x.md) | X | `10, 10` |
| [`machine_max_jerk_y`](machine_max_jerk_y.md) | Y | `10, 10` |
| [`machine_max_jerk_z`](machine_max_jerk_z.md) | Z | `0.2, 0.4` |
| [`machine_max_jerk_e`](machine_max_jerk_e.md) | E | `2.5, 2.5` |

In classic jerk mode, Snapmaker Orca clamps the XY process jerk ([`default_jerk`](../../process/speed/default_jerk.md), the per-feature jerk values and [`travel_jerk`](../../process/speed/travel_jerk.md)) to the X and Y maxima before writing M205 X/Y. On Klipper the same value becomes the square-corner velocity. The Z and E values travel with the envelope as firmware ceilings.

[`machine_max_junction_deviation`](machine_max_junction_deviation.md) is the alternative cornering model for Marlin 2. Instead of a fixed speed change, it computes the cornering speed from acceleration and the corner angle. It works as a mode switch:

- **`0` (default)** keeps classic jerk. No M205 J is written and the jerk values above control corners.
- **Greater than `0`** enables junction deviation. With emission on, M205 J is written; the process [`default_junction_deviation`](../../process/speed/default_junction_deviation.md), when set above zero, is clamped to this machine maximum. When the process value is `0`, the envelope writes the machine maximum itself.

The junction deviation row is only shown for Marlin 2. Marlin Legacy, Klipper and RepRapFirmware do not use it.

Use the Cornering calibration to choose jerk or junction deviation values; the two models should not be tuned against each other.

## Resonance avoidance

Three keys control a targeted speed reduction for outer walls:

- [`resonance_avoidance`](resonance_avoidance.md) switches the feature on or off. It is off by default.
- [`min_resonance_avoidance_speed`](min_resonance_avoidance_speed.md) is the speed the wall is slowed to.
- [`max_resonance_avoidance_speed`](max_resonance_avoidance_speed.md) is the top of the speed band that is treated as resonant.

How it behaves: only external perimeters are affected. If the requested outer wall speed is at or below the maximum, the speed used for the wall is reduced to the minimum (a tighter volumetric-flow cap still wins). A wall that is already faster than the maximum is left unchanged. The intent is to place the minimum at a speed the machine prints cleanly and the maximum at the top of the band where the frame resonates.

The two speed inputs are only enabled while the switch is on. Use the VFA calibration to find the band: run it with resonance avoidance off, set the minimum and maximum around the speeds that produce ringing, then enable the feature. Keep the switch off while testing ringing so the test is not distorted.

## Setting and verifying the limits

Machine limits are hardware properties. Start from the printer vendor's profile and change them only when you know the hardware can take the new values.

- **Match the firmware.** On Marlin, an M503 report lists the stored M201, M203, M204 and M205 values. Compare them with the printer preset so the slicer and the firmware agree. On RepRapFirmware the equivalent M566 and M203 values are in mm/min.
- **Check the file.** With emission enabled, slice a small model and inspect the start of the G-code. The M201/M203/M204/M205 block shows exactly what the file will impose on the printer.
- **Use the values in machine G-code.** Every key is available as a placeholder; list index `0` is the Normal value, for example `{machine_max_speed_x[0]}`.
- **Tune one value at a time.** Too high acceleration shows up as skipped steps or a shifted layer; too high jerk or junction deviation as ringing and shaking; too high E limits as extruder clicking. Too low values make the print slow and the corners rounded.

## Practical notes

- Changing a machine limit changes the predicted print time, because the time estimate uses the same values.
- Keep machine values in the printer preset, not in process presets: a process preset may be shared by several printers with different hardware.
- The limits can only lower a process request; a process value below the limit is used unchanged.
- Klipper ignores the emission option; the acceleration and cornering clamps inside Snapmaker Orca still apply.
- The Silent column never affects the G-code. It only changes the silent-mode time estimate.
