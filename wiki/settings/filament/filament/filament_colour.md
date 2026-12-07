# filament_colour

> Location: Filament → Filament → Basic information → Color
> Visibility: not shown in the Filament tab; edit it through the color swatch of the filament list in the Prepare view (see below).

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `filament_colour`.  
[Type](../../../general_settings/option_type.md#list-types): `Text list`.  
[Default](../../../general_settings/option_type.md#default-value): `#F2754E`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--filament-colour=value`.  

Sets the color of each filament slot. The value is one `#RRGGBB` color string per slot. It is a visual aid in the UI and in the 3D preview; it does not affect slicing.

## Where to edit

The filament list in the left panel of the prepare view has one row per filament slot. The color swatch at the start of each row is this key; clicking it opens the color picker, which supports the color library and multi-color/gradient display and falls back to the system color picker when no color-library entry matches.

Changes take effect per project and per slot: the color belongs to the slot in the current project, not to the filament preset.

## Purpose and relations

- Visual aid only: the 3D preview renders each slot's model color from it.
- The values are saved with the project in the 3MF file and written per slot to the G-code as a comment: `; filament_colour = #F4E2C1;#00C1AE;...`
- Difference from [`default_filament_colour`](default_filament_colour.md): the latter is the preset's default color (Basic information section); this key is the color actually in effect per slot in the current project, initialized from the preset value when loading.
- Multi-color and gradient display is a software feature: `filament_colour` is the slot's physical color, while the dual-color/gradient display colors are configured separately.

<!-- TODO: AMS slot syncing, color-library matching rules -->
