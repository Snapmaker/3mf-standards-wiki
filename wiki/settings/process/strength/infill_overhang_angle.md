# infill_overhang_angle

> Location: Process → Strength → Infill → Lateral Honeycomb

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `infill_overhang_angle`.  
[Type](../../../general_settings/option_type.md#integer-float-percentage): `Float`.  
[Default](../../../general_settings/option_type.md#default-value): `60`.  
[Unit](../../../general_settings/option_type.md#unit): `°`.  
[Range](../../../general_settings/option_type.md#range): `[15, 75]`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--infill-overhang-angle=1`.  

Vertical honeycomb pattern with acceptable torsional stiffness, developed for low-density structures like wings. An improvement over Lateral Lattice, it offers the same performance at lower densities. This infill includes an **Infill overhang angle** parameter to improve the contact between layers and reduce the risk of delamination.

- **Strength**
    - **Horizontal (X-Y):** Normal-Low ![level-to-better-3](../../../images/misc/level-to-better-3.svg)
    - **Vertical (Z):** Normal-Low ![level-to-better-3](../../../images/misc/level-to-better-3.svg)
- **Density Calculation:**  % of  total infill volume
    - **Material Usage:** Normal ![level-to-worse-4](../../../images/misc/level-to-worse-4.svg)
    - **Print Time:** Normal-Low ![level-to-worse-3](../../../images/misc/level-to-worse-3.svg)
        - **Material/Time (Higher better):** Normal-High ![level-to-better-5](../../../images/misc/level-to-better-5.svg)
        - **Layer time Variability:** Possibly Noticeable
    - **Slicing Time:** Normal-Low ![level-to-worse-3](../../../images/misc/level-to-worse-3.svg)
    - **G-code Size:** Extra-Low ![level-to-worse-1](../../../images/misc/level-to-worse-1.svg)
- **Extra:**
    - **[Multiline](../../process/strength/fill_multiline.md):** [Yes](../../process/strength/infill_patterns_reference.md#multiline-infill)
        - **2 lines:** Print Time Low ![level-to-worse-2](../../../images/misc/level-to-worse-2.svg) (7% Faster over single line)
        - **3 lines:** Print Time Low ![level-to-worse-2](../../../images/misc/level-to-worse-2.svg) (10% Faster over single line)
    - **[Symmetric infill Y axis](../../process/strength/symmetric_infill_y_axis.md):** No
- **Applies to:**
    - **[Sparse Infill](../../process/strength/sparse_infill_density.md)**

![infill-top-lateral-honeycomb](../../../images/fill/infill-top-lateral-honeycomb.png)
