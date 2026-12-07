# seam_scarf_reference

← [Process settings overview](../process_overview.md)

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

A seam is the point where a perimeter loop starts and ends. This page explains how seam position, the scarf-joint family and the seam-related wipe settings work together. The shared scarf-joint background — how the overlap is built, its advantages and limitations — is on [seam_slope_type.md](seam_slope_type.md#scarf-joint-seam).

## Contents

- [Seam position](#seam-position)
- [Scarf joint seam](#scarf-joint-seam)
- [Conditional scarf joints](#conditional-scarf-joints)
- [Shaping the scarf](#shaping-the-scarf)
- [Wipe settings](#wipe-settings)
- [Suggested tuning order](#suggested-tuning-order)

## Seam position

[`seam_position`](seam_position.md) chooses where each outer-wall loop starts. It is independent of scarf joints: it decides the location, while the scarf settings decide how the joint is printed.

| Value | Behavior | Best for |
|---|---|---|
| `nearest` | Starts at the point closest to the nozzle | Shortest travel; seams are scattered across the surface |
| `aligned` | Keeps seams vertically aligned and prefers hidden concave corners (default) | Most prints |
| `aligned_back` | Avoids the front while still looking for concealed spots | Sculptures and figurines |
| `back` | Puts seams at the rear-most point of the layer | Parts that are viewed from the front |
| `random` | Scatters seams between layers | Strength-critical parts, where one weak line is worse than many scattered ones |

[`seam_gap`](seam_gap.md) and [`staggered_inner_seams`](staggered_inner_seams.md) refine the joint after the position is chosen: seam gap shortens the loop slightly, and staggered inner seams offset inner-wall seams in a zigzag pattern.

## Scarf joint seam

[`seam_slope_type`](seam_slope_type.md) is the master switch for scarf joints:

- None — a normal seam.
- Contour (stored as `external`) — scarf the external contour only; holes keep a normal seam.
- Contour and hole (stored as `all`) — also scarf the outer walls of holes.

The scarf overlaps the start and end of the loop by ramping the flow, so the joint is spread over a length instead of being concentrated at one point. See [seam_slope_type.md](seam_slope_type.md#scarf-joint-seam) for the shared background.

Snapmaker Orca applies scarf joints from the second layer upwards and never in spiral vase mode. Inner walls are included only when [`seam_slope_inner_walls`](seam_slope_inner_walls.md) is enabled.

## Conditional scarf joints

[`seam_slope_conditional`](seam_slope_conditional.md) (off by default) restricts scarfing to the loops where it helps most. Two checks must pass:

- The loop must be smooth: its maximum corner angle must exceed [`scarf_angle_threshold`](scarf_angle_threshold.md), default 155°. Sharp corners keep a normal seam, where a scarf is less effective.
- The unsupported part of the wall must be below [`scarf_overhang_threshold`](scarf_overhang_threshold.md), default 40% of the wall width. Setting it to 0 skips this check.

## Shaping the scarf

| Key | Default | Effect |
|---|---|---|
| [`scarf_joint_speed`](scarf_joint_speed.md) | 100% | Speed of the scarf segments. A percentage is relative to the respective wall speed; if the scarf speed would be higher than the wall speed, the wall speed wins. Values below 100 mm/s are recommended. |
| [`scarf_joint_flow_ratio`](scarf_joint_flow_ratio.md) | 1 | Flow multiplier on the scarf. Keep it at 1; values below 1 risk under-extrusion. Developer mode. |
| [`seam_slope_start_height`](seam_slope_start_height.md) | 0 | Vertical start of the ramp. 0 starts at the bottom of the current layer; a percentage is relative to the layer height. |
| [`seam_slope_entire_loop`](seam_slope_entire_loop.md) | off | Extends the scarf around the whole perimeter instead of a local overlap; usually adds time without much benefit. |
| [`seam_slope_min_length`](seam_slope_min_length.md) | 20 mm | Horizontal length of the scarf, capped by the loop length. 0 disables the scarf. |
| [`seam_slope_steps`](seam_slope_steps.md) | 10 | Minimum number of segments in the ramp; more steps give a smoother gradient. |
| [`seam_slope_inner_walls`](seam_slope_inner_walls.md) | off | Also applies the scarf to inner walls. |

## Wipe settings

These settings finish the seam after the loop closes:

- [`role_based_wipe_speed`](role_based_wipe_speed.md) (on by default) wipes at the speed of the feature just printed, so the wipe matches the wall speed.
- [`wipe_speed`](wipe_speed.md) is used only when role-based wipe speed is off; the default is 80% of the travel speed.
- [`wipe_on_loops`](wipe_on_loops.md) moves the nozzle about 20% of the nozzle diameter inwards before wiping and retracting. It applies to outer walls when [`wall_loops`](../strength/wall_loops.md) is greater than 1, and reduces seam bulging and stringing.

## Suggested tuning order

1. Choose the seam position; add seam gap or staggered inner seams if the joint still stands out.
2. Turn on a scarf type (Contour is the usual start) and keep the defaults.
3. On curved parts, enable the conditional scarf so sharp corners keep a normal seam.
4. Tune the scarf speed below 100 mm/s and adjust the start height if the seam still shows. If the speed change is large, enable [`max_volumetric_extrusion_rate_slope`](../speed/max_volumetric_extrusion_rate_slope.md).
5. Keep the scarf flow ratio at 1 and finish with the wipe settings.
