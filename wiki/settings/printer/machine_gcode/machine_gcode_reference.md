# machine_gcode_reference

← [Printer settings overview](../printer_overview.md)

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

The Machine G-code settings on the Printer tab are user-editable snippets that Snapmaker Orca inserts into the generated G-code. Some run once, some run at every layer, and some run only when a specific event happens. A mistake here runs on real hardware, so keep scripts short, restore any state you change, and test on a small print first.

## Contents

- [Execution order](#execution-order)
- [Script reference](#script-reference)
- [Placeholder syntax](#placeholder-syntax)
- [Example](#example)
- [Practical notes](#practical-notes)

## Execution order

The slicer inserts the scripts in this order:

1. **Job start:** [`machine_start_gcode`](machine_start_gcode.md) runs once, before the first extrusion.
2. **Each object in a by-object print:** [`printing_by_object_gcode`](printing_by_object_gcode.md) runs when the print moves on to the next object. The first object is covered by the start G-code.
3. **Each layer:** [`before_layer_change_gcode`](before_layer_change_gcode.md) runs first, then the nozzle is lifted to the next layer, then [`time_lapse_gcode`](time_lapse_gcode.md) runs when timelapse capture is active, and finally [`layer_change_gcode`](layer_change_gcode.md) runs.
4. **During printing, event-driven:** [`change_extrusion_role_gcode`](change_extrusion_role_gcode.md) at an extrusion-role switch, [`change_filament_gcode`](change_filament_gcode.md) at a filament or tool change, [`machine_pause_gcode`](machine_pause_gcode.md) at a pause marker, and [`template_custom_gcode`](template_custom_gcode.md) at a Template marker.
5. **Job end:** [`machine_end_gcode`](machine_end_gcode.md) runs once, after the last layer.

The before/after boundary for the two layer scripts is the Z lift: `before_layer_change_gcode` runs before it, `layer_change_gcode` after it. The event-driven scripts do not have a fixed order among themselves; each runs when its event occurs.

## Script reference

| Script | When it runs | Typical use |
|---|---|---|
| [`machine_start_gcode`](machine_start_gcode.md) | Once at the beginning of a job, before printing | Home the axes, heat the bed and nozzle, purge, play a ready beep, run pre-print checks |
| [`machine_end_gcode`](machine_end_gcode.md) | Once after the last layer | Turn off heaters and fans, park the head, disable motors, move the finished part forward if supported |
| [`printing_by_object_gcode`](printing_by_object_gcode.md) | At the start of each subsequent object in a by-object (sequential) print | Per-object setup, checks, or a short message |
| [`before_layer_change_gcode`](before_layer_change_gcode.md) | At every layer change, before the Z lift | Actions that must happen while the nozzle is still at the old height |
| [`layer_change_gcode`](layer_change_gcode.md) | At every layer change, after the Z lift | Layer-dependent fan, temperature, camera or purge actions |
| [`time_lapse_gcode`](time_lapse_gcode.md) | Around layer changes while timelapse capture is active | Park the head for a photo, then return it to the previous position |
| [`change_filament_gcode`](change_filament_gcode.md) | Whenever filament or a tool changes | Custom purge, wipe and tool-change sequence. If it is empty, the slicer emits the normal tool-change command |
| [`change_extrusion_role_gcode`](change_extrusion_role_gcode.md) | Whenever the active extrusion role changes | Role-specific fan, pressure advance or temperature; guard it with the role and layer number |
| [`machine_pause_gcode`](machine_pause_gcode.md) | When a Pause Print marker inserted in the G-code viewer is reached | Run the printer's pause macro, for example a filament-change pause |
| [`template_custom_gcode`](template_custom_gcode.md) | Where a custom G-code entry of type Template is placed | Keep one reusable snippet for several layers instead of copying it |

A few points that are easy to miss:

- `machine_start_gcode` runs before any printing, but the slicer still needs first-layer temperatures. If the script contains no bed-temperature command, Snapmaker Orca emits the first-layer bed temperature before it; include your own temperature sequence when the order matters.
- `printing_by_object_gcode` only applies to sequential printing and is not used for the first object.
- `change_filament_gcode` replaces the default tool-change sequence when it is not empty. Keep the tool-change command that your firmware expects inside the script.
- `change_extrusion_role_gcode` can run many times per layer. Use the current role and layer number to limit what it does.
- `machine_pause_gcode` and `template_custom_gcode` are not triggered automatically. They run only where you insert the matching marker in the G-code viewer.
- `time_lapse_gcode` must leave the nozzle where the slicer expects it. If it moves the head, return to the saved position before the next printing move.

## Placeholder syntax

Snapmaker Orca expands variables when it generates the G-code. The full syntax and the common variable list are on the [built-in placeholders and variables](../../../developer_reference/built_in_placeholders_variables.md) page. In short:

- `{name}` inserts a value and may contain expressions: arithmetic, comparisons, logic, `cond ? a : b`, string concatenation, functions, and `{if} ... {elsif} ... {else} ... {endif}` blocks.
- `[name]` is the older form for reading a single value. Booleans print as `1` or `0` in brackets and as `true` or `false` in braces.
- Every configuration key is also a placeholder. List settings use an index starting at 0, for example `{first_layer_print_min[0]}`.
- Some scripts have their own variables. Layer scripts have `layer_num`, `layer_z` and `max_layer_z`; a filament change has `next_extruder`, `previous_extruder`, `old_filament_temp` and `new_filament_temp`; a role change has `extrusion_role` and `last_extrusion_role`.

Values that are known only after the whole file is generated, such as `print_time` and `total_weight`, can be printed but cannot be used in an expression.

## Example

A short `layer_change_gcode` that labels each layer and keeps the part fan off on the first one:

```gcode
; layer {layer_num} at {layer_z} mm
{if layer_num == 1}
M106 S0 ; no part cooling on the first layer
{endif}
```

The same syntax works in the other machine scripts, but only use variables that the current script provides.

## Practical notes

- Machine G-code is inserted as written. The slicer does not check that a move stays inside the printable area or above the part.
- Layer scripts run on every layer, so keep them cheap. Long dwells or travel moves add up quickly.
- If a script changes relative/absolute positioning, feedrate, extrusion mode or fan state, restore it before returning control to the slicer.
- Timelapse and pause scripts are the usual cause of a head crash after a resume. Verify the saved position before the next print move.
- Test new scripts with a small, low object and keep a hand on the power switch.
