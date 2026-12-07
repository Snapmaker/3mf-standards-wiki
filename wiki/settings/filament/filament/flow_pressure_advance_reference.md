# flow_pressure_advance_reference

← [Filament settings overview](../filament_overview.md)

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

Every extrusion move gets its material amount from a chain of multipliers. Flow ratio corrects how much material the filament actually delivers, pressure advance corrects when that material arrives, and maximum volumetric speed caps how fast it can be delivered. This page explains the chain, what each key scales, and the order to tune them. Each key still has its own page.

## Contents

- [The flow chain](#the-flow-chain)
- [Flow ratios](#flow-ratios)
- [Pressure advance](#pressure-advance)
- [Adaptive pressure advance](#adaptive-pressure-advance)
- [Maximum volumetric speed](#maximum-volumetric-speed)
- [Calibration order](#calibration-order)
- [Common mistakes](#common-mistakes)

## The flow chain

For a normal extrusion move, the material deposited per millimetre is the geometric volume of the bead multiplied by the active flow ratios:

```text
extrusion per mm =
    geometric volume
    × print_flow_ratio
    × filament_flow_ratio
    × role-specific flow ratio
```

The first two multipliers are the main pair. The role-specific multiplier is `1` for ordinary walls and infill; it becomes the top-surface, bottom-surface, bridge or scarf ratio for those features. The order of multiplication does not matter because the result is a product.

| Key | Scope | Default | What it scales |
|---|---|---|---|
| [`filament_flow_ratio`](filament_flow_ratio.md) | Per filament | `1` | All extrusion printed with that filament |
| [`print_flow_ratio`](../../process/quality/print_flow_ratio.md) | Process, with optional per-object override | `1` | All extrusion of the object |
| [`top_solid_infill_flow_ratio`](../../process/quality/top_solid_infill_flow_ratio.md) | Process | `1` | Top solid infill only |
| [`bottom_solid_infill_flow_ratio`](../../process/quality/bottom_solid_infill_flow_ratio.md) | Process | `1` | Bottom surface only |

## Flow ratios

[`filament_flow_ratio`](filament_flow_ratio.md) is the material correction. It compensates for the difference between the slicer's theoretical extrusion and what the extruder actually delivers, for example because of filament diameter, pigment or melt behaviour. The recommended range is `0.95` to `1.05`; larger corrections usually point to a mechanical or measurement problem that should be fixed first.

[`print_flow_ratio`](../../process/quality/print_flow_ratio.md) is a second, object-level multiplier. It defaults to `1` and should normally stay there. It is useful when one object intentionally needs more or less material, and the flow-rate adjustment on a selected object in the preview writes this value for that object. It is not a substitute for calibrating the filament.

[`top_solid_infill_flow_ratio`](../../process/quality/top_solid_infill_flow_ratio.md) and [`bottom_solid_infill_flow_ratio`](../../process/quality/bottom_solid_infill_flow_ratio.md) are finish corrections for the two solid surfaces. They apply only to their own extrusion roles and multiply on top of both main ratios. Slightly below `1` can reduce pillowing and roughness on a top surface; slightly above `1` makes the surface fuller. They cannot fix a flow error that affects walls and infill as well.

Other role multipliers exist for bridges, internal bridges and scarf joints. They are documented on [`bridge_flow`](../../process/quality/bridge_flow.md), [`internal_bridge_flow`](../../process/quality/internal_bridge_flow.md) and [`scarf_joint_flow_ratio`](../../process/quality/scarf_joint_flow_ratio.md), and are tuned for those features rather than as part of the main flow calibration.

## Pressure advance

[`enable_pressure_advance`](enable_pressure_advance.md) is the per-filament switch. The value in [`pressure_advance`](pressure_advance.md) is used only when this switch is on; with the switch off, the slicer does not send a pressure advance value for that filament, even if the number is set.

Pressure advance compensates for the delay between extruder movement and pressure build-up in the nozzle. During acceleration the nozzle needs extra pressure, and during deceleration it needs less. A correct value reduces bulging at corners, gaps at line ends, blobs and oozing. The default is `0.02` and the maximum is `2`.

The value depends on the material, temperature, nozzle and extruder. Each filament carries its own value, and on a multi-tool print the active filament's value is sent when the tool changes. Enabling pressure advance makes the stored profile value the one that is used, so run the pressure advance calibration instead of keeping the default.

Temperature and flow ratio both change the result. Calibrate them before pressure advance; if flow ratio changes substantially later, recheck the pressure advance value.

## Adaptive pressure advance

[`adaptive_pressure_advance`](adaptive_pressure_advance.md) is a beta feature that replaces the single pressure advance value with a fitted model. The model describes how the effective pressure advance changes with volumetric flow and acceleration, and the slicer applies the fitted value for the current print conditions. It requires [`enable_pressure_advance`](enable_pressure_advance.md).

The measurements live in [`adaptive_pressure_advance_model`](adaptive_pressure_advance_model.md). Each line contains a pressure advance value, the volumetric flow it was measured at, and the acceleration:

```text
[PA],[FLOW],[ACCELERATION]
```

Measure at least three flow speeds at both the lowest and the highest acceleration you use. The effective pressure advance should decrease as flow rises; if it does not, check the extruder before trusting the model.

Two optional keys extend the behaviour:

- [`adaptive_pressure_advance_overhangs`](adaptive_pressure_advance_overhangs.md) also applies the model to overhangs and to flow changes within the same feature. It is experimental; an inaccurate model can leave visible unevenness around overhangs.
- [`adaptive_pressure_advance_bridges`](adaptive_pressure_advance_bridges.md) sets a separate fixed pressure advance for bridge segments. `0` disables it. A lower bridge value counteracts the pressure drop caused by printing in the air.

Even with adaptive pressure advance on, keep a reasonable value in [`pressure_advance`](pressure_advance.md). It acts as the fallback and as the value used around tool changes. The current Calibration menu has no adaptive pressure advance wizard, so the model has to be filled in manually.

## Maximum volumetric speed

[`filament_max_volumetric_speed`](filament_max_volumetric_speed.md) is the per-filament limit on how much material the hot end can melt and extrude per second, in `mm³/s`. The slicer caps every move so that:

```text
speed ≤ filament_max_volumetric_speed ÷ effective volume per mm
```

The effective volume per mm includes the flow ratios above, so a richer flow setting reaches the cap at a lower speed.

This does not change how much material a move deposits; it only limits how fast the move can run. If a wall or infill speed setting seems to have no effect, this cap is usually the reason. The value cannot be zero, and the software raises values below `0.5 mm³/s` to `0.5`.

The cap is also used as the reference for purge and prime feed rates during filament changes. It is not a target speed: the actual print speed still comes from the process speed settings.

The usable value depends on the material, nozzle diameter, hot-end power and temperature. Measure it with a flow-rate tower, then use a value about 10–20% below the point where the extrusion starts to fail, leaving more margin for quality-critical work. Higher nozzle temperature increases the achievable flow.

## Calibration order

Tune in this order; later steps depend on earlier ones.

1. **Temperature.** Melt viscosity sets the starting point for everything else. Run the temperature calibration and keep the result inside the recommended nozzle range.
2. **Flow ratio.** Calibrate [`filament_flow_ratio`](filament_flow_ratio.md) with the flow-ratio test and leave [`print_flow_ratio`](../../process/quality/print_flow_ratio.md) at `1`. Surface ratios also stay at `1` until the base flow is correct.
3. **Pressure advance.** Enable [`enable_pressure_advance`](enable_pressure_advance.md), run the pressure advance calibration and store the result in [`pressure_advance`](pressure_advance.md). Only after a fixed value is stable should you consider the adaptive model.
4. **Maximum volumetric speed.** Measure [`filament_max_volumetric_speed`](filament_max_volumetric_speed.md) last, because it depends on the temperature and on a correct flow ratio. Apply the measured value with headroom.
5. **Surface finish.** After the base flow is correct, adjust the top and bottom surface ratios if the surfaces still show pillowing or roughness.

Recheck the pressure advance after a large flow-ratio change, and recheck the maximum volumetric speed after changing the nozzle, hot end or temperature.

## Common mistakes

- Using [`print_flow_ratio`](../../process/quality/print_flow_ratio.md) or a surface ratio to correct a filament that is globally over- or under-extruding. Correct [`filament_flow_ratio`](filament_flow_ratio.md) first and keep the other ratios at `1`.
- Calibrating pressure advance before temperature and flow ratio are stable. The measured value then changes as soon as the earlier settings change.
- Enabling pressure advance but leaving the default `0.02` in place. The switch only makes the stored value active; it does not calibrate it.
- Enabling adaptive pressure advance while the fixed pressure advance is disabled or has no sensible fallback value.
- Treating [`filament_max_volumetric_speed`](filament_max_volumetric_speed.md) as a print-speed target. It is a ceiling; process speeds decide the target.
- Running the measured maximum flow with no safety margin, or leaving an old high value after changing to a smaller nozzle or a lower-temperature material.
- Changing flow ratio substantially and not rechecking pressure advance and the volumetric limit.
