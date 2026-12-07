# wall_generator

> Location: Process → Quality → Wall generator → Wall Generator

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `wall_generator`.  
[Type](../../../general_settings/option_type.md#choice): `Choice`.  
[Default](../../../general_settings/option_type.md#default-value): `PerimeterGeneratorType::Arachne`.  
[Options](../../../general_settings/option_type.md#choice): `classic, arachne`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--wall-generator=classic`.  

The Wall Generator defines how the outer and inner walls (perimeters) of the model are printed.

- [Wall transitioning threshold angle](wall_transition_angle.md)
- [Wall transitioning filter margin](wall_transition_filter_deviation.md)
- [Wall transitioning length](wall_transition_length.md)
- [Wall distribution count](wall_distribution_count.md)
- [Minimum wall width](min_bead_width.md)
    - [First layer minimum wall width](initial_layer_min_bead_width.md)
- [Minimum feature size](min_feature_size.md)
- [Minimum wall length](min_length_factor.md)

> [!TIP]
> See the [Wall generator reference](wall_generator_reference.md) for a comparison of Classic and Arachne and for how the Arachne tuning keys interact.
