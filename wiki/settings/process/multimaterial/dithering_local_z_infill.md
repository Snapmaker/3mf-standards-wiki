# dithering_local_z_infill

> Location: Process → Multimaterial → Color Mixing (Experimental) → Apply subdivision to infill

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `dithering_local_z_infill`.  
[Type](../../../general_settings/option_type.md#boolean): `Boolean`.  
[Default](../../../general_settings/option_type.md#default-value): `false`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--dithering-local-z-infill=1`.  

Experimental. When Subdivide Mix Layer is enabled, also apply the same subdivision to infill inside mixed-color areas.

This is enabled automatically with Subdivide Mix Layer. Turn it off to keep infill on the normal layer height.

It can improve internal color mixing, but may add toolchanges and affect infill behavior.
