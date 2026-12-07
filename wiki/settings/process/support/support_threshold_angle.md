# support_threshold_angle

> Location: Process → Support → Support → Threshold angle

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Simple`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `support_threshold_angle`.  
[Type](../../../general_settings/option_type.md#integer-float-percentage): `Integer`.  
[Default](../../../general_settings/option_type.md#default-value): `30`.  
[Unit](../../../general_settings/option_type.md#unit): `°`.  
[Range](../../../general_settings/option_type.md#range): `[1, 90]`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--support-threshold-angle=1`.  

Support will be generated for overhangs whose slope angle is below the threshold. The smaller this value is, the steeper the overhang that can be printed without support.  
If set to `0`, normal supports use the [Threshold overlap](support_threshold_overlap.md) instead, while tree supports use 30°.
