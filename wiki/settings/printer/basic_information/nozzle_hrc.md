# nozzle_hrc

> Location: Printer → Basic information → Accessory → Nozzle HRC

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Develop`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `nozzle_hrc`.  
[Type](../../../general_settings/option_type.md#integer-float-percentage): `Integer`.  
[Default](../../../general_settings/option_type.md#default-value): `0`.  
[Unit](../../../general_settings/option_type.md#unit): `HRC`.  
[Range](../../../general_settings/option_type.md#range): `[0, 500]`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--nozzle-hrc=1`.  

The Nozzle Hardness ([Hardness Rockwell C](https://en.wikipedia.org/wiki/Rockwell_hardness_test)) value is used in Snapmaker Orca to validate nozzle compatibility with abrasive filaments and prevent nozzle damage during printing.

| Material          | Value |
|-------------------|-------|
| Disable Check     | 0     |
| Brass             | 2     |
| Stainless Steel   | 20    |
| Hardened Steel    | 55    |
| Tungsten Carbide  | 85    |
