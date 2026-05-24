# Research: sources/graphics/wayland-protocols/unstable/input-method/input-method-unstable-v1.xml

Source group: `group-022224-edc0239413b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/wayland-protocols/unstable/input-method/README`

### Purpose
Minimal ownership metadata for the unstable input-method protocol.

### Important symbols/configuration
- Maintainer: `Jan Arne Petersen <janarne@gmail.com> (@jpetersen)`.

### Dependencies
- Indirectly tied to the XML protocol definition in the same directory; no technical schema content itself.

### Integration role
- Acts as a provenance/contact pointer for protocol stewardship, useful when tracking behavior changes across unstable revisions.

### Risks
- No versioning or behavioral guidance here; relying on README alone can hide protocol constraints that exist only in XML comments/descriptions.

### Study notes
- Treat this file as metadata only; all implementation semantics live in `input-method-unstable-v1.xml`.

---

## FILE: `sources/graphics/wayland-protocols/unstable/input-method/input-method-unstable-v1.xml`

### Purpose
Defines `input_method_unstable_v1`, an experimental Wayland protocol for IME/text-input interaction, including IME context lifecycle, text composition operations, keyboard filtering/forwarding, and input-panel surfaces.

### Important symbols/configuration
- Protocol/interface stability:
  - Explicitly marked **experimental/unstable**; backward-incompatible changes are expected via renamed protocol/interface versions.
- Core interfaces:
  - `zwp_input_method_context_v1`: per-activation IME context; main text/composition channel.
  - `zwp_input_method_v1`: per-seat IME object; emits `activate`/`deactivate`.
  - `zwp_input_panel_v1`: singleton bind interface to create panel surfaces.
  - `zwp_input_panel_surface_v1`: configures keyboard/overlay panel behavior.
- Key requests (context):
  - Composition/output: `commit_string`, `preedit_string`, `preedit_styling`, `preedit_cursor`.
  - Editing/caret: `delete_surrounding_text`, `cursor_position`.
  - Keyboard path: `grab_keyboard`, `key`, `modifiers`, `keysym`, `modifiers_map`.
  - Locale/dir: `language`, `text_direction`.
- Key events (to IME):
  - `surrounding_text`, `reset`, `content_type`, `invoke_action`, `commit_state`, `preferred_language`.
- Synchronization model:
  - `commit_state` serials from text-input side; IME must attach latest known serial to stateful requests (`commit_string`, `preedit_string`, `keysym`, etc.).

### Dependencies
- Wayland core types/interfaces:
  - `wl_keyboard` (key/modifier semantics and grabbed keyboard object),
  - `wl_surface` (panel surface binding),
  - `wl_output` (panel placement).
- XKB keysym space (for `keysym` request semantics).
- UTF-8 byte-oriented indexing/lengths throughout text and cursor operations.

### Integration role
- Serves as bridge between compositor text-input state and IME logic:
  - Compositor/text-input emits context state/events.
  - IME sends composition/edit commands and optionally intercepts hardware keyboard events.
- Enables virtual keyboard UI via input panel surfaces, shown conditionally on active text input.

### Risks
- Unstable protocol ABI/API; portability across compositor versions is fragile.
- Byte offsets in UTF-8 can cause character-boundary bugs if code treats indices as codepoints/graphemes.
- Ordering-sensitive behavior:
  - `preedit_styling`/`preedit_cursor` must precede `preedit_string`.
  - `delete_surrounding_text` and `cursor_position` are applied directly following `commit_string`.
- Serial desynchronization can cause dropped/ignored IME actions after resets or race conditions.
- `grab_keyboard` filtering path risks inconsistent forwarding if unhandled keys/modifiers are not correctly passed through.

### Study notes
- Model lifecycle first: `activate` → create/use `zwp_input_method_context_v1` → `deactivate` → destroy context.
- Trace one full composition transaction with serial progression and `reset` handling.
- Validate all cursor/edit math against UTF-8 byte offsets, not visual characters.
- Compare this unstable v1 schema with newer/stable text-input/input-method protocols before implementation decisions.

