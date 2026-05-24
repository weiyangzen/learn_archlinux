# Research: sources/desktop/qtbase/src/3rdparty/xcb/include/xcb/touchpad-gestures-h.patch

Source group: `group-014083-96e96981ee58`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/3rdparty/xcb/include/xcb/fixup-xinput-h.patch`

**Purpose**
- Adjusts `xinput.h` include style from local quotes to system-style XCB paths.
- Likely ensures the vendored header resolves against canonical installed XCB header layout (`xcb/...`) instead of sibling-relative files.

**Important symbols/configuration**
- Replaces:
  - `#include "xcb.h"` → `#include <xcb/xcb.h>`
  - `#include "xfixes.h"` → `#include <xcb/xfixes.h>`
- No protocol constants or structs changed; this is purely include-path behavior.

**Dependencies**
- Depends on headers being available at `xcb/xcb.h` and `xcb/xfixes.h`.
- Tightens coupling to standard XCB include tree conventions.

**Integration role**
- Packaging/portability fix for Qt’s bundled `3rdparty/xcb` headers.
- Reduces ambiguity when building in environments where include search order or local header shadows are problematic.

**Risks**
- Build break risk if include paths do not expose `xcb/` prefix (nonstandard toolchain or packaging).
- Potential mismatch risk if local vendored headers were intentionally preferred over system-style include resolution.

**Study notes**
- Check build scripts/CMake/qmake include dirs to confirm `.../include` root exposes `xcb/`.
- Compare with other patched XCB headers in repo for consistent include-style policy.


## FILE: `sources/desktop/qtbase/src/3rdparty/xcb/include/xcb/touchpad-gestures-h.patch`

**Purpose**
- Extends vendored `xinput.h` API from XI 2.3 to XI 2.4-level gesture support.
- Adds touchpad gesture device class, grab types, and event structures for pinch/swipe begin/update/end.

**Important symbols/configuration**
- Version bump:
  - `XCB_INPUT_MINOR_VERSION 3` → `4`
- New device class enum:
  - `XCB_INPUT_DEVICE_CLASS_TYPE_GESTURE = 9`
- New class structs/iterators:
  - `xcb_input_gesture_class_t`
  - `xcb_input_gesture_class_iterator_t`
  - Iterator APIs: `xcb_input_gesture_class_next`, `xcb_input_gesture_class_end`
- Extended class union:
  - `xcb_input_device_class_data_t.gesture` with `num_touches`
- New grab types:
  - `XCB_INPUT_GRAB_TYPE_GESTURE_PINCH_BEGIN = 5`
  - `XCB_INPUT_GRAB_TYPE_GESTURE_SWIPE_BEGIN = 6`
- New gesture event flags:
  - `XCB_INPUT_GESTURE_PINCH_EVENT_FLAGS_GESTURE_PINCH_CANCELLED`
  - `XCB_INPUT_GESTURE_SWIPE_EVENT_FLAGS_GESTURE_SWIPE_CANCELLED`
- New opcodes/events:
  - Pinch: `BEGIN 27`, `UPDATE 28`, `END 29`
  - Swipe: `BEGIN 30`, `UPDATE 31`, `END 32`
  - Event payload structs include coordinates, deltas, sourceid, modifiers/group, flags; pinch adds `scale` and `delta_angle`.

**Dependencies**
- Relies on existing XInput/XCB base typedefs (`xcb_input_fp1616_t`, modifier/group info, device IDs, windows, timestamps).
- Assumes matching implementation side for iterator functions and event decoding in corresponding source files, not shown in this patch.

**Integration role**
- Enables Qt/XCB stack to recognize and parse XI2.4 gesture classes/events from touchpads.
- Bridges missing protocol definitions in bundled headers so higher layers can compile/use gesture paths even if upstream header set is older.

**Risks**
- ABI/protocol drift risk if runtime X server/XInput extension is older than 2.4 or behaves differently.
- Header/implementation skew risk: declarations added here require compatible generated/manual `.c` support for iterators and event handling.
- Event opcode assumptions could conflict if paired with mismatched protocol XML/header generation versions.

**Study notes**
- Verify corresponding `.c` implementations exist for `xcb_input_gesture_class_next/end`.
- Confirm consumers gate gesture usage by negotiated XI minor version at runtime, not compile-time constants alone.
- Check Qt input handling paths for mapping new opcodes/flags into Qt gesture events and cancellation semantics.

