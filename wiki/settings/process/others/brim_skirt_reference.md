# brim_skirt_reference

← [Process settings overview](../process_overview.md)

> [!IMPORTANT]
> **Documentation status: Draft. Not yet reviewed by technical writers.**
> Applies to Snapmaker Orca 2.4.x. If this page disagrees with the software, the software's actual behavior takes precedence.

Brim and skirt both print extra lines around the first layer, but they do different jobs. A brim is attached to the model and fights warping; a skirt is detached and primes the nozzle. This page explains how the Brim and Skirt groups interact, when to use which, and how the brim-ear variants fit in. Each key still has its own page.

## Contents

- [Brim versus skirt](#brim-versus-skirt)
- [Brim type](#brim-type)
- [Brim size and gap](#brim-size-and-gap)
- [Brim ears](#brim-ears)
- [Skirt](#skirt)
- [Draft shield](#draft-shield)
- [A practical tuning order](#a-practical-tuning-order)

## Brim versus skirt

| Feature | Attached to model | Main purpose | Removal |
|---|---|---|---|
| Brim | Yes | Increase first-layer contact and resist warping | Cut/peel after printing |
| Skirt | No | Prime the nozzle, check first-layer flow | Discard |
| Draft shield | No (tall skirt) | Protect the part from drafts | Remove after printing |

Use a brim when the part has a small footprint, sharp corners or a material prone to warping. Use a skirt when the machine needs priming or a first-layer visual check; it does not add adhesion.

## Brim type

[`brim_type`](brim_type.md) selects the brim shape:

| Value | Behavior |
|---|---|
| `auto_brim` | Automatic brim around the object |
| `brim_ears` | Ears are generated automatically at corners/weak spots |
| `painted` | Ears are placed manually with the Brim Ears painting tool |
| `outer_only` | Brim only on the outside contour |
| `inner_only` | Brim only inside holes |
| `outer_and_inner` | Brim on both outer contour and holes |
| `no_brim` | No brim |

`auto_brim` is the normal choice. Use `painted` when only a few corners need help; the ear positions and sizes are then controlled by painting, not by automatic detection.

## Brim size and gap

- [`brim_width`](brim_width.md) sets how far the brim extends from the object. `0` disables the brim even if a brim type is selected. Wider brims add adhesion and material use.
- [`brim_object_gap`](brim_object_gap.md) is the gap between the innermost brim line and the object. A small gap keeps the brim attached; a larger gap makes removal easier but weakens the connection.

For `brim_ears` (automatic ears), `brim_width` is used as the ear radius on current builds. For `painted`, the ear size is controlled in the painting tool.

## Brim ears

Brim ears are local patches instead of a full loop. They are useful for small contact points, thin corners and parts where a full brim is hard to remove.

- Automatic ears: set `brim_type` to `brim_ears`; [`brim_ears_max_angle`](brim_ears_max_angle.md) and [`brim_ears_detection_length`](brim_ears_detection_length.md) decide which corners qualify.
- Painted ears: set `brim_type` to `painted` and place ears with the Brim Ears tool. The tool only works on a single object and warns when the type is not `painted`.
- Ear size: automatic ears use `brim_width` as radius; painted ears use the tool's `Head diameter`.

## Skirt

- [`skirt_loops`](skirt_loops.md): number of loops. `0` disables the skirt; more loops improve priming and give a larger buffer.
- [`skirt_height`](skirt_height.md): number of layers. Usually `1` for priming; taller values approach a draft shield.
- [`skirt_distance`](skirt_distance.md): distance from the skirt to the brim or object. Increase it if the skirt would collide with a brim or support.
- [`min_skirt_length`](min_skirt_length.md): minimum extruded length. Non-zero values help when the printer has no prime line; the slicer may add loops to reach the length.

The skirt is printed outside the brim when both are present, so `skirt_distance` is measured from the brim, not the object.

## Draft shield

[`draft_shield`](draft_shield.md) turns the skirt into a tall wall around the part. It is mainly for open-frame printers and materials sensitive to drafts (ABS/ASA). When enabled, the shield height follows the tallest object on the plate; when disabled, [`skirt_height`](skirt_height.md) applies.

## A practical tuning order

1. Choose `brim_type`: `auto_brim` for general adhesion, `brim_ears`/`painted` for local help, `no_brim` when adhesion is already good.
2. Set `brim_width` (or ear radius) and `brim_object_gap`.
3. If ears are used, tune `brim_ears_max_angle` and `brim_ears_detection_length`.
4. Add a skirt for priming if needed: `skirt_loops`, `skirt_distance`, `skirt_height`.
5. Only enable `draft_shield` when drafts are a known problem; it costs material and print time.

## Related settings

- [Brim type](brim_type.md)
- [Brim width](brim_width.md)
- [Brim-object gap](brim_object_gap.md)
- [Brim ears max angle](brim_ears_max_angle.md)
- [Brim ears detection length](brim_ears_detection_length.md)
- [Skirt loops](skirt_loops.md)
- [Skirt height](skirt_height.md)
- [Skirt distance](skirt_distance.md)
- [Minimum skirt length](min_skirt_length.md)
- [Draft shield](draft_shield.md)
