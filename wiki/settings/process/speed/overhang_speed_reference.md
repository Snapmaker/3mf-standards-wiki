# overhang_speed_reference

← [Process settings overview](../process_overview.md)

The overhang speed group slows down perimeter extrusion where the wall has little or no material underneath. It is controlled by [`enable_overhang_speed`](enable_overhang_speed.md) and five speed anchors at 10%, 25%, 50%, 75% and 100% overhang. This page explains how the anchors, the bridge speeds and the curled-perimeter slowdown interact; every key has its own page with values, ranges and defaults.

## Contents

- [Five anchors](#five-anchors)
- [Blending rules](#blending-rules)
- [The 100% anchor](#the-100-anchor)
- [Interaction with bridge speeds](#interaction-with-bridge-speeds)
- [Upstream four-band model](#upstream-four-band-model)
- [Related settings](#related-settings)

## Five anchors

Overhang degree is the unsupported fraction of the extrusion width: 0% means the wall sits fully on the layer below, 100% means it floats completely. Snapmaker Orca uses five anchors, each named after its overhang degree:

| Anchor | Key |
|---|---|
| 10% | [`overhang_1_4_speed`](overhang_1_4_speed.md) |
| 25% | [`overhang_2_4_speed`](overhang_2_4_speed.md) |
| 50% | [`overhang_3_4_speed`](overhang_3_4_speed.md) |
| 75% | [`overhang_4_4_speed`](overhang_4_4_speed.md) |
| 100% | [`overhang_totally_speed`](overhang_totally_speed.md) |

Below 10% overhang the normal wall speed is used. Between two anchors the speed is interpolated linearly: for example, at 35% overhang the result lies between the 25% and 50% values, and at 60% between the 50% and 75% values. The last band runs from 75% to 100%, so there is no separate 87% boundary in Snapmaker Orca.

## Blending rules

- Below 10% overhang the normal wall speed is used: outer wall speed for external perimeters, inner wall speed for internal perimeters.
- A value of 0 at an anchor means "no slowdown here" and falls back to the wall speed at that point. The 100% anchor is the exception: when it is 0, the effective 75% value is used instead.
- A percentage value is calculated from the corresponding wall speed; an absolute value is used directly in mm/s.
- The result can only slow a path down. A wall never prints faster than its normal wall speed (or than the bridge ceiling below).
- The bands do not apply on the first layer.
- With Slow down for curled perimeters enabled, walls that curl upwards are treated as if they overhang more than their measured support suggests, so they enter higher bands earlier. This is what makes sharp corners slow down near the top of the range.

## The 100% anchor

[`overhang_totally_speed`](overhang_totally_speed.md) is a Snapmaker Orca extension. It covers a fully floating wall, that is, a wall with 0 overlap with the layer below — the most extreme overhang.

- The default is 10 mm/s, so fully floating walls are slowed even when the other four anchors are left at 0.
- When it is set to 0, the effective 75% value is carried through the whole 75-100% band (wall speed, if the 75% anchor is also 0).
- A percentage is relative to the outer or inner wall speed, like the other anchors.

## Interaction with bridge speeds

- [`bridge_speed`](bridge_speed.md) sets the speed of externally visible bridges and acts as the ceiling for wall segments classified as overhang perimeters. The overhang anchors can slow such a segment further, but cannot make it faster than the bridge speed.
- [`internal_bridge_speed`](internal_bridge_speed.md) applies only to bridges printed inside the part, not to overhang walls. It can be an absolute value or a percentage of `bridge_speed` (default 150%).
- With [`slowdown_for_curled_perimeters`](slowdown_for_curled_perimeters.md) enabled, an overhanging perimeter that is part of a bridge is still treated as an overhang: the band speed applies and is capped by the external bridge speed.

## Upstream four-band model

The upstream OrcaSlicer 2.5 documentation describes four anchors (10%, 25%, 50% and 75%) with a 75-87% band, followed by either a hold at the 75% value or a blend to the external bridge speed above 87%. That is not how Snapmaker Orca 2.4.2 behaves: here the fifth anchor at 100% is part of the normal interpolation, and the 75-100% band is continuous. Do not apply the upstream 87% rule when tuning Snapmaker Orca.

## Related settings

- [`enable_overhang_speed`](enable_overhang_speed.md) — master switch for the whole group.
- [`slowdown_for_curled_perimeters`](slowdown_for_curled_perimeters.md) — extra slowdown near curled perimeters.
- [`bridge_speed`](bridge_speed.md) / [`internal_bridge_speed`](internal_bridge_speed.md) — bridge speeds and the overhang ceiling.
- [`outer_wall_speed`](outer_wall_speed.md) / [`inner_wall_speed`](inner_wall_speed.md) — the base speeds that percentage anchors refer to.
- [`max_volumetric_extrusion_rate_slope`](max_volumetric_extrusion_rate_slope.md) — helps when large speed changes between bands cause artifacts.
