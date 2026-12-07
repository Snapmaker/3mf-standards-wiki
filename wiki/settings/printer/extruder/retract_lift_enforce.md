# retract_lift_enforce

> Location: Printer → Extruder N → Z-Hop → On surfaces

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `retract_lift_enforce[extruder_idx]`.  
[Type](../../../general_settings/option_type.md#list-types): `Choice list`.  
[Default](../../../general_settings/option_type.md#default-value): `RetractLiftEnforceType ::rletAllSurfaces`.  
[Options](../../../general_settings/option_type.md#choice): `All Surfaces, Top Only, Bottom Only, Top and Bottom`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--retract-lift-enforce="All Surfaces"`.  

Enforce Z-Hop behavior. This setting is impacted by the above settings (Only lift Z above/below).
