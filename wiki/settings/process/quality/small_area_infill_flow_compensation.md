# small_area_infill_flow_compensation

> Location: Process → Quality → Walls and surfaces → Small area flow compensation
> Also in this section: `small_area_infill_flow_compensation_model` (each documented on its own page).

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `small_area_infill_flow_compensation`.  
[Type](../../../general_settings/option_type.md): Boolean.  
[Default](../../../general_settings/option_type.md#default-value): `false`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--small-area-infill-flow-compensation=1`.  

Enables adaptive flow control for small infill areas.
This feature helps address extrusion problems that often occur in small regions of solid infill, such as the tops of narrow letters or fine features.  
In these cases, standard extrusion flow may be too much for the available space, leading to over-extrusion or poor surface quality.

![flow-compensation-model](../../../images/wall-order/flow-compensation-model.png)

It works by dynamically adjusting the extrusion flow based on the length of the extrusion path, ensuring more precise material deposition in small spaces.

The compensation only applies to internal solid infill, top surfaces and first layer bottom surfaces, and only when that surface uses the [Rectilinear](../../process/strength/infill_patterns_reference.md), [Aligned Rectilinear](../../process/strength/infill_patterns_reference.md), [Monotonic](../../process/strength/infill_patterns_reference.md) or [Monotonic line](../../process/strength/infill_patterns_reference.md) pattern.

This is a native implementation of @Alexander-T-Moss's [Small Area Flow Compensation](https://github.com/Alexander-T-Moss/Small-Area-Flow-Comp).
