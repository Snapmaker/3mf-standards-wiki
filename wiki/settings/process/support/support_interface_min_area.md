# support_interface_min_area

> Location: Process → Support → Advanced → Minimum Support Contact Area

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `support_interface_min_area`.  
[Type](../../../general_settings/option_type.md#integer-float-percentage): `Float`.  
[Default](../../../general_settings/option_type.md#default-value): `0.25`.  
[Unit](../../../general_settings/option_type.md#unit): `mm²`.  
[Range](../../../general_settings/option_type.md#range): `≥ 0`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--support-interface-min-area=1`.  

Lower values generate more support contact surfaces.

The value is an area threshold in mm² applied to the overhang region that needs support — the projected region where the support would meet the model. The software measures each overhang region on each layer separately; the size of the support column below it does not matter.

For tree supports:

- With the Tree Slim, Tree Strong and Tree Hybrid styles, a region larger than the value gets the [top interface layers](support_interface_top_layers.md). A region at or below the value is supported without a dense interface: the tree branches reach the model directly. In Tree Hybrid, the overhang areas supported by polygon columns keep their interface and are not affected by the value.
- With the Organic style, the value controls how far the interface is built. The interface stack is extended downward only while the overhang area that remains on the next lower layer is at least the value; when it drops below, the interface stops and tree tips support the model directly. The value also decides whether a branch tip is turned into interface: the round area where the tip meets the model must be larger than the value.

Because the test is applied per region, lowering the value lets more and smaller contact regions qualify, so more of the model-support contact is covered by a dense interface. Raising it restricts the dense interface to large, flat overhangs and leaves small ones as plain support. `0` removes the area filter: no region is excluded because of its size.

[Top interface layers](support_interface_top_layers.md) must be greater than `0`; with no top interface layers the value has no effect. [Interface pattern](support_interface_pattern.md) and [Interface spacing](support_interface_spacing.md) only decide how a qualifying interface is printed, and [bottom interface layers](support_interface_bottom_layers.md) are not filtered by this value.

Normal (non-tree) supports generate their interface without this area test, and the field is hidden when normal supports are selected.

> [!NOTE]
> When top interface layers are above `0` and [Top Z distance](support_top_z_distance.md) is `0` (direct contact, intended for soluble interfaces), every tree contact gets an interface and the area test is bypassed. With the Slim, Strong and Hybrid styles, very small pointed overhang fragments (under 4 mm²) are otherwise supported without an interface, even when the value is `0`.
