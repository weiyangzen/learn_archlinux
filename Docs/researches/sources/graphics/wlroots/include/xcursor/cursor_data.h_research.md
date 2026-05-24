# Research: sources/graphics/wlroots/include/xcursor/cursor_data.h

Source group: `group-022298-dec8644df90c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wlroots/include/xcursor/cursor_data.h`

**Purpose**
- Provides built-in fallback cursor assets as static compile-time data.
- Encodes pixel data (`cursor_data[]`) plus per-cursor metadata (`cursor_metadata[]`) so wlroots can supply core cursor shapes even without external theme files.

**Important symbols / configuration**
- `static const uint32_t cursor_data[]`:
  - Flat ARGB-like pixel buffer containing multiple cursor bitmaps concatenated.
  - Uses repeated values like `0x00000000`, `0xff000000`, `0xffffffff` (transparent/black/white-style mask+fill palette).
- `struct cursor_metadata` and `cursor_metadata[]`:
  - Fields: `name`, `width`, `height`, `hotspot_x`, `hotspot_y`, `offset`.
  - `offset` points into `cursor_data[]` for each cursor’s first pixel.
  - Contains legacy X cursor names (`left_ptr`, `xterm`, etc.) and freedesktop aliases (`default`, `pointer`, `text`, resize names), mapped to same offsets.

**Dependencies**
- Only standard headers: `<stddef.h>`, `<stdint.h>`.
- No runtime IO; pure static data consumed by xcursor-loading code elsewhere.

**Integration role**
- Likely used when theme lookup/parsing fails or to guarantee minimum cursor-name coverage.
- Alias entries enable compositor-facing name compatibility across toolkits/protocol naming conventions.

**Risks**
- Offset correctness is manual; any mismatch between metadata dimensions and data layout causes wrong rendering or out-of-bounds reads.
- `char *name` should be logically `const char *`; current type permits accidental mutation warnings/UB patterns.
- Huge inline blob is hard to audit and easy to break during edits.
- Implied pixel format/endian expectations must match consumers.

**Study notes**
- Verify how consumer computes pixel span (`width * height`) and applies `offset` units (pixels vs bytes).
- Check whether fallback name resolution picks first match and how duplicate aliases are prioritized.
- Confirm pixel format assumptions in renderer path (premultiplied alpha, endian handling).

---

## `sources/graphics/wlroots/include/xcursor/xcursor.h`

**Purpose**
- Public header for minimal xcursor API/types: describes cursor image/frame structures and theme-loading entry points.

**Important symbols / configuration**
- `struct xcursor_image`:
  - Frame-level data: `version`, `size` (nominal match size), actual `width/height`, hotspot (`xhot/yhot`), `delay` (animation ms), `pixels`.
- `struct xcursor_images`:
  - Cursor-level container: `nimage`, `images` (array of frame pointers), `name`.
- API:
  - `xcursor_images_destroy(struct xcursor_images *images)` for ownership cleanup.
  - `xcursor_load_theme(const char *theme, int size, void (*load_callback)(struct xcursor_images *, void *), void *user_data)` for loading all theme cursors via callback.

**Dependencies**
- `<stdint.h>` only; ABI-focused C header with opaque implementation behind it.

**Integration role**
- Bridge between compositor code and xcursor theme loader/parser.
- Supports static and animated cursors via multi-frame model (`nimage` + per-frame `delay`).
- Callback-based loader suggests streaming/iterative delivery of cursor entries rather than single aggregate return.

**Risks**
- Ownership/lifetime contracts are implicit in header; misuse can leak or double-free.
- `int size` and `int nimage` can invite signed/overflow edge cases if not validated internally.
- `char *name` and mutable `pixels` pointers expose mutation hazards unless callers treat them as read-only.
- No explicit thread-safety guarantees for loader callbacks.

**Study notes**
- Read implementation to confirm:
  - who allocates/frees `pixels`, `images[]`, and `name`;
  - callback call order and error behavior;
  - how `size` matching/fallback works across available cursor resolutions.

