# infill_rotation_reference

← [Process settings overview](../process_overview.md)

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

The infill rotation template is a compact text language for setting the infill angle layer by layer. It drives two keys: [`sparse_infill_rotate_template`](sparse_infill_rotate_template.md) for sparse infill and [`solid_infill_rotate_template`](solid_infill_rotate_template.md) for solid infill. The key pages hold the metadata and the per-key notes; this page explains the shared syntax.

## Contents

- [Where it applies](#where-it-applies)
- [Instruction grammar](#instruction-grammar)
- [Angles and percentages](#angles-and-percentages)
- [Joint signs](#joint-signs)
- [Runtime markers](#runtime-markers)
- [Range counts and length modifiers](#range-counts-and-length-modifiers)
- [Constant-layer forms](#constant-layer-forms)
- [Quick examples](#quick-examples)
- [Notes and limits](#notes-and-limits)

## Where it applies

`sparse_infill_rotate_template` rotates the sparse infill inside a part. `solid_infill_rotate_template` rotates solid infill, which covers top surfaces, bottom surfaces and internal solid areas. The two keys are independent: one template does not affect the other kind of infill.

While a template is not empty, it replaces the matching direction setting: `infill_direction` for sparse infill and `solid_infill_direction` for solid infill. The overridden direction field is greyed out in the settings. An empty template disables the template and lets the direction setting apply again.

A template also replaces the pattern's own layer-to-layer alternation. For example, Rectilinear normally flips its line direction by 90° between layers; with a template, the angle on each layer comes from the template instead.

## Instruction grammar

An instruction sets an angle, or turns to a new angle over a range of layers or a height. A template is a list of instructions separated by commas; instructions that contain metalanguage symbols may also be separated by spaces. Plain angle lists such as `0, 90` must use commas.

```text
[±]α[*ℤ | !]
[±]α[*ℤ | !]joint[-]count[length]
```

Square brackets mark optional parts. The first form sets an angle for one layer. The second form turns over a range: `joint` is one of the signs in the table below, `count` is a number of layers, and `length` is one of the length suffixes. If the template contains no metalanguage symbols, the whole value is read as a plain comma-separated angle list and repeated cyclically.

## Angles and percentages

- `α` — absolute angle in degrees, measured from the X axis. Use 0 to 360; 360 is the same as 0.
- `α%` — angle as a percentage of a full turn: `25%` = 90°, `50%` = 180°, `100%` = 360°.
- `+α` — relative counterclockwise change from the running angle.
- `-α` — relative clockwise change from the running angle. A leading minus always means relative, even inside a list, so absolute angles are written as 0 to 360.
- In a range instruction, the angle is the value reached at the end of the range.

Absolute instructions reset the running angle; relative instructions add to it. For example, `0, +30, +90` gives 0°, 30°, 120°, then repeats.

The running angle starts at 0° (the X axis). It is not offset by the direction setting, so a template `+10` starts at 10°, not at the direction value plus 10°.

## Joint signs

The sign after the angle decides how the angle moves over the range.

| Sign | Effect |
|---|---|
| `/` | Linear: rotate smoothly from the start angle to the end angle. |
| `#` | Step at the end: apply the end angle for the whole range. |
| `#-` | Step at the start: keep the start angle for the whole range. Write the minus before the count, for example `+22.5#-50%`. |
| `\|` | Step in the middle: apply the middle angle for the whole range. |
| `N` / `n` | Vertical sine wave; `n` is the lazy (half-amplitude) variant. |
| `Z` / `z` | Horizontal sine wave; `z` is the lazy (half-amplitude) variant. |
| `L` / `l` | Quarter circle, horizontal to vertical / vertical to horizontal. |
| `U` / `u-` | Squared easing / inverse squared easing. |
| `Q` / `q-` | Cubic easing / inverse cubic easing. |
| `$` | Arcsine easing. |
| `~` | Random angle within the range. |
| `^` | Pseudorandom angle around the middle of the range. |

Examples: `+22.5/50%`, `+22.5#50%`, `+22.5#-50%`, `+22.5|50%`.

## Runtime markers

- `*` — dummy instruction. It sets the running angle without processing a layer; use it to set an initial angle before a group of relative instructions.
- `*ℤ` — repeat the instruction ℤ times. ℤ is an integer, for example `10*3`.
- `!` — one-time instruction. It runs once and is skipped when the template repeats.

Examples:

- `5, 10*, +20` → 5°, 30°, 5°, 30°, ...
- `5, 10*3, +20` → 5°, 10°, 10°, 10°, 30°, 5°, ...
- `5, 10!, +20` → 5°, 10°, 30°, 5°, 25°, ...

## Range counts and length modifiers

After a joint, a plain number is a layer count:

- `+45/10` — linear 45° turn over 10 layers.
- `+45/-10` — the same turn in reverse: starts at the end angle and finishes at the start angle.
- `+45/10#` — linear turn over 10 times the configured layer height.
- `+45/1cm` — linear turn over one centimeter.

A `-` before the count reverses the range for every joint type. The range ends at the nearest layer at or below the requested height.

Length suffixes:

| Suffix | Length |
|---|---|
| `mm` | millimeters |
| `cm` | centimeters |
| `m` | meters |
| `'` | feet |
| `"` | inches |
| `#` | the configured layer height multiplied by the number |
| `%` | percentage of the model height |

Examples: `+30/50%`, `+45/10#`, `-50%Z1cm`.

## Constant-layer forms

`B` and `T` use the Bottom shell layers and Top shell layers counts. They can stand alone as an instruction to hold the current angle for that many layers:

- `B!, +30` — hold the bottom shell layers at the starting angle once, then rotate 30° per layer.
- `+30/1cm, T` — turn linearly 30° over one centimeter, then hold the top shell layers.

## Quick examples

| Template | Result |
|---|---|
| `0` | 0° on every layer. |
| `0, 90` | Alternate 0° and 90° each layer. |
| `+90` | Rotate 90° counterclockwise each layer: 90°, 180°, 270°, 0°, ... |
| `+45` | Rotate 45° counterclockwise each layer. |
| `+30/50%` | Linear 30° turn over half the model height; the turn repeats in the second half. |
| `+45/10#` | Linear 45° turn over 10 configured layer heights; repeats. |
| `+15#10` | Apply +15° and hold it for 10 layers; add another +15° every 10 layers. |
| `B!, +30` | Hold the bottom shell layers at the start angle once, then rotate 30° per layer. |
| `+22.5#-50%` | Keep the start angle for half the model height; the next range starts 22.5° further. |
| `-50%Z1cm` | Rotate 180° clockwise over one centimeter with a horizontal sine. |
| `+360~100%` | Random angle on every layer. |

## Notes and limits

- The template repeats from the start after its last instruction.
- The template changes direction only; it does not change density, pattern or line width.
- Not every pattern follows the template:
    - Sparse infill: Rectilinear, Line, Zig Zag, Cross Zag and Locked Zag are treated as safe. Using the template with any other sparse pattern shows a warning.
    - Solid infill: not every solid infill pattern supports rotation; check the layer preview.
- `sparse_infill_rotate_template` is shown when sparse infill density is above 0.
- Range lengths are snapped to layer boundaries, so an adaptive layer height can make the actual range shorter than the requested height.
