# flushing_reference

← [Process settings overview](../process_overview.md)

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

In a multi-material print the nozzle rarely switches cleanly from one filament to another: the old material stays in the melt zone, and the new filament has to push it out before the model can continue. The material printed for that purpose is the flush, also called purge or prime. This page explains where the flush volume comes from, where it goes, and how the flushing settings interact. Each key has its own page.

## Contents

- [When the printer has to flush](#when-the-printer-has-to-flush)
- [Where the flush volume comes from](#where-the-flush-volume-comes-from)
- [The Flushing volumes dialog](#the-flushing-volumes-dialog)
- [Flushing into the model](#flushing-into-the-model)
- [Relation to the prime tower](#relation-to-the-prime-tower)
- [Ooze prevention and standby temperature](#ooze-prevention-and-standby-temperature)
- [A practical tuning order](#a-practical-tuning-order)
- [Trade-offs](#trade-offs)

## When the printer has to flush

A purge is needed whenever the filament that reaches the nozzle changes:

- **Tool change on a multi-tool printer** — the new tool takes over, but its nozzle still has to be primed and the old nozzle has to stop drooling.
- **Filament change on a single-extruder multi-material printer** — one hotend is shared by every filament, so the old melt must be pushed out physically before the new colour or material can print cleanly.

How much material that takes depends on the pair. A dark-to-light or translucent-to-opaque change needs much more than a change between two similar colours; changing the material type needs enough volume to clear the old flow behaviour as well. Under-purged transitions show up as colour streaks, blobs, or weak extrusion at the start of the new filament.

## Where the flush volume comes from

Snapmaker Orca uses one of two sources, depending on the printer setup:

- **A fixed prime volume** — [`prime_volume`](prime_volume.md) is the amount, in mm³, printed on the tower after each tool change (default 45 mm³). It is used when the tower is not driven by the flushing-volume table.
- **The per-pair flushing table** ([`flush_volumes_matrix`](flush_volumes_matrix.md)) — every "from filament → to filament" pair has its own volume. The table is used when the printer is configured as [single extruder multi-material](../../printer/multimaterial/single_extruder_multi_material.md) and [Purge in prime tower](../../printer/multimaterial/purge_in_prime_tower.md) is enabled; on such a printer Prime volume is hidden and the tower purges the table values instead.

[`purge_in_prime_tower`](../../printer/multimaterial/purge_in_prime_tower.md) is the switch that lets the tower receive the flush. With it off, the tower is primed with the fixed volume rather than the table; the per-filament minimum below still applies as a floor.

Even when most of the flush is redirected into the model, a small amount always goes to the tower first: [`filament_minimal_purge_on_wipe_tower`](../../filament/multimaterial/filament_minimal_purge_on_wipe_tower.md) (default 15 mm³ per filament). It guarantees that the first extrusion after a change is reliable before Snapmaker Orca starts purging into infill or support.

## The Flushing volumes dialog

The per-pair table is not a process preset; it is edited in the **Flushing volumes** dialog, opened from the filament panel on the Prepare page when the plate uses more than one filament. The table is saved with the project, so each project can keep its own values.

- The dialog shows a from-to matrix ([`flush_volumes_matrix`](flush_volumes_matrix.md)): the cell in row *from* and column *to* is the volume used for that switch. Diagonal cells are fixed at 0.
- Snapmaker Orca 2.4.x offers only this matrix. The page with one unload volume and one load volume per filament ([`flush_volumes_vector`](flush_volumes_vector.md)) cannot be opened in this version; its values are only used to fill new rows and columns.
- **Re-calculate** estimates each cell from the two filament colours, so a high-contrast pair gets more volume than a similar pair. The estimate adds a minimum derived from the nozzle volume and is capped at 800 mm³; cells outside the suggested range are highlighted.
- The **Multiplier** field ([`flush_multiplier`](flush_multiplier.md), 0–3) scales every value in the table; the numbers shown in the table already include the multiplier.
- Auto-calculation can be repeated automatically when the colour or the filament changes; both behaviours can be turned off in Snapmaker Orca → Preferences.

## Flushing into the model

Instead of sending the whole flush to the tower, part of it can be printed inside the model. These options only work when the prime tower is enabled, and they are used only when the flushing table drives the tower, that is, on a single-extruder multi-material printer with Purge in prime tower on; otherwise the flush stays on the tower.

- [`flush_into_infill`](flush_into_infill.md) puts the flush inside the object's infill (default off). It saves waste and time, but a transparent wall can show the mixed colour underneath.
- [`flush_into_support`](flush_into_support.md) puts it inside the object's support (default on). Support is sacrificial, so colour contamination is usually harmless, but the support may become weaker.
- [`flush_into_objects`](flush_into_objects.md) prints the flush into a whole object (default off). It is a per-object setting in the **Objects** view; the object's colour and appearance will be mixed, which makes it suitable for a sacrificial object.

The per-filament minimum described above is always printed on the tower first, so the volume that can be redirected is the table volume minus that minimum.

## Relation to the prime tower

The tower is the default destination for the flush. [`enable_prime_tower`](enable_prime_tower.md) is the master switch; with it off the tower is not printed and the flush-into options have no effect.

- [`prime_tower_width`](prime_tower_width.md) sets the nominal width (default 60 mm). The tower depth grows with the largest flush volume needed on a layer, so a bigger table or a higher multiplier makes the tower consume more build-plate area and material.
- [`wipe_tower_max_purge_speed`](wipe_tower_max_purge_speed.md) caps how fast the purge and the sparse tower layers are printed (default 90 mm/s). Raising it shortens the print but can make the tower less stable.
- The rest of the `wipe_tower_*` group controls the wall shape and how the purge lines are laid out. The [prime tower reference](prime_tower_reference.md) explains those keys; this page only covers their interaction with the flush volume.

The tower is sacrificial material, so every millilitre left in the table is waste. Redirecting flush into infill, support, or a sacrificial object is the main way to reduce it; the tower still has to print because it receives the per-filament minimum and provides a stable place to rebuild nozzle pressure.

## Ooze prevention and standby temperature

Ooze prevention is not about colour contamination; it keeps an inactive nozzle from dripping while it waits. It applies to multi-tool printers only — on a single-extruder multi-material printer all filaments share one hotend, so Snapmaker Orca disables ooze prevention.

- [`ooze_prevention`](ooze_prevention.md) is the master switch (default off). It lowers the temperature of the extruders that are not printing.
- [`standby_temperature_delta`](standby_temperature_delta.md) is the amount by which the inactive extruder is lowered (default -5 °C). It is ignored when the filament's [Idle temperature](../../filament/filament/idle_temperature.md) is non-zero, because that value then defines the standby temperature.
- [`preheat_time`](preheat_time.md) starts heating the next tool this many seconds before it is needed (default 30 s, range 0–120 s), which shortens the wait at the tool change.
- [`preheat_steps`](preheat_steps.md) sends more than one preheat command; it is only useful on a Prusa XL. Keep it at 1 on other printers.

## A practical tuning order

1. Decide where the flush should go. Enable [`enable_prime_tower`](enable_prime_tower.md) first; keep [`flush_into_support`](flush_into_support.md) on if the print has support, enable [`flush_into_infill`](flush_into_infill.md) only when the walls are opaque, and use [`flush_into_objects`](flush_into_objects.md) on a sacrificial object.
2. Open the **Flushing volumes** dialog and run **Auto-Calc** as a starting point.
3. Review the demanding pairs — dark to light, translucent to opaque, or different materials — and raise those volumes. Lower the pairs that only switch between similar colours.
4. Set [`filament_minimal_purge_on_wipe_tower`](../../filament/multimaterial/filament_minimal_purge_on_wipe_tower.md) high enough that the first infill extrusion after a change is clean; the default 15 mm³ works for most cases.
5. Set [`prime_tower_width`](prime_tower_width.md) and check the plate layout. The depth follows the largest flush volume, so a wide table can make the tower unexpectedly large.
6. Tune [`wipe_tower_max_purge_speed`](wipe_tower_max_purge_speed.md) for time against stability.
7. On a multi-tool printer, enable [`ooze_prevention`](ooze_prevention.md), set [`standby_temperature_delta`](standby_temperature_delta.md) and [`preheat_time`](preheat_time.md), and leave [`preheat_steps`](preheat_steps.md) at 1.

## Trade-offs

- **Waste against colour cleanliness.** More flush volume gives cleaner transitions and less risk of streaks, but uses more filament and makes the tower taller and slower. High-contrast pairs need the most.
- **Tower against infill, support, and object.** Redirecting flush saves material and time, but hides contaminated material inside the part. Transparent walls reveal it, support can lose strength, and a flush object is visibly mixed.
- **Purge speed against tower stability.** A faster purge shortens the print, but a tall thin tower can wobble and the nozzle can hit blobs; lower the maximum purge speed if that happens.
- **Ooze control against waiting time.** Lower standby temperatures reduce drooling but add heating time at the tool change; preheat time hides part of that wait.
