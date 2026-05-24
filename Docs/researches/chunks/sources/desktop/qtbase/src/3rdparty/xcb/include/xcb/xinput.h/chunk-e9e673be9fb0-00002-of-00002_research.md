### CHUNK Notes: `sources/desktop/qtbase/src/3rdparty/xcb/include/xcb/xinput.h` (bytes 262144–300896)

**Purpose**
- This chunk is the tail of the XCB XInput extension C header, exposing function prototypes for XI2 request/reply APIs and variable-length event/reply parsing helpers.
- It is an API surface declaration layer (no implementation logic here), likely generated from X protocol XML.

**Important symbols / configuration**
- Request/reply pattern APIs:
  - `xcb_input_xi_query_device*`, `xcb_input_xi_get_focus*`, `xcb_input_xi_grab_device*`, `xcb_input_xi_passive_grab_device*`, `xcb_input_xi_list_properties*`, `xcb_input_xi_get_property*`, `xcb_input_xi_get_selected_events*`.
- Checked vs unchecked send variants:
  - `_checked` for void requests with `xcb_request_check()`.
  - `_unchecked` for reply-producing requests where errors go to event queue.
- Reply retrieval and ownership:
  - `..._reply(...)` functions return heap objects; caller must `free()`.
- Variable-length payload helpers:
  - `..._sizeof`, `..._length`, `..._iterator`, `..._end`, plus typed accessors for packed arrays.
- Property payload marshaling helpers:
  - `xcb_input_xi_change_property_items_{serialize,unpack,sizeof}` and data-width accessors for 8/16/32-bit item formats.
- Event decoding helpers (XI2 event structs):
  - Size/accessor APIs for `key/button/motion/enter/leave/focus`, hierarchy changes, raw events, touch/raw touch, valuator masks, and axis value arrays (`xcb_input_fp3232_t`).

**Dependencies**
- Core XCB types (`xcb_connection_t`, `xcb_void_cookie_t`, `xcb_generic_error_t`, `xcb_generic_iterator_t`).
- X11 resource and protocol types (`xcb_window_t`, `xcb_cursor_t`, `xcb_atom_t`, timestamps, device IDs).
- XInput-specific structs/iterators defined earlier in the same header (`..._event_t`, `..._reply_t`, `..._iterator_t`).

**Integration role**
- Qt’s bundled XCB code uses this header to compile against XI2 operations without writing wire-format parsing manually.
- Higher layers call these prototypes to:
  - Send XI2 requests.
  - Receive and parse replies/events.
  - Traverse variable-length masks, classes, and axis data safely via generated helpers.

**Risks / sharp edges**
- Error-handling mismatch risk between checked/unchecked variants.
- Memory management risk: forgetting to `free()` reply objects.
- Parsing risk with variable-length fields (`mask_len`, `num_items`, `format`) if caller passes inconsistent lengths.
- ABI/behavior assumptions: this is 3rdparty vendored API surface; mismatches with runtime X server or XI version handling must be managed by callers.

**Study notes**
- Treat this header as protocol binding glue, not business logic.
- Learn one canonical flow: `request -> cookie -> reply -> free`.
- Pay attention to typed accessors for packed arrays (8/16/32-bit property formats, fp3232 axis values).
- For event work, focus on mask/axis helper families; they are essential for correct offset/length handling.
