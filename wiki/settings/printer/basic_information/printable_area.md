# printable_area

> Location: Printer → Basic information → Printable space → Printable area

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `printable_area`.  
[Type](../../../general_settings/option_type.md#list-types): `Point list`.  
[Default](../../../general_settings/option_type.md#default-value): `0×0, 200×0, 200×200, 0×200`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--printable-area=value`.  

## Printable area (Bed Shape)

Defines the printable area on the print bed.

### Shape

Shape of the printable area on the print bed.

- Rectangular: Standard rectangular print bed.
- Circular: Circular print bed.
- Custom: Custom shape defined by STL file.

### Settings

- Size: Size in X and Y of the rectangular plate.
- Origin: Distance of the 0,0 G-code coordinate from the front left corner of the rectangle.

### Texture

SVG or PNG texture image file to be used as a background for the print bed in the 3D view.

### Model

STL file defining the custom shape of the print bed.
