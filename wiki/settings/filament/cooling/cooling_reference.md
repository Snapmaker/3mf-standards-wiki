# cooling_reference

← [Filament settings overview](../filament_overview.md)

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

Cooling is configured per filament. The settings form a chain: keep the part fan off for the first layers, ramp it up, set its speed from the estimated layer time, and optionally slow the print down so that small layers get enough cooling time. This page explains how the parts of that chain fit together. Each key still has its own page.

## Contents

- [Control chain at a glance](#control-chain-at-a-glance)
- [First layers: fan off and ramp-up](#first-layers-fan-off-and-ramp-up)
- [Fan speed from layer time](#fan-speed-from-layer-time)
- [How layer time is estimated](#how-layer-time-is-estimated)
- [Slowing down for cooling](#slowing-down-for-cooling)
- [Order of evaluation](#order-of-evaluation)

## Control chain at a glance

| Stage | Settings | What it decides |
|---|---|---|
| 1. Fan off | [`close_fan_the_first_x_layers`](close_fan_the_first_x_layers.md) | How many initial layers get no part cooling |
| 2. Ramp-up | [`full_fan_speed_layer`](full_fan_speed_layer.md) | How quickly the fan reaches its normal speed after the fan-off block |
| 3. Fan speed | [`fan_min_speed`](fan_min_speed.md), [`fan_max_speed`](fan_max_speed.md), [`fan_cooling_layer_time`](fan_cooling_layer_time.md), [`slow_down_layer_time`](slow_down_layer_time.md) | How fast the fan runs on a layer of a given duration |
| 4. Keep it running | [`reduce_fan_stop_start_freq`](reduce_fan_stop_start_freq.md) | Whether the fan drops to 0% or stays at the minimum on long layers |
| 5. Slowdown | [`slow_down_for_layer_cooling`](slow_down_for_layer_cooling.md), [`slow_down_layer_time`](slow_down_layer_time.md), [`slow_down_min_speed`](slow_down_min_speed.md) | Whether and how much extrusion is slowed so a layer lasts long enough |

The stages are evaluated in this order, but the fan speed in stage 3 is calculated after any slowdown in stage 5 has changed the layer time.

## First layers: fan off and ramp-up

[`close_fan_the_first_x_layers`](close_fan_the_first_x_layers.md) disables the part-cooling fan for the first N layers. This protects build-plate adhesion and reduces early-layer warping. Before that layer count is reached, the fan is off.

[`full_fan_speed_layer`](full_fan_speed_layer.md) then ramps the fan up. From the first layer after the fan-off block, the speed that the layer-time logic would use is scaled linearly from nearly zero up to its full value at this layer number. Set it to 0 to disable the ramp. If it is less than or equal to `close_fan_the_first_x_layers`, it is ignored and the fan reaches its normal value on the first layer after the fan-off block.

If the fan-off count is 0 but a ramp target is set, Snapmaker Orca still keeps the first layer fan-free so that the ramp starts from zero.

## Fan speed from layer time

Four settings work as two threshold pairs in the Part cooling fan section:

- **Min fan speed threshold:** `fan_min_speed` and `fan_cooling_layer_time`.
- **Max fan speed threshold:** `fan_max_speed` and `slow_down_layer_time`.

For a layer that takes `T` seconds:

| Layer time | Part-cooling fan speed |
|---|---|
| `T` shorter than `slow_down_layer_time` | `fan_max_speed` |
| `slow_down_layer_time` <= `T` < `fan_cooling_layer_time` | Linear interpolation from `fan_max_speed` at the lower threshold to `fan_min_speed` at the upper threshold |
| `T` >= `fan_cooling_layer_time` | `fan_min_speed` if Keep fan always on is enabled, otherwise 0% |

With the defaults, `slow_down_layer_time` is 5 s, `fan_cooling_layer_time` is 60 s, `fan_min_speed` is 20% and `fan_max_speed` is 100%. A layer of 60 s or more then runs at 20% only if the fan is kept always on; a layer of 5 s or less runs at 100%; a 30 s layer runs at about 64%.

[`reduce_fan_stop_start_freq`](reduce_fan_stop_start_freq.md) is the "Keep fan always on" switch. When enabled, the fan keeps running at `fan_min_speed` on long layers instead of stopping. It does not raise the fan above the value selected by the layer-time table.

The thresholds and speeds are stored per filament, so a PETG filament and a PLA filament can behave differently in the same print.

## How layer time is estimated

Layer time is estimated from the toolpaths that will actually be printed, not from the layer volume. Every extrusion, travel and dwell move adds its own time, using the feedrate it will be printed at. Timing for a layer starts at its first extrusion: filament load and unload are not counted, while purge and prime-tower moves do count.

The feedrates come from the print-speed settings. Acceleration, cornering (junction deviation) and the machine's maximum-speed limits determine how much of those programmed speeds the hardware can really use, so the Preview is the best place to see whether the estimate matches what the machine will do. The fan speed is recalculated from the slowed layer time, which is why the slowdown and the fan thresholds must be read together.

## Slowing down for cooling

[`slow_down_for_layer_cooling`](slow_down_for_layer_cooling.md) is enabled by default. It runs after the normal print speeds have been assigned. If the estimated layer time is shorter than [`slow_down_layer_time`](slow_down_layer_time.md), the slicer reduces extrusion speeds until the layer lasts long enough to cool, or until the floor is reached.

- Only extrusion moves are slowed; travels and wipes keep their speed but still count toward layer time.
- The fastest moves are reduced first, so the change is concentrated where it has the most effect.
- [`slow_down_min_speed`](slow_down_min_speed.md) is the floor. If the layer would still be too short with every extrusion at this speed, everything that can be slowed prints at the floor and the layer finishes earlier than the target.
- The slowdown applies to every layer, including the first one.
- The reduced speeds are written into the G-code and are visible in the Preview speed view.

`slow_down_layer_time` therefore does two jobs: it is the target for the slowdown and the lower threshold for the fan-speed table. Changing it affects both the print speed and the fan behavior.

## Order of evaluation

For each layer, Snapmaker Orca does the following:

1. Generate the layer at the normal print speeds.
2. Estimate the layer time from the generated moves.
3. If cooling slowdown is enabled and the layer is shorter than `slow_down_layer_time`, reduce extrusion speeds toward the target, down to `slow_down_min_speed`.
4. Re-estimate the layer time after the reduction.
5. Select the fan speed from the final layer time using the two threshold pairs.
6. Apply the initial fan-off layers and the ramp from `full_fan_speed_layer`.

Read from top to bottom, this is the whole cooling chain: the slowdown changes the time, and the time selects the fan speed.
