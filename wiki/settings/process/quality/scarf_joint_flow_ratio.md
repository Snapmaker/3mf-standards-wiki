# scarf_joint_flow_ratio

> Location: Process → Quality → Seam → Scarf joint flow ratio
> Also in this section: `seam_slope_type`, `seam_slope_conditional`, `scarf_angle_threshold`, `scarf_overhang_threshold`, `scarf_joint_speed`, `seam_slope_start_height`, `seam_slope_entire_loop`, `seam_slope_min_length`, `seam_slope_steps`, `seam_slope_inner_walls` (each documented on its own page).

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Develop`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `scarf_joint_flow_ratio`.  
[Type](../../../general_settings/option_type.md#integer-float-percentage): `Float`.  
[Default](../../../general_settings/option_type.md#default-value): `1`.  
[Range](../../../general_settings/option_type.md#range): `≤ 2`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--scarf-joint-flow-ratio=1`.  

This factor affects the amount of material for scarf joints.

For the shared background on scarf joints, see [seam_slope_type.md](seam_slope_type.md#scarf-joint-seam).
