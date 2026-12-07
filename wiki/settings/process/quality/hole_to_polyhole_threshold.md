# hole_to_polyhole_threshold

> Location: Process → Quality → Precision → Polyholes
> Also in this section: `hole_to_polyhole`, `hole_to_polyhole_twisted` (each documented on its own page).

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `hole_to_polyhole_threshold`.  
[Type](../../../general_settings/option_type.md#boolean): `Float or Percentage`.  
[Default](../../../general_settings/option_type.md#default-value): `0.01`.  
[Unit](../../../general_settings/option_type.md#unit): `mm or %`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--hole-to-polyhole-threshold=1`.  

A polyhole is a technique used in FFF 3D printing to improve the accuracy of circular holes. Instead of modeling a perfect circle, the hole is represented as a polygon with a reduced number of flat sides. This simplification forces the slicer to treat each segment as a straight line, which prints more reliably. By carefully choosing the number of sides and ensuring the polygon sits on the outer boundary of the hole, you can produce openings that more closely match the intended diameter.

The detection margin controls how far the points of a hole may deviate from the fitted circle and still be recognized as circular. Enter it in millimeters, or as a percentage of the hole radius. A larger margin loosens detection, so holes whose outlines are only approximate (for example, coarse triangles exported by CAD software) can still be matched.

Only convex holes with more than eight points are considered. The same tolerance is used when matching a hole from one layer to the next, and a hole is converted only if it spans at least two layers or lies on the first layer. The setting is shown only while Convert holes to polyholes is enabled.

![PolyHoles](../../../images/precision/PolyHoles.png)

- Original implementation: [SuperSlicer Polyholes](https://github.com/supermerill/SuperSlicer/wiki/Polyholes)
- Idea and mathematics: [Hydraraptor](https://hydraraptor.blogspot.com/2011/02/polyholes.html)
