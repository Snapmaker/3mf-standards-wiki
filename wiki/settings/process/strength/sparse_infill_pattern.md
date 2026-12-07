# sparse_infill_pattern

> Location: Process → Strength → Infill → Sparse Infill Pattern

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Simple`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `sparse_infill_pattern`.  
[Type](../../../general_settings/option_type.md#choice): `Choice`.  
[Default](../../../general_settings/option_type.md#default-value): `ipCrossHatch`.  
[Options](../../../general_settings/option_type.md#choice): `rectilinear, alignedrectilinear, zigzag, crosszag, lockedzag, line, grid, triangles, tri-hexagon, cubic, adaptivecubic, quartercubic, supportcubic, lightning, honeycomb, 3dhoneycomb, lateral-honeycomb, lateral-lattice, crosshatch, tpmsd, tpmsfk, gyroid, concentric, hilbertcurve, archimedeanchords, octagramspiral`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--sparse-infill-pattern=rectilinear`.  

Selects the pattern used for sparse infill, the internal structure printed inside the part. The available patterns are listed in the Options line above and match the choices shown in the Snapmaker Orca user interface.

Infill density and the pattern work together: the pattern defines the shape of the infill lines, while density controls how much of the internal volume they fill. Different patterns give different strength, flexibility, print time, and material usage at the same density.

See [Infill patterns reference](infill_patterns_reference.md) for the pattern families, their trade-offs, and related settings.
