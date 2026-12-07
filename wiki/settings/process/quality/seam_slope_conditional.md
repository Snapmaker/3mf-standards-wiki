# seam_slope_conditional

> Location: Process → Quality → Seam → Conditional scarf joint
> Also in this section: `seam_slope_type`, `scarf_angle_threshold`, `scarf_overhang_threshold`, `scarf_joint_speed`, `seam_slope_start_height`, `seam_slope_entire_loop`, `seam_slope_min_length`, `seam_slope_steps`, `scarf_joint_flow_ratio`, `seam_slope_inner_walls` (each documented on its own page).

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `seam_slope_conditional`.  
[Type](../../../general_settings/option_type.md#boolean): `Boolean`.  
[Default](../../../general_settings/option_type.md#default-value): `false`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--seam-slope-conditional=1`.  

Apply scarf joints only to smooth perimeters where traditional seams do not conceal the seams at sharp corners effectively.

For the shared background on scarf joints, see [seam_slope_type.md](seam_slope_type.md#scarf-joint-seam).
