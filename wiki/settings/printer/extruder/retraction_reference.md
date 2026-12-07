# retraction_reference

← [Printer settings overview](../printer_overview.md)

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

Retraction is not a single value but a short sequence of moves that runs whenever the nozzle stops extruding: pull filament back, optionally wipe, optionally lift, travel, then push filament forward again. The printer-side keys on **Printer → Extruder N** define that sequence, and **Filament → Setting Overrides** can replace any of them for one material. This page explains how the group works as a system; each key still has its own page with its full description, default and range.

## Contents

- [The retraction cycle](#the-retraction-cycle)
- [Length, speed and restart](#length-speed-and-restart)
- [When retraction happens](#when-retraction-happens)
- [Wipe](#wipe)
- [Z-hop and lift](#z-hop-and-lift)
- [Tool-change retraction](#tool-change-retraction)
- [Long retraction when cut (beta)](#long-retraction-when-cut-beta)
- [Per-material overrides](#per-material-overrides)
- [Direct drive versus Bowden](#direct-drive-versus-bowden)
- [Interaction with temperature and pressure advance](#interaction-with-temperature-and-pressure-advance)
- [Tuning order](#tuning-order)
- [Common artifacts](#common-artifacts)

## The retraction cycle

A normal retraction runs in this order:

1. The extruder pulls filament back by [`retraction_length`](retraction_length.md) at [`retraction_speed`](retraction_speed.md).
2. If [`wipe`](wipe.md) is on, the nozzle follows the last extrusion path for up to [`wipe_distance`](wipe_distance.md).
3. If [`z_hop`](z_hop.md) is on, the nozzle lifts clear of the print.
4. The nozzle travels to the next extrusion.
5. The extruder pushes filament back at [`deretraction_speed`](deretraction_speed.md), plus any [`retract_restart_extra`](retract_restart_extra.md).
6. Extrusion resumes.

The goal is to release the pressure left in the melt zone so that filament does not keep oozing out of the nozzle during the travel. Every later key changes one step of this cycle, so change one part at a time and re-check the result.

## Length, speed and restart

[`retraction_length`](retraction_length.md) is the main value: how far the filament is pulled back, measured on the raw filament before it enters the extruder. The default is `0.8` mm; `0` disables retraction entirely. Too little length leaves ooze and strings. Too much pulls molten filament into the cold part of the hotend, which risks grinding, clogs and gaps after the travel.

[`retraction_speed`](retraction_speed.md) is how fast the filament is withdrawn, default `30` mm/s. A faster retraction shortens the time in which the nozzle can ooze, but it also raises the pull force. If the extruder starts clicking or grinding, lower the speed before increasing the length.

[`deretraction_speed`](deretraction_speed.md) is the reload speed, default `0`, which means **same as retraction speed**. A slower deretraction can reduce blobs where the new extrusion starts, but too slow leaves a gap at the start of the line.

[`retract_restart_extra`](retract_restart_extra.md) pushes a small extra amount of filament after the travel. It defaults to `0` and is rarely needed; use a small positive value only when every restart is visibly starved, and remove it once the cause is fixed.

The length and speed here apply to normal printing. Material changes use a separate pair, described under [Tool-change retraction](#tool-change-retraction).

## When retraction happens

[`retraction_minimum_travel`](retraction_minimum_travel.md) suppresses short retractions. The default is `2` mm; a travel shorter than the threshold does not retract. Raising the value removes pointless retractions and speeds up detailed parts, but long enough travels below the threshold will ooze. `0` retracts on every travel. The Snapmaker U1 machine presets use `1` mm (`3` mm on the 0.6 nozzle).

[`retract_when_changing_layer`](retract_when_changing_layer.md) forces a retraction whenever the layer changes, even when the travel between layers is short. It is off by default; the U1 machine presets turn it on to keep the nozzle from drooling while the Z axis moves. If layer changes leave blobs, enable it; if the part has many tiny layers, it adds retraction cycles.

Some travels inside infill or support islands are deliberately exempt from retraction so that the nozzle does not chew the same area repeatedly. This is expected behaviour, not a missing retraction.

## Wipe

[`wipe`](wipe.md) moves the nozzle along the last extrusion path while retracting, which wipes leaked material off the nozzle tip. It is off by default. Wipe only runs when a retraction is triggered; it does not create a retraction by itself, so a high [`retraction_minimum_travel`](retraction_minimum_travel.md) can leave a travel unretracted and un-wiped.

[`wipe_distance`](wipe_distance.md) is the maximum wipe path, default `1` mm. The wipe uses whatever last path is available, so the effective distance can be shorter than the value. `0` turns the wipe off even when [`wipe`](wipe.md) is on.

[`retract_before_wipe`](retract_before_wipe.md) splits the retraction around the wipe, default `100%`:

- `100%` performs the whole retraction before the wipe starts. The wipe then runs with the filament already pulled back, which cleans the tip with the least smearing.
- A lower percentage retracts only that share first. The wipe itself contributes retraction, and the remainder is pulled after the wipe. This can keep the nozzle from starving at the start of the next line, but too low a value leaves pressure in the nozzle and can leave a blob at the seam.
- `0%` does all of the retraction during and after the wipe.

The wipe speed and the way it interacts with seams are shaped by process settings: [`role_based_wipe_speed`](../../process/quality/role_based_wipe_speed.md) wipes at the speed of the feature just printed, [`wipe_speed`](../../process/quality/wipe_speed.md) sets an absolute speed or a percentage of travel speed when role-based speed is off, [`wipe_on_loops`](../../process/quality/wipe_on_loops.md) moves the nozzle slightly inward before wiping on multi-loop walls, and [`wipe_before_external_loop`](../../process/quality/wipe_before_external_loop.md) starts the deretraction slightly inside the model so over-extrusion is hidden from the outer surface.

The U1 machine presets ship with wipe on, a `1`–`2` mm wipe distance depending on nozzle, and `retract_before_wipe` at `0%`.

## Z-hop and lift

[`z_hop`](z_hop.md) is the lift height applied after a retraction, default `0.4` mm, range 0–5 mm. `0` disables the lift. Z-hop protects the print when the nozzle would otherwise drag across already printed surfaces, but it also adds travel time and gives a string more room to form, so enable it only when needed.

[`z_hop_types`](z_hop_types.md) chooses the lift shape:

| Value | Behaviour |
|---|---|
| `Auto Lift` | Uses a spiral lift when the travel crosses an overhang area, otherwise a slope lift |
| `Normal Lift` | Lifts vertically, then lowers vertically |
| `Slope Lift` | Lifts and lowers diagonally along the travel |
| `Spiral Lift` | Lifts along a spiral path |

The default is `Slope Lift`; the U1 machine presets use `Auto Lift`. [`travel_slope`](travel_slope.md) sets the angle of the slope and spiral lifts in degrees (default `3°`, range 1–90°); `90°` is effectively a normal vertical lift.

[`retract_lift_above`](retract_lift_above.md) and [`retract_lift_below`](retract_lift_below.md) limit Z-hop to an absolute Z window. Each is `0` by default, which means no limit on that side. Setting both limits keeps the lift only between those heights, which is useful when the top of a tall print should not be lifted.

[`retract_lift_enforce`](retract_lift_enforce.md) decides which surfaces are allowed to lift. It does not choose the lift shape; it is a permission filter:

- `All Surfaces` (default): always allow the lift.
- `Top Only`: lift only after top solid infill or ironing.
- `Bottom Only`: lift only on the first layer.
- `Top and Bottom`: lift on the first layer and after top surfaces.

The above and below limits still apply on top of this filter. [`z_hop_when_prime`](z_hop_when_prime.md) applies Z-hop on the move to a prime tower; it is on by default and only matters when a prime tower is used.

## Tool-change retraction

[`retract_length_toolchange`](retract_length_toolchange.md) and [`retract_restart_extra_toolchange`](retract_restart_extra_toolchange.md) are the tool-change counterparts of the normal length and restart extra. The default tool-change length is `10` mm, much longer than the print length, because the change must clear the melt zone and keep the old and new materials from mixing. The restart extra defaults to `0`.

These values apply only when the machine changes extruder, so they are irrelevant on a single-extruder print. On a Bowden machine the long value also has to take up the compression in the tube; on a direct-drive toolhead `10` mm is a safe purge-style default and can often be reduced. Do not confuse them with the normal [`retraction_length`](retraction_length.md), which applies at every ordinary travel.

## Long retraction when cut (beta)

[`long_retractions_when_cut`](long_retractions_when_cut.md) and [`retraction_distances_when_cut`](retraction_distances_when_cut.md) are an experimental pair for material changes. Instead of a normal tool-change retraction, the filament is pulled back over a longer distance and cut, which greatly reduces the purge needed to clear the nozzle.

The cut distance has a range of 10–18 mm and defaults to `18` mm. The feature is in Developer mode, Snapmaker Orca does not show it in the current UI, and it depends on printer support. It may lower flush a lot, but it also raises the risk of nozzle clogs and other printing problems, so leave it off unless you have a specific purge problem and understand the trade-off.

## Per-material overrides

Printer-side values are the machine default: every filament printed on that printer uses them unless it overrides them. **Filament → Setting Overrides → Retraction** stores an optional per-filament counterpart for each key. The checkbox in front of a field decides which value applies:

- **Unchecked** — nothing is stored for this filament, the field is greyed out, and the printer value is used.
- **Checked** — the value entered here is used for this filament instead of the printer value.

The full mechanism is on [Setting Overrides](../../filament/setting_overrides/setting_overrides_reference.md). Use an override when one material genuinely needs a different value; do not copy the same number into both places, because the override wins and the printer value silently becomes dead weight.

The counterparts are grouped the same way as the printer keys:

- Length and speed: [`filament_retraction_length`](../../filament/setting_overrides/filament_retraction_length.md), [`filament_retraction_speed`](../../filament/setting_overrides/filament_retraction_speed.md), [`filament_deretraction_speed`](../../filament/setting_overrides/filament_deretraction_speed.md), [`filament_retract_restart_extra`](../../filament/setting_overrides/filament_retract_restart_extra.md)
- Travel gating: [`filament_retraction_minimum_travel`](../../filament/setting_overrides/filament_retraction_minimum_travel.md), [`filament_retract_when_changing_layer`](../../filament/setting_overrides/filament_retract_when_changing_layer.md)
- Wipe: [`filament_wipe`](../../filament/setting_overrides/filament_wipe.md), [`filament_wipe_distance`](../../filament/setting_overrides/filament_wipe_distance.md), [`filament_retract_before_wipe`](../../filament/setting_overrides/filament_retract_before_wipe.md)
- Z-hop: [`filament_z_hop`](../../filament/setting_overrides/filament_z_hop.md), [`filament_z_hop_types`](../../filament/setting_overrides/filament_z_hop_types.md), [`filament_retract_lift_above`](../../filament/setting_overrides/filament_retract_lift_above.md), [`filament_retract_lift_below`](../../filament/setting_overrides/filament_retract_lift_below.md), [`filament_retract_lift_enforce`](../../filament/setting_overrides/filament_retract_lift_enforce.md)
- Tool change and cut: [`filament_retract_length_toolchange`](../../filament/setting_overrides/filament_retract_length_toolchange.md), [`filament_retract_restart_extra_toolchange`](../../filament/setting_overrides/filament_retract_restart_extra_toolchange.md), [`filament_long_retractions_when_cut`](../../filament/setting_overrides/filament_long_retractions_when_cut.md), [`filament_retraction_distances_when_cut`](../../filament/setting_overrides/filament_retraction_distances_when_cut.md)

The long-retraction override only takes effect when the printer side allows the filament to decide; otherwise it stays greyed out.

## Direct drive versus Bowden

The right starting point depends on how much filament sits between the extruder gear and the melt zone:

- **Direct drive** — the path is short and rigid, so a short retraction is enough. Typical starting points are about `0.4`–`1.5` mm at `30`–`40` mm/s. The Snapmaker U1 machine presets follow this pattern: `0.4` mm on the 0.2 nozzle, `1.4` mm on the 0.6 nozzle and `1.5` mm on the 0.4 and 0.8 nozzles, always at `30` mm/s, with wipe on, Z-hop `0.4` mm and layer-change retraction on.
- **Bowden** — the filament runs through a long tube that compresses and springs back, so the extruder must pull farther to move the melt. Typical starting points are `3`–`6` mm at `40`–`60` mm/s, and tool-change retraction is often `10` mm or more.

The `0.8` mm default on the key pages is a generic direct-drive value, not a universal answer. Larger nozzles hold more melt and tend to need slightly more length; flexible filaments need slower retraction and often more length because the filament itself stretches. A machine preset that ships a value for one nozzle is still only a starting point for that nozzle and material.

## Interaction with temperature and pressure advance

Stringing is a melt-viscosity problem before it is a retraction problem. Lowering the nozzle temperature within the filament's range reduces ooze, but too low a temperature raises pressure, weakens layer bonding and can cause under-extrusion or grinding. Wet filament — especially PETG, TPU and nylon — strings no matter how retraction is tuned, so dry it first.

Pressure advance shapes the pressure at the end of every extrusion. If [`pressure_advance`](../../filament/filament/pressure_advance.md) is too low, the nozzle keeps pushing at the end of a line; too high and the line ends starved. Either way, retraction cannot fully hide the result. Tune temperature, flow and pressure advance before changing retraction length.

Wipe interacts with both: it hides the ooze that remains, so a wipe can make a too-short retraction look acceptable during a quick test. Judge a length change with the same wipe settings you intend to print with.

## Tuning order

1. Dry the filament, then calibrate temperature, flow and pressure advance.
2. Find the retraction length with the built-in Retraction test, which prints a tower with a different length at each height. Choose the shortest length that stays clean.
3. Set [`retraction_speed`](retraction_speed.md); leave [`deretraction_speed`](deretraction_speed.md) at `0` (same as retraction) unless restarts blob.
4. Set [`retraction_minimum_travel`](retraction_minimum_travel.md) and decide whether [`retract_when_changing_layer`](retract_when_changing_layer.md) is needed.
5. Enable [`wipe`](wipe.md) and tune [`wipe_distance`](wipe_distance.md) and [`retract_before_wipe`](retract_before_wipe.md); add process-side wipe shaping only if seams still show.
6. Add [`z_hop`](z_hop.md) only if the nozzle drags or knocks the print; pick [`z_hop_types`](z_hop_types.md) and use [`retract_lift_above`](retract_lift_above.md) / [`retract_lift_below`](retract_lift_below.md) to restrict it if needed.
7. On a multi-material print, tune [`retract_length_toolchange`](retract_length_toolchange.md) and [`retract_restart_extra_toolchange`](retract_restart_extra_toolchange.md) separately.
8. If one material needs different values, lock them in Filament → Setting Overrides instead of changing the printer preset for every material.

## Common artifacts

| Symptom | Likely cause | What to change |
|---|---|---|
| Strings between separate parts | Retraction too short, temperature too high, wet filament, wipe off | Dry the filament, lower the temperature, increase length in small steps, enable wipe |
| Grinding, clicking or chewed filament | Retraction too long or too fast, too many retractions, temperature too low | Lower [`retraction_speed`](retraction_speed.md) first, then the length; check the extruder tension |
| Gaps or missing extrusion after travel | Too much retraction, deretraction too slow, no restart extra, pressure advance too high | Reduce length, raise [`deretraction_speed`](deretraction_speed.md), add a small [`retract_restart_extra`](retract_restart_extra.md), retune pressure advance |
| Blobs or zits at the seam | Too little retraction, wipe too short, too little retraction before the wipe | Increase wipe distance or [`retract_before_wipe`](retract_before_wipe.md); check length with the Retraction test |
| Clogs after long prints | Excessive retraction pulling melt into the cold zone, heat creep | Reduce length and speed, improve hotend cooling |
| Nozzle dragging or knocking parts over | Z-hop off or too low | Raise [`z_hop`](z_hop.md) or choose a lift type that clears the surface |
| More visible strings after enabling Z-hop | The nozzle travels higher, so a string has more room to form | Keep Z-hop only where needed; check temperature and wipe first |

> [!NOTE]
> Retraction values are starting points, not universal numbers. Nozzle diameter, filament, temperature and extruder geometry all change the result; confirm every change with a test print, and store material-specific values as filament overrides rather than editing the printer preset.
