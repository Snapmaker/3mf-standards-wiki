# counterbore_hole_bridging

> Location: Process → Quality → Bridging → Bridge Counterbore hole

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `counterbore_hole_bridging`.  
[Type](../../../general_settings/option_type.md#choice): `Choice`.  
[Default](../../../general_settings/option_type.md#default-value): `chbNone`.  
[Options](../../../general_settings/option_type.md#choice): `none, partiallybridge, sacrificiallayer`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--counterbore-hole-bridging=none`.  

When printing counterbore holes, the unsupported area can lead to sagging or poor surface quality. Also, the perimeters of the counterbore hole may not be printed correctly, leading to gaps or weak points in the structure.

This option creates bridges for counterbore holes, allowing them to be printed without support.  
Available modes include:

- **None:** No bridge is created.  
  ![bridge-counterbore-none](../../../images/bridging/bridge-counterbore-none.png)
- **Partially bridged:** Only a part of the unsupported area will be bridged, creating a supporting layer for the next layer.  
  ![bridge-counterbore-partially](../../../images/bridging/bridge-counterbore-partially.gif)
- **Sacrificial layer:** A full sacrificial bridge layer is created. This will close the counterbore hole, allowing the next layer to be printed without sagging. The sacrificial layer must be broken through after printing.  
  ![bridge-counterbore-sacrificial](../../../images/bridging/bridge-counterbore-sacrificial.png)
