# Research: sources/desktop/qtbase/src/3rdparty/xcb/libxcb/xinput-device-class-sizeof.patch

Source group: `group-014084-cff57f16c7dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/3rdparty/xcb/libxcb/fixup-xinput-c.patch`

**Purpose**
- Normalizes `xinput.c` includes from local quoted headers to installed-style XCB headers (`<xcb/...>`), including `xcbext`, `xinput`, and `xfixes`.

**Important symbols/config**
- Header include changes:
- `#include <xcb/xcbext.h>`
- `#include <xcb/xinput.h>`
- `#include <xcb/xfixes.h>`
- Keeps `ALIGNOF(...)` macro usage unchanged.

**Dependencies**
- Depends on XCB public header layout (`xcb/` include prefix) rather than same-directory generated headers.
- Implicitly ties build behavior to include path configuration for XCB headers.

**Integration role**
- Acts as a build/packaging compatibility fix in Qt’s vendored `libxcb` copy, likely to match how Qt integrates system or staged XCB headers.

**Risks**
- If the build expects local generated headers (not installed-style paths), this can break include resolution.
- Potential mismatch if header versions in include path differ from expected generated source version.

**Study notes**
- Verify qmake/CMake include directories for `src/3rdparty/xcb/libxcb`.
- Check whether this patch is paired with a “use system xcb protocol headers” strategy elsewhere in the tree.

---

## `sources/desktop/qtbase/src/3rdparty/xcb/libxcb/touchpad-gestures-c.patch`

**Purpose**
- Adds missing XInput gesture-class iterator helpers and gesture-class payload handling in device-class (de)serialization paths.

**Important symbols/config**
- New iterator functions:
- `xcb_input_gesture_class_next(...)`
- `xcb_input_gesture_class_end(...)`
- Serialization buffer capacity increased:
- `struct iovec xcb_parts[24]` → `xcb_parts[26]`
- New gesture handling branches in:
- `xcb_input_device_class_data_serialize(...)`
- `xcb_input_device_class_data_unpack(...)`
- Condition keyed by `XCB_INPUT_DEVICE_CLASS_TYPE_GESTURE`.
- Handles fields:
- `_aux->gesture.num_touches`
- `_aux->gesture.pad2`

**Dependencies**
- Relies on gesture-related types/constants already defined in `xcb/xinput.h`.
- Uses existing alignment/padding scheme (`ALIGNOF`, `xcb_pad`, block length accounting).

**Integration role**
- Enables correct traversal and marshaling/unmarshaling of gesture device class data in bundled XCB code, which is relevant for touchpad/gesture-capable input stacks.

**Risks**
- Manual size/accounting edits are error-prone; wrong iovec count or alignment can corrupt request/reply parsing.
- Gesture branch correctness depends on protocol struct definitions matching this code generation snapshot.

**Study notes**
- Cross-check against upstream `libxcb` generated `xinput.c` for XI2 gesture class support.
- Validate with runtime tests on gesture-capable devices (multi-touch touchpad).

---

## `sources/desktop/qtbase/src/3rdparty/xcb/libxcb/xinput-device-class-sizeof.patch`

**Purpose**
- Simplifies/fixes `xcb_input_device_class_sizeof(...)` to return protocol length directly from header units.

**Important symbols/config**
- Replaces manual buffer walking/alignment logic with:
- `return (_aux->len * 4);`
- Function affected:
- `xcb_input_device_class_sizeof(const void *_buffer)`

**Dependencies**
- Depends on protocol convention that `len` is expressed in 4-byte units.
- Assumes `xcb_input_device_class_t`’s `len` field is reliable for all class variants.

**Integration role**
- Prevents drift between hand-computed size logic and protocol-defined record length; likely fixes parsing issues for newer/variable class payloads.

**Risks**
- If malformed input contains bad `len`, function now trusts it directly.
- Any callers previously (implicitly) benefiting from recomputation sanity may now behave differently on corrupted buffers.

**Study notes**
- This aligns with typical X11/XCB wire-size semantics; compare with other `*_sizeof` helpers using `len * 4`.
- Useful to audit adjacent parsing paths for consistent trust/validation of wire `len` fields.

