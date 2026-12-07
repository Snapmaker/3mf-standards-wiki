# air_filtration_reference

← [Filament settings overview](../filament_overview.md)

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

The exhaust fan — also called the air-filtration fan — pulls air out of the printer enclosure to remove fumes and particles while a print runs. In Snapmaker Orca it is configured per filament and kept separate from part cooling: it does not cool the freshly deposited plastic and does not react to layer time, overhangs or fan ramps. This page explains how the exhaust settings work together. Each key still has its own page.

## Contents

- [Settings at a glance](#settings-at-a-glance)
- [Activation conditions](#activation-conditions)
- [During print and after the print](#during-print-and-after-the-print)
- [The printer-side switch](#the-printer-side-switch)
- [Exhaust fan, auxiliary fan and part cooling](#exhaust-fan-auxiliary-fan-and-part-cooling)
- [A practical setup order](#a-practical-setup-order)

## Settings at a glance

| Where | Setting | Key | Default |
|---|---|---|---|
| Filament → Cooling → Exhaust fan | Activate air filtration | [`activate_air_filtration`](activate_air_filtration.md) | `false` |
| Filament → Cooling → Exhaust fan → During print | Fan speed | [`during_print_exhaust_fan_speed`](during_print_exhaust_fan_speed.md) | `60%` |
| Filament → Cooling → Exhaust fan → Complete print | Fan speed | [`complete_print_exhaust_fan_speed`](complete_print_exhaust_fan_speed.md) | `80%` |
| Printer → Basic information → Accessory | Support air filtration | [`support_air_filtration`](../../printer/basic_information/support_air_filtration.md) | `true` (Develop mode) |

The three filament settings are stored per filament, like the other cooling keys. The printer setting is part of the machine profile.

## Activation conditions

[`activate_air_filtration`](activate_air_filtration.md) is the switch that turns the exhaust fan on. It is stored per filament, and the slicer checks every filament used in the print:

- If no filament enables it, no exhaust-fan command is written at all.
- If one or more filaments enable it, Snapmaker Orca writes an `M106 P3 S(0-255)` command at the start of the print. The `P3` index selects the exhaust/air-filtration fan.
- With several enabled filaments, the highest during-print speed and the highest complete-print speed among the enabled filaments are used. Filaments that leave the switch off contribute nothing, even if their speeds are set.

The during-print command is written after the machine start G-code, so it overrides any exhaust speed that the start script or the filament custom G-code had set. The complete-print command is written at the very end, after the machine end G-code, so it re-applies the after-print speed even if the end script switched fans off.

## During print and after the print

[`during_print_exhaust_fan_speed`](during_print_exhaust_fan_speed.md) sets the speed while the print runs. The default is `60%`, range 0-100%. The command is emitted once at the start of the print holding that speed; it is not recalculated per layer.

[`complete_print_exhaust_fan_speed`](complete_print_exhaust_fan_speed.md) sets the speed after the print completes. The default is `80%`, range 0-100%. It runs after the machine has finished, while the part is still cooling down.

Setting a speed to `0%` is allowed: the fan is off during that phase, but the activation switch still counts as on. Because the fan removes air from the enclosure, a high during-print speed also removes heat. Materials that need a warm chamber are usually run with a lower during-print value or none, while materials that release strong fumes are run higher.

## The printer-side switch

[`support_air_filtration`](../../printer/basic_information/support_air_filtration.md) is a printer-profile entry, visible in Develop mode and on by default. It records that the machine has an exhaust/air-filtration fan controlled through `M106 P3`. It is a capability declaration, not a speed control, and it does not start the fan by itself — the per-filament activation settings above decide whether the fan runs and how fast.

The printer-side key pages also explain the auxiliary fan and the fan index conventions: `P0` is the main part-cooling fan, `P2` the auxiliary part-cooling fan and `P3` the exhaust/air-filtration fan. Some firmware maps these indexes to named fans, so the physical output may differ.

## Exhaust fan, auxiliary fan and part cooling

The three fan systems have different jobs and different controls:

| Fan | Index | Purpose | Controlled by |
|---|---|---|---|
| Part cooling fan | `P0` | Cools the extruded plastic; affects overhangs, bridges and layer bonding | The filament cooling chain — see [Cooling](cooling_reference.md) |
| Auxiliary part cooling fan | `P2` | Extra part cooling from a side or auxiliary fan | [`additional_cooling_fan_speed`](additional_cooling_fan_speed.md); requires [`auxiliary_fan`](../../printer/basic_information/auxiliary_fan.md) in the printer profile |
| Exhaust / air-filtration fan | `P3` | Removes fumes and particles from the enclosure | The filament exhaust settings on this page |

The auxiliary fan is still part cooling. It runs at its fixed per-filament speed, but it is switched off for the first layers defined by [`close_fan_the_first_x_layers`](close_fan_the_first_x_layers.md). The exhaust fan is not part of that first-layer fan-off block: it runs from the start command to the end command and has no layer-time, overhang or ramp behaviour.

[`additional_cooling_fan_speed`](additional_cooling_fan_speed.md) defaults to `0%`, so an installed auxiliary fan stays off until a filament asks for it. The exhaust fan is enabled per filament with its own activation switch instead.

## A practical setup order

1. Confirm that the machine really has an exhaust fan and that it is wired to the `P3` output or mapped to it by the firmware.
2. In the printer profile, enable [Support air filtration](../../printer/basic_information/support_air_filtration.md) (Develop mode) so the machine capability is recorded.
3. On each filament that should filter the air, enable [Activate air filtration](activate_air_filtration.md).
4. Set the during-print and complete-print speeds for that filament. `60%` and `80%` are the defaults; lower the during-print value when the chamber must stay warm.
5. When several filaments are used, remember that the highest speed among the enabled filaments applies to the whole print, so align the values if that is not what you want.
6. Check the generated G-code for `M106 P3` commands if the fan does not behave as expected.
