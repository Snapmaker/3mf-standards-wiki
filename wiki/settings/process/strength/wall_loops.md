# wall_loops

> Location: Process → Strength → Walls → Wall loops

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Simple`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `wall_loops`.  
[Type](../../../general_settings/option_type.md#integer-float-percentage): `Integer`.  
[Default](../../../general_settings/option_type.md#default-value): `2`.  
[Range](../../../general_settings/option_type.md#range): `[0, 1000]`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--wall-loops=1`.  

"Wall loops" is the number of walls printed on each layer.  
Increasing the wall loops will:

- Enhance:
    - Layer adhesion
    - Strength
    - Rigidity
- Reduce infill ghosting
- Increase print time
