# Research: sources/graphics/wayland-protocols/experimental/xx-text-input/xx-text-input-v3.xml

Source group: `group-022182-cc0422da0dd1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/wayland-protocols/experimental/xx-text-input/README`

**Purpose**
- Minimal metadata file for the experimental text input protocol directory.
- Identifies protocol scope (“Text input protocol”) and maintainer contact.

**Important symbols/configuration**
- No technical symbols or config; only maintainer line:
  - `Dorota Czaplejewicz <gilaac.dcz@porcupinefactory.org>`

**Dependencies**
- None declared in this file.

**Integration role**
- Acts as ownership/context marker for the protocol spec in the same folder.

**Risks**
- Very sparse; does not document versioning policy, compatibility status, or implementation guidance by itself (must rely on XML spec).

**Study notes**
- Treat this as administrative metadata only; technical behavior is entirely in `xx-text-input-v3.xml`.

---

### FILE: `sources/graphics/wayland-protocols/experimental/xx-text-input/xx-text-input-v3.xml`

**Purpose**
- Defines `xx_text_input_unstable_v3`, an **experimental** Wayland protocol for IME/text composition between compositor/input method and clients.
- Explicit unstable-policy text: backward-incompatible changes are expected via renamed protocol/interface versions; `xx` prefix indicates pre-stable status.

**Important symbols/configuration**
- Interfaces:
  - `xx_text_input_v3` (version `3`): core text-input state machine.
  - `xx_text_input_manager_v3` (version `3`): global factory with `get_text_input(seat)`.
- Core client requests on `xx_text_input_v3`:
  - Lifecycle/state: `destroy`, `enable`, `disable`, `commit`
  - Context reporting: `set_surrounding_text(text,cursor,anchor)`, `set_text_change_cause(cause)`, `set_content_type(hint,purpose)`, `set_cursor_rectangle(x,y,width,height)`
  - Since v2: `set_available_actions(array)`, `announce_supported_features(features)`
- Core compositor events:
  - Focus: `enter(surface)`, `leave(surface)`
  - Editing stream: `preedit_string`, `commit_string`, `delete_surrounding_text`, `done(serial)`
  - Since v2: `move_cursor(cursor,anchor)`, `perform_action(action)`
- Enums/bitfields:
  - `change_cause` (`input_method`, `other`)
  - `content_hint` (bitfield: completion, spellcheck, hidden_text, sensitive_data, multiline, etc.)
  - `content_purpose` (normal, alpha, digits, number, phone, url, email, password, terminal, etc.)
  - `action` (since v2: `finish`, plus internal default `none`)
  - `supported_features` (bitfield, since v2; currently `move_cursor`)
- Data model highlights:
  - UTF-8 text; indices/lengths are **bytes** and must align to code-point boundaries.
  - Strong use of **double-buffered state** with explicit apply points (`commit` and `done` semantics).

**Dependencies**
- Wayland core protocol objects:
  - `wl_surface` (focus target in `enter/leave`)
  - `wl_seat` (seat-scoped object creation)
- Intended for code generation/consumption by Wayland tooling and compositor/client protocol bindings.

**Integration role**
- Serves as the canonical contract for experimental text-input behavior in this repo’s Wayland protocol sources.
- Bridges app editor state and compositor/IME actions, including preedit/commit/delete sequencing and action signaling (v2+).

**Risks**
- Experimental instability: interface/name/version churn is expected before stabilization.
- Complexity risk from mixed buffering/apply rules (`commit` vs `done`) and version-specific serial handling.
- Interop risk from spec inconsistencies/wording drift (e.g., some descriptions say “event” for requests; references like “activate/deactivate” vs `enable/disable`; `.done`/`commit` wording differences).
- UTF-8 byte-index boundary handling is error-prone for clients lacking robust text boundary logic.
- Large surrounding text capped by Wayland message size guidance (~4000 bytes), which may affect editor behavior.

**Study notes**
- Build implementation understanding around two pipelines:
  1. Client-to-compositor state commits (`enable/disable` + setters + `commit`)
  2. Compositor-to-client edit batch application (`preedit/commit/delete/move/action` + `done`)
- Verify behavior separately for v1 serial semantics vs v2+ (“serial ignored”).
- Pay special attention to optional capability negotiation (`supported_features`, available actions) and graceful fallback when unsupported.

