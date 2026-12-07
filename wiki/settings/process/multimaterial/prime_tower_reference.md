# prime_tower_reference

← [Process settings overview](../process_overview.md)

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

The prime tower is a sacrificial structure printed beside the model in multi-material prints. After each tool change the nozzle purges the previous material and rebuilds pressure with the new one before returning to the model; the tower catches that purge so it does not end up on the part. This page explains how the Prime tower settings work together. Each key has its own page.

## Contents

- [Enabling the tower and purge volume](#enabling-the-tower-and-purge-volume)
- [Width, volume and brim](#width-volume-and-brim)
- [Wall types and ribs](#wall-types-and-ribs)
- [Purge-line controls](#purge-line-controls)
- [Layers without tool changes](#layers-without-tool-changes)
- [Filament used for the tower](#filament-used-for-the-tower)
- [Tower interface features](#tower-interface-features)
- [A practical tuning order](#a-practical-tuning-order)

## Enabling the tower and purge volume

[`enable_prime_tower`](enable_prime_tower.md) is the master switch. When it is off, the tower is not printed and the other settings on this page have no effect.

[`prime_volume`](prime_volume.md) is the amount of material, in mm³, purged after each tool change; the default is 45 mm³. It is the main "how much cleaning does the tower provide" control. Raising it improves material separation but increases waste and the space the purge lines need. The purge volume is spread over the layers where tool changes occur, so a larger volume needs more purge lines or a larger cross-section, and the tower takes more build-plate area and print time.

On a single-extruder multi-material printer with [Purge in prime tower](../../printer/multimaterial/purge_in_prime_tower.md) enabled, the tower uses the flushing volumes instead and `prime_volume` is hidden.

Not every option on this page is shown for every printer; each key page states where the option appears.

## Width, volume and brim

[`prime_tower_width`](prime_tower_width.md) sets the nominal width of the tower; the default is 60 mm. The width is hidden when the rib wall is selected, because the rib wall makes the tower square and the footprint is defined by the rib geometry instead.

[`prime_tower_brim_width`](prime_tower_brim_width.md) adds a brim around the tower base for adhesion; the default is 3 mm. The brim is separate from the tower body and does not add purge capacity.

Width, purge volume and brim together decide the footprint. A larger [`prime_volume`](prime_volume.md) needs more purge lines or a larger cross-section; a wider brim extends the footprint further; a rib wall overrides the width with its square shape.

## Wall types and ribs

[`wipe_tower_wall_type`](wipe_tower_wall_type.md) selects the outer wall: `rectangle`, `cone` or `rib`; the default is `rectangle`.

- **Rectangle** is a fixed-width, fixed-height box.
- **Cone** adds a fillet at the bottom to stabilize the tower; the apex angle is set by [`wipe_tower_cone_angle`](wipe_tower_cone_angle.md), where a larger angle gives a wider base and therefore more stability.
- **Rib** adds four ribs to the wall. [`wipe_tower_rib_width`](wipe_tower_rib_width.md) sets the rib thickness, [`wipe_tower_extra_rib_length`](wipe_tower_extra_rib_length.md) extends or reduces the rib (it cannot shrink below what the purge volume requires), and [`wipe_tower_fillet_wall`](wipe_tower_fillet_wall.md) rounds the rib corners. The rib wall makes the tower square, so `prime_tower_width` is hidden.

Two more wall-related options apply whenever the tower is enabled. [`wipe_tower_wall_gap`](wipe_tower_wall_gap.md) leaves small gaps in the outer wall at the tool-change entry points, so the blob from the first extrusion lands on the gap edge instead of on the outer surface. [`prime_tower_enable_framework`](prime_tower_enable_framework.md) adds internal ribs to increase stability and keeps each purge section at full size up to the top instead of shrinking it on upper layers that need less purging.

## Purge-line controls

These four controls change how the purge material is laid down inside the tower.

- [`wipe_tower_extra_flow`](wipe_tower_extra_flow.md) increases the flow of the purge lines (default 100%); the lines become thicker and the spacing is adjusted automatically.
- [`wipe_tower_extra_spacing`](wipe_tower_extra_spacing.md) sets the spacing of the purge lines (default 100%); wider spacing spreads the same volume over more area.
- [`wipe_tower_max_purge_speed`](wipe_tower_max_purge_speed.md) caps the speed used for purging and for sparse tower layers (default 90 mm/s, minimum 10 mm/s). The sparse infill speed and the filament's volumetric-speed limit can still make the actual speed lower. Raising the cap shortens the tower print but can reduce stability and increase the force of a nozzle collision.
- [`wipe_tower_bridging`](wipe_tower_bridging.md) sets the maximal distance between supports on sparse infill sections (default 10 mm); larger gaps save material but need reliable bridging.

Thicker lines (extra flow) and wider spacing both change how much area the same volume occupies; the tower body grows accordingly. When the wall is a cone, its angle also changes the base footprint, so re-check the layout after changing the wall type.

## Layers without tool changes

[`wipe_tower_no_sparse_layers`](wipe_tower_no_sparse_layers.md) is a Develop-mode option that skips the tower on layers that have no tool change (default off). The tower then stays low while the model rises, and the next layer with a tool change travels back down to print it. Because the tower can end up below the model, Snapmaker Orca checks the plate before slicing and rejects layouts where the nozzle, toolhead or gantry would collide, highlighting the collision area. Moving the model away, lowering it, or turning the option off resolves it.

The option has no effect when smooth timelapse or clumping detection is enabled, because both keep every sparse tower layer. Enabling it while smooth timelapse is selected switches the timelapse type to traditional — see [`timelapse_type`](../others/timelapse_type.md).

## Filament used for the tower

[`wipe_tower_filament`](wipe_tower_filament.md) selects the filament used for the perimeter of the tower. The default, `Default`, uses any available filament and prefers a non-soluble one. Choosing a dedicated filament can keep an expensive or special material out of the tower wall; the setting selects the perimeter filament only, not which material is purged. The setting is shown only in multi-material configurations that are not single-extruder multi-material.

[`single_extruder_multi_material_priming`](single_extruder_multi_material_priming.md) primes every extruder used in the print before the first layer, by printing a short purge area side by side along the front edge of the bed. With Marlin firmware the printer pauses after priming; with other firmware Snapmaker Orca warns when the print overlaps the priming area. It is hidden when the printer is configured as single-extruder multi-material.

## Tower interface features

These two options are shown only on Snapmaker U1 printers and only when the tower is enabled. Both are Develop mode.

[`enable_tower_interface_features`](enable_tower_interface_features.md) changes how the tower is printed on interface layers, where different materials meet. The nozzle is heated to the filament's interface layer print temperature (its maximum recommended temperature when the value is -1), and extra filament can be pre-extruded before the purge. The per-filament values live in the Multimaterial Wipe Tower Parameters group; see [`filament_minimal_purge_on_wipe_tower`](../../filament/multimaterial/filament_minimal_purge_on_wipe_tower.md).

[`enable_tower_interface_cooldown_during_tower`](enable_tower_interface_cooldown_during_tower.md) is shown only after interface features are enabled. It restores the print temperature at the start of the purge so the nozzle cools while the tower is printed; when it is off, the temperature is restored only after the purge.

## A practical tuning order

1. Enable the tower.
2. Choose the wall type. Keep `rectangle` for a simple tower; use `rib` or `cone` when a tall tower needs more stability, then set the rib or cone geometry.
3. Set [`prime_volume`](prime_volume.md) to the purge your material combination needs, then set [`prime_tower_width`](prime_tower_width.md) (unless the rib wall hides it) and add a brim if the tower may lift.
4. Tune the purge lines with [`wipe_tower_extra_flow`](wipe_tower_extra_flow.md) and [`wipe_tower_extra_spacing`](wipe_tower_extra_spacing.md); use [`wipe_tower_max_purge_speed`](wipe_tower_max_purge_speed.md) and [`wipe_tower_bridging`](wipe_tower_bridging.md) to balance speed and stability.
5. Only consider [`wipe_tower_no_sparse_layers`](wipe_tower_no_sparse_layers.md) when the layout passes the collision check.
6. On a Snapmaker U1, enable the tower interface features if the material interfaces need temperature control.
