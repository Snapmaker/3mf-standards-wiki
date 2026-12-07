# support_tree_reference

← [Process settings overview](../process_overview.md)

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

Tree supports grow branches from the build plate and merge them into trunks, instead of printing a forest of vertical columns. They use less material and usually leave smaller marks, but the tree shape is controlled by its own set of keys. This page explains how those keys work together. Each key has its own page.

## Contents

- [Choosing a tree style](#choosing-a-tree-style)
- [Branch angle, diameter and distance](#branch-angle-diameter-and-distance)
- [Branch diameter angle](#branch-diameter-angle)
- [Branch tips and interface](#branch-tips-and-interface)
- [Walls and adaptive layer height](#walls-and-adaptive-layer-height)
- [Build-plate adhesion](#build-plate-adhesion)
- [Preferred branch angle](#preferred-branch-angle)
- [A practical tuning order](#a-practical-tuning-order)

## Choosing a tree style

Enable supports with [`enable_support`](enable_support.md) and set [`support_type`](support_type.md) to `tree(auto)` or `tree(manual)`. The tree style is then chosen with [`support_style`](support_style.md): Organic, Tree Slim, Tree Strong or Tree Hybrid. The `Default (Grid/Organic)` style also uses Organic for tree supports.

The style decides which of the tree keys are shown:

| Style family | Branch keys | Additional keys |
|---|---|---|
| Organic | [`tree_support_branch_angle_organic`](tree_support_branch_angle_organic.md), [`tree_support_branch_diameter_organic`](tree_support_branch_diameter_organic.md), [`tree_support_branch_distance_organic`](tree_support_branch_distance_organic.md) | [`tree_support_tip_diameter`](tree_support_tip_diameter.md), [`tree_support_top_rate`](tree_support_top_rate.md), [`tree_support_branch_diameter_angle`](tree_support_branch_diameter_angle.md), [`tree_support_angle_slow`](tree_support_angle_slow.md) |
| Tree Slim / Strong / Hybrid | [`tree_support_branch_angle`](tree_support_branch_angle.md), [`tree_support_branch_diameter`](tree_support_branch_diameter.md), [`tree_support_branch_distance`](tree_support_branch_distance.md) | [`tree_support_auto_brim`](tree_support_auto_brim.md), [`tree_support_brim_width`](tree_support_brim_width.md), [`tree_support_adaptive_layer_height`](tree_support_adaptive_layer_height.md) |

[`tree_support_wall_count`](tree_support_wall_count.md) is separate: it lives under Support → Advanced → Support wall loops and is not tied to a style.

## Branch angle, diameter and distance

These three keys describe the shape of a tree. They exist twice, once for Organic and once for the Slim/Strong/Hybrid family.

[`tree_support_branch_angle`](tree_support_branch_angle.md) (and [`tree_support_branch_angle_organic`](tree_support_branch_angle_organic.md)) is the maximum overhang angle a branch may make. A larger angle lets branches lean out and reach farther horizontally; a smaller angle keeps them more vertical and stable. The default is 40°, range 0-60°.

[`tree_support_branch_diameter`](tree_support_branch_diameter.md) (and [`tree_support_branch_diameter_organic`](tree_support_branch_diameter_organic.md)) is the starting diameter of the support nodes. Thicker branches are stronger and use more material; thinner branches are easier to remove but can bend or break. The default is 5 mm for Slim/Strong/Hybrid and 2 mm for Organic, maximum 10 mm.

[`tree_support_branch_distance`](tree_support_branch_distance.md) (and [`tree_support_branch_distance_organic`](tree_support_branch_distance_organic.md)) is the distance between neighboring tree nodes. A smaller distance creates more branches, each carrying less load; a larger distance creates fewer branches that must bridge farther. The default is 5 mm for Slim/Strong/Hybrid and 1 mm for Organic, maximum 10 mm.

The three interact. The distance decides how many branches start near the overhang, the angle decides how far each can lean, and the diameter decides how thick each is. For a given overhang, many short vertical branches (small distance, small angle) are stable but use more material; fewer, more slanted branches (large distance, large angle) save material but put more load on each branch and demand better cooling.

## Branch diameter angle

[`tree_support_branch_diameter_angle`](tree_support_branch_diameter_angle.md) controls how quickly branches thicken toward the bottom. At 0° the diameter stays uniform over the branch length; the default is 5° (range 0-15°). A small angle increases the stability of organic supports without making the whole tree heavy. It is part of the Organic key set.

## Branch tips and interface

[`tree_support_tip_diameter`](tree_support_tip_diameter.md) is the diameter of an Organic branch tip (default 0.8 mm). It sets how wide each branch meets the model: a smaller tip leaves a smaller contact mark and is easier to remove, while a larger tip spreads the load over more material.

[`tree_support_top_rate`](tree_support_top_rate.md), labelled Branch Density, controls the density of the structure that generates the branch tips (default 30%, minimum 5%). A higher value fills the tip area more densely and supports overhangs better, but makes the support harder to remove. If a dense interface is needed, the page recommends enabling top support interface layers instead of raising branch density — see [`support_interface_top_layers`](support_interface_top_layers.md) and [`support_top_z_distance`](support_top_z_distance.md).

## Walls and adaptive layer height

[`tree_support_wall_count`](tree_support_wall_count.md) sets the number of support wall loops around the branches, from 0 to 2; 0 means auto. More loops add more wall material around the branches.

[`tree_support_adaptive_layer_height`](tree_support_adaptive_layer_height.md) is visible for the Slim/Strong/Hybrid styles and is on by default, but in the current Snapmaker Orca version support layer planning does not read it. The actual adaptive support layers are controlled by [Independent support layer height](independent_support_layer_height.md): when it is off, support follows the object layers; when it is on, the space between contact layers is divided into equal support layers within the allowed layer-height limits. See the key page for the details.

## Build-plate adhesion

The brim controls belong to the Slim/Strong/Hybrid key set; Organic supports do not expose them.

[`tree_support_auto_brim`](tree_support_auto_brim.md) widens each branch on the first layer with a brim. The width is calculated per branch as half the branch height divided by its radius at the plate, so tall thin branches get a wider brim; a 40 mm tall branch with a 2 mm radius gets 10 mm. The brim is never less than 2 mm and is capped so that the branch and brim stay within 12 mm of the branch center. It is skipped when a raft is present. With Tree Hybrid, the brim is added to the branches only; parts printed as normal support use [`raft_first_layer_expansion`](raft_first_layer_expansion.md) instead.

[`tree_support_brim_width`](tree_support_brim_width.md) is the fixed brim width used when auto brim is off: the distance from the branch edge to the brim edge. The default is 3 mm; 0 disables the brim.

## Preferred branch angle

[`tree_support_angle_slow`](tree_support_angle_slow.md) is the angle branches prefer when the model does not force them elsewhere. The default is 25° (range 10-85°). A lower angle makes branches more vertical and stable; a higher angle makes them merge faster. It is part of the Organic key set.

## A practical tuning order

1. Choose the style first; it decides which keys below apply.
2. Set branch distance to control how many branches grow, then branch angle to control how far they lean, then branch diameter to set their thickness.
3. For Organic, add a little branch diameter angle if the tree looks unstable.
4. Tune the interface with tip diameter and branch density; prefer top interface layers over a very high branch density.
5. Add support wall loops if branches are still weak.
6. For Slim/Strong/Hybrid, use auto brim for tall thin branches; switch to a fixed brim width only when you need a specific size.
7. For Organic, use the preferred branch angle to trade stability against faster merging.
