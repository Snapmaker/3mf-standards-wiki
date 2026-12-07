# preheat_time

> Location: Process → Multimaterial → Ooze prevention → Preheat time

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `preheat_time`.  
[Type](../../../general_settings/option_type.md#integer-float-percentage): `Float`.  
[Default](../../../general_settings/option_type.md#default-value): `30.0`.  
[Unit](../../../general_settings/option_type.md#unit): `s`.  
[Range](../../../general_settings/option_type.md#range): `[0, 120]`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--preheat-time=1`.  

To reduce the waiting time after tool change, Orca can preheat the next tool while the current tool is still in use. This setting specifies the time in seconds to preheat the next tool. Orca will insert an M104 command to preheat the tool in advance.
