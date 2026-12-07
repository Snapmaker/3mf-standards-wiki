# infill_shift_step

> Location: Process → Strength → Infill → Infill shift step

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `infill_shift_step`.  
[Type](../../../general_settings/option_type.md#integer-float-percentage): `Float`.  
[Default](../../../general_settings/option_type.md#default-value): `0.4`.  
[Unit](../../../general_settings/option_type.md#unit): `mm`.  
[Range](../../../general_settings/option_type.md#range): `[0, 10]`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--infill-shift-step=1`.  

Cross Zag is a Zig Zag variant: the infill follows the same continuous zig-zag path, but each layer is shifted sideways by the **Infill shift step** distance, so successive layers interlock instead of stacking directly on top of each other.

See [Infill patterns reference](infill_patterns_reference.md) for the pattern family and trade-offs.
