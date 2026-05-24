# Research: sources/graphics/wayland-protocols/experimental/xx-input-method/xx-input-method-v2.xml

Source group: `group-022179-de72ff350714`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wayland-protocols/experimental/xx-input-method/README`
- **Purpose**: Minimal marker file naming this as an input method protocol area and listing maintainer contact.
- **Important symbols/config**: None; no protocol constants or behavior described here.
- **Dependencies**: Implicitly tied to the XML protocol spec in the same directory.
- **Integration role**: Acts as lightweight metadata/ownership pointer for the experimental protocol subtree.
- **Risks**: Documentation is too sparse to guide implementation decisions by itself; consumers must rely on XML comments/descriptions.
- **Study notes**: Treat this as provenance only; technical behavior is entirely in `xx-input-method-v2.xml`.

## `sources/graphics/wayland-protocols/experimental/xx-input-method/xx-input-method-v2.xml`
- **Purpose**: Defines `input_method_experimental_v2`, a Wayland experimental protocol enabling an input-method client to interact with compositor-managed text input state (activation lifecycle, edits, popup UI).
- **Important symbols/configuration**:
  - Core interfaces: `xx_input_method_manager_v2`, `xx_input_method_v1`, `xx_input_popup_surface_v2`, `xx_input_popup_positioner_v1`.
  - Versioning: manager/input method at version `4`; popup/positioner at version `1`; protocol marked experimental and explicitly breaking across major bumps.
  - State model: heavy use of **double-buffered** state with explicit apply points (`done` for compositor->IM state, `commit` for IM->text-input edits).
  - Lifecycle/events: `activate`/`deactivate` reset semantics; `unavailable` inert-state rule.
  - Editing requests: `commit_string`, `set_preedit_string`, `delete_surrounding_text`, `move_cursor`, `perform_action`, finalized via `commit(serial)`.
  - Compatibility switch: `protocol_compat` + `announce_protocol_compat` changes serial semantics (`text_input_v3` strict serial vs `xx_text_input` best-effort with serial `0`).
  - Popup protocol: configure sequence starts with `start_configure`, ends at input method `done`, requires `ack_configure(serial)` before displaying new geometry; `invalid_serial` error on bad ACK history.
  - Size/encoding constraints: strings UTF-8, offsets in **bytes**, payload practical limit stated as 4000 bytes.
- **Dependencies**:
  - Wayland core objects: `wl_seat`, `wl_surface`.
  - External protocol enums/types from `xx_text_input_v3` (`change_cause`, `content_hint`, `content_purpose`, `action`, `supported_features`).
  - Positioner behavior references xdg-style popup placement concepts (anchor/gravity/constraint-adjustment).
- **Integration role**:
  - Sits between compositor text-input handling and IM engine UI/logic.
  - Enables synchronized text mutations and candidate/preedit popup positioning near cursor.
  - Supports coexistence across old/new text-input semantics via explicit compat signaling.
- **Risks**:
  - High state-machine complexity (active/inactive, dual buffering, done/commit ordering) increases desync bug risk.
  - Byte-indexed UTF-8 operations can break on code-point/grapheme boundaries if not carefully validated.
  - Serial/ACK handling is easy to mishandle, especially with dropped/interleaved configure sequences.
  - Experimental status means API instability and forward/backward compatibility churn.
- **Study notes**:
  - Focus first on two critical flows: `activate -> ... -> done` (incoming state) and `commit_* -> commit(serial)` (outgoing edits).
  - Build sequence diagrams for popup configure/ack lifecycle and for compat-dependent serial behavior.
  - Track reset points explicitly (`activate`, committed `deactivate`, `commit`, `done`) to avoid stale-state assumptions.

