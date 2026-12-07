# fuzzy_skin_mode

> Location: Process → Others → Fuzzy Skin → Fuzzy skin generator mode
> Also in this section: `fuzzy_skin` (each documented on its own page).

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Simple`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `fuzzy_skin_mode`.  
[Type](../../../general_settings/option_type.md#choice): `Choice`.  
[Default](../../../general_settings/option_type.md#default-value): `FuzzySkinMode::Displacement`.  
[Options](../../../general_settings/option_type.md#choice): `displacement, extrusion, combined`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--fuzzy-skin-mode=displacement`.  

Selects the method used to generate the fuzzy-skin pattern.

- **Displacement** — The classic method: the nozzle is shifted sideways from the original path to form the pattern. The texture is pronounced, but the shell is weaker (pores can open between the walls) and the extra nozzle movement adds mechanical stress and reduces print speed.
- **Extrusion** — The nozzle follows the original path and the extrusion amount is varied instead. There is no extra nozzle movement and no pores, but the pattern is about half as pronounced.
- **Combined** — Uses both methods together: the texture is as sharp as Displacement while the walls stay tighter and stronger, with roughly half the mechanical load and a speed between the two other modes.

Extrusion and Combined require the Arachne wall generator. If Arachne is not enabled, Snapmaker Orca asks you to either enable Arachne or switch back to Displacement.
