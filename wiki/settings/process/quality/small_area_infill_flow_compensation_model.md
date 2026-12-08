# small_area_infill_flow_compensation_model

> Location: Process → Quality → Walls and surfaces → Small area flow compensation
> Also in this section: `small_area_infill_flow_compensation` (each documented on its own page).

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `small_area_infill_flow_compensation_model`.  
[Type](../../../general_settings/option_type.md): Text list.  
[Default](../../../general_settings/option_type.md#default-value): `["0,0", "\n0.2,0.4444", "\n0.4,0.6145", "\n0.6,0.7059", "\n0.8,0.7619", "\n1.5,0.8571", "\n2,0.8889", "\n3,0.9231", "\n5,0.9520", "\n10,1"]`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--small-area-infill-flow-compensation-model=1`.  

Enables adaptive flow control for small infill areas.
This feature helps address extrusion problems that often occur in small regions of solid infill, such as the tops of narrow letters or fine features.  
In these cases, standard extrusion flow may be too much for the available space, leading to over-extrusion or poor surface quality.

![flow-compensation-model](../../../images/wall-order/flow-compensation-model.png)

It works by dynamically adjusting the extrusion flow based on the length of the extrusion path, ensuring more precise material deposition in small spaces.

The compensation only applies to internal solid infill, top surfaces and first layer bottom surfaces, and only when that surface uses the [Rectilinear](../../process/strength/infill_patterns_reference.md), [Aligned Rectilinear](../../process/strength/infill_patterns_reference.md), [Monotonic](../../process/strength/infill_patterns_reference.md) or [Monotonic line](../../process/strength/infill_patterns_reference.md) pattern.

This is a native implementation of @Alexander-T-Moss's [Small Area Flow Compensation](https://github.com/Alexander-T-Moss/Small-Area-Flow-Comp).
