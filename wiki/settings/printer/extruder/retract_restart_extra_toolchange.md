# retract_restart_extra_toolchange

> Location: Printer → Extruder N → Retraction when switching material → Retraction When Switching Materials

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `retract_restart_extra_toolchange[extruder_idx]`.  
[Type](../../../general_settings/option_type.md#list-types): `Float list`.  
[Default](../../../general_settings/option_type.md#default-value): `0`.  
[Unit](../../../general_settings/option_type.md#unit): `mm`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--retract-restart-extra-toolchange=1`.  

Retraction settings specifically for material changes during tool changes in multi-material prints.

For the related experimental long-retraction-on-cut feature, see [long_retractions_when_cut.md](long_retractions_when_cut.md).
