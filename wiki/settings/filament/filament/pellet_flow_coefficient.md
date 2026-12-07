# pellet_flow_coefficient

> Location: Filament → Filament → Flow ratio and Pressure Advance → Pellet flow coefficient
> Visibility: Shown only when the printer preset has Pellet Modded Printer enabled.

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Simple`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `pellet_flow_coefficient`.  
[Type](../../../general_settings/option_type.md#list-types): `Float list`.  
[Default](../../../general_settings/option_type.md#default-value): `0.4157`.  
[Range](../../../general_settings/option_type.md#range): `≥ 0`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--pellet-flow-coefficient=1`.  

Pellet flow coefficient is empirically derived and allows for volume calculation on pellet printers.

It is a measure of the packing density of a particular pellet: the pellet's shape, material, and density determine how much material the feeding mechanism delivers per turn, and the coefficient can be derived empirically for a given printer and pellet. Internally, the coefficient is converted to an equivalent filament diameter, and all other volume calculations remain the same:

```text
filament_diameter = sqrt((4 * pellet_flow_coefficient) / PI)
```

The square root keeps the relationship between the coefficient and the extruded volume linear. A higher packing density means more material per turn, a higher coefficient, and behavior as if a filament with a larger diameter were used.
