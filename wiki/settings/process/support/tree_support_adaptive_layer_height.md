# tree_support_adaptive_layer_height

> Location: Process → Support → Tree supports → Adaptive layer height

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Simple`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `tree_support_adaptive_layer_height`.  
[Type](../../../general_settings/option_type.md#boolean): `Boolean`.  
[Default](../../../general_settings/option_type.md#default-value): `1`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--tree-support-adaptive-layer-height=1`.  

Enabling this option means the height of tree support layer except the first will be automatically calculated.

This option is intended to let Snapmaker Orca calculate the height of every tree support layer above the first automatically, instead of copying the object layer height.

In the current Snapmaker Orca version, the option is defined, saved in the preset, and shown for the Tree Slim, Tree Strong and Tree Hybrid styles, but support layer planning does not read its value. The calculation described by the tooltip is controlled by [Independent support layer height](independent_support_layer_height.md); changing Adaptive layer height does not change the generated support.

How support layers are planned in this version:

- With Independent support layer height off (the default), each support layer copies the object layer at the same height, so an object printed with a variable layer height gets support layers with the same varying heights.
- With Independent support layer height on, the first support layer keeps the object's first-layer height and is never recalculated. Above it, every layer that carries a contact point is fixed, and the space between two fixed layers is divided into equal support layers no taller than the maximum layer height allowed for the support and support-interface filaments. Gaps shorter than the minimum layer height are skipped. The resulting support layers can sit between object layer boundaries.

The calculation uses the contact layers and the printer's [layer height limits](../../printer/extruder/max_layer_height.md), not branch geometry or collision areas.

The option is available only for tree supports, and only for the Tree Slim, Tree Strong and Tree Hybrid styles. Organic supports use their own layer scheme and do not show it; normal supports never use it.

Trade-offs: independent support layers let tall, simple parts of a tree use thicker layers and print faster. The interface keeps the number of layers set by [Top interface layers](support_interface_top_layers.md), but each of those layers can be thicker than an object layer, so the dense interface can become thicker than with object-aligned support. A prime tower requires all objects to use the same layer heights, so Independent support layer height is forced off when a prime tower is printed; support layers then follow the object layers again.
