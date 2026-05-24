# Research: sources/desktop/qtbase/src/3rdparty/xcb/include/xcb/xinput.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/qtbase/src/3rdparty/xcb/include/xcb/xinput.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/xcb/include/xcb/xinput.h/chunk-e9e673be9fb0-00001-of-00002_research.md` |
| 2 | 262144-300896 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/xcb/include/xcb/xinput.h/chunk-e9e673be9fb0-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-e9e673be9fb0-00001-of-00002`

## File: `sources/desktop/qtbase/src/3rdparty/xcb/include/xcb/xinput.h` (chunk 1/2)

### Purpose
- Auto-generated C header exposing the X Input Extension (XI) wire protocol through XCB.
- Defines protocol constants, request/reply/event/error structs, iterator types, and function prototypes for marshaling/unmarshaling XI messages.
- Covers both legacy XI1 APIs (`list_input_devices`, `grab_device`, etc.) and XI2-era APIs (`xi_query_version`, `xi_select_events`, touch/gesture/raw events, hierarchy changes).

### Important symbols and configuration
- Version/extension identity:
- `XCB_INPUT_MAJOR_VERSION 2`, `XCB_INPUT_MINOR_VERSION 4`
- `extern xcb_extension_t xcb_input_id`
- Common API pattern families:
- `*_cookie_t` async request handles
- `*_reply_t` wire replies
- `*_checked` / unchecked variants for error handling strategy
- `*_sizeof`, `*_serialize`, `*_unpack` for variable-layout payloads
- `*_iterator_t`, `*_next`, `*_end` for walking variable-length blocks
- Key protocol domains in this chunk:
- Device discovery/open/close and mode/focus control
- Event selection and propagation control
- Key/button/modifier mapping
- Feedback/control/property APIs (XI1 and XI2-style)
- Pointer queries/warping/cursor changes
- Hierarchy management (master/slave attach/detach)
- XI2 masks/events, including raw/touch/gesture notifications
- Notable enum/mask detail:
- `xcb_input_change_feedback_control_mask_t` reuses bit values across different feedback classes (context-dependent interpretation).

### Dependencies
- Direct includes:
- `<xcb/xcb.h>`
- `<xcb/xfixes.h>`
- Uses core XCB scalar/types (`xcb_connection_t`, `xcb_window_t`, `xcb_atom_t`, `xcb_timestamp_t`, `xcb_cursor_t`, `xcb_generic_error_t`, etc.).
- Relies on XCB runtime request machinery and generated companion implementation (`xinput.c`) for function bodies.

### Integration role
- Acts as the stable protocol binding layer used by higher-level code in Qt’s X11 stack (via bundled XCB 3rdparty sources).
- Separates call sites from raw byte packing by providing typed structs + helpers for variable-length protocol sections.
- Enables feature negotiation (`get_extension_version`, `xi_query_version`) so upper layers can gate XI2 features at runtime.

### Risks and gotchas
- Generated file: manual edits are fragile and will be overwritten.
- Wire-layout sensitivity: wrong `len`/`mask_len`/`num_*` fields can corrupt request framing.
- Many structs have trailing variable data; callers must use provided `*_length`, `*_end`, iterators, and `*_sizeof` helpers instead of pointer arithmetic guesses.
- XI1 and XI2 symbols/events coexist with similar names; mixing wrong event type/opcode family is easy.
- Checked vs unchecked misuse can hide protocol errors or mis-handle them.
- This chunk ends mid-declaration (`xcb_input_xi_devic...`), so complete API surface and tail declarations are in chunk 2.

### Study notes
- Read by functional clusters, not linearly: negotiation → device enumeration → event subscription → property/control APIs → XI2 events.
- Keep a quick map of “request struct ↔ send function ↔ reply function ↔ accessor helpers” for each opcode family.
- For variable payload structs (`*_data_t` unions), track discriminator fields (`class_id`, `type`, `control_id`, `format`) since interpretation depends on them.

### Chunk 2: `chunk-e9e673be9fb0-00002-of-00002`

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
