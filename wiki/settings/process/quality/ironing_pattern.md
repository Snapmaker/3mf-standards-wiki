# ironing_pattern

> Location: Process → Quality → Ironing → Pattern

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `ironing_pattern`.  
[Type](../../../general_settings/option_type.md#choice): `Choice`.  
[Default](../../../general_settings/option_type.md#default-value): `ipRectilinear`.  
[Options](../../../general_settings/option_type.md#choice): `rectilinear, concentric`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--ironing-pattern=rectilinear`.  

The pattern that will be used when ironing. Usually, the best pattern is the one with the most efficient coverage of the surface.  

> [!TIP]
> See [Infill patterns reference](../../process/strength/infill_patterns_reference.md) for the pattern families and their trade-offs, including typical strengths and weaknesses.

The ironing patterns are:

- **[Concentric](../../process/strength/infill_patterns_reference.md)**
- **[Rectilinear](../../process/strength/infill_patterns_reference.md)**
