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
