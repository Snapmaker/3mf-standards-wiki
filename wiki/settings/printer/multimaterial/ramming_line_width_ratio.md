# ramming_line_width_ratio

> Location: Printer → Multimaterial → Wipe tower → Ramming line width ratio

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

---

[Mode](../../../general_settings/option_mode.md): `Advanced`.  
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `ramming_line_width_ratio`.  
[Type](../../../general_settings/option_type.md#integer-float-percentage): `Float`.  
[Default](../../../general_settings/option_type.md#default-value): `2.0`.  
[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--ramming-line-width-ratio=1`.  

Ramming is the purge step in which the outgoing filament is extruded into the wipe tower during a tool change. This option sets the width of those ramming lines as a multiple of the wipe tower's normal line width. The resulting width is:

`ramming line width = ramming_line_width_ratio × nozzle diameter × 1.25`

The fixed factor `1.25` is the wipe tower's base line-width factor, so a ratio of `1.0` gives the same line width as an ordinary wipe-tower line. With the default `2.0`, ramming lines are twice that width. For a 0.4 mm nozzle:

| Ratio | Ramming line width |
|---|---|
| `1.0` | 0.5 mm |
| `2.0` (default) | 1.0 mm |
| `3.0` | 1.5 mm |

The ramming volume itself comes from the filament's [multi-tool ramming volume](../../filament/multimaterial/filament_multitool_ramming_volume.md), so this ratio does not change how much material is purged. It changes how that volume is laid out: a larger value produces fewer, wider ramming lines; a smaller value produces more, narrower lines. The spacing between ramming lines also follows the line width.

> [!NOTE]
> On single-extruder multi-material printers the ramming line width is taken from [Ramming parameters](../../filament/multimaterial/filament_ramming_parameters.md) instead, and this ratio is not used.
