# Research: sources/graphics/wayland-protocols/unstable/text-input/text-input-unstable-v1.xml

Source group: `group-022234-2fcb724885eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/wayland-protocols/unstable/text-input/README`
- **Purpose:** Minimal module README identifying this directory as the unstable Wayland text-input protocol area.
- **Important symbols/configuration:** Maintainer metadata only (`Jan Arne Petersen`, handle `@jpetersen`); no protocol/config semantics here.
- **Dependencies:** None directly in this file.
- **Integration role:** Human-facing ownership marker for protocol maintenance; useful when tracing design intent or escalation path.
- **Risks:** Very sparse; cannot derive behavior, versioning rules, or compatibility guarantees from this file alone.
- **Study notes:** Treat as index metadata; actual semantics are in the XML protocol files.

## FILE: `sources/graphics/wayland-protocols/unstable/text-input/text-input-unstable-v1.xml`
- **Purpose:** Defines `text_input_unstable_v1`, an early unstable Wayland protocol for IME/text composition between applications and compositors/input methods.
- **Important symbols/configuration:**
  - Interfaces: `zwp_text_input_v1`, `zwp_text_input_manager_v1`.
  - Lifecycle requests: `activate`, `deactivate`, `reset`, `commit_state`.
  - State requests: `set_surrounding_text`, `set_content_type`, `set_cursor_rectangle`, `set_preferred_language`.
  - IME visibility requests: `show_input_panel`, `hide_input_panel`.
  - Core events: `preedit_string`, `commit_string`, `delete_surrounding_text`, `cursor_position`, `keysym`, `language`, `text_direction`, `enter/leave`.
  - Enums: `content_hint` (bitfield), `content_purpose`, `preedit_style`, `text_direction`.
- **Dependencies:**
  - Wayland core types/interfaces: `wl_seat`, `wl_surface`, `wl_keyboard` key-state convention.
  - XKB keysym values in `keysym` event.
  - UTF-8 byte-based indexing contract.
- **Integration role:** Protocol contract used by client toolkits and compositors/IME components to coordinate text composition without direct raw key handling in apps.
- **Risks:**
  - Explicitly unstable; backward-incompatible changes expected across protocol generations.
  - Byte-offset semantics on UTF-8 are error-prone (must avoid splitting code points).
  - Serial-based synchronization can drop/ignore events if state tracking is incorrect.
  - Event ordering requirements (`preedit_*` before `preedit_string`; `cursor_position`/`delete_surrounding_text` with `commit_string`) can cause subtle editor bugs.
- **Study notes:** v1 uses per-event serials and `commit_state`; compare with v3’s stronger double-buffered model and `done` application barrier for more deterministic state handling.

## FILE: `sources/graphics/wayland-protocols/unstable/text-input/text-input-unstable-v3.xml`
- **Purpose:** Defines `text_input_unstable_v3` (interface `zwp_text_input_v3` version 2), a redesigned unstable protocol for seat-scoped text input with clearer state machine and atomic commit/apply behavior.
- **Important symbols/configuration:**
  - Interfaces: `zwp_text_input_v3`, `zwp_text_input_manager_v3`.
  - Focus/state control: `enter/leave`, `enable/disable`, `commit`, `destroy`.
  - Client state setters: `set_surrounding_text`, `set_text_change_cause`, `set_content_type`, `set_cursor_rectangle`, `set_available_actions` (since v2), `show_input_panel`/`hide_input_panel` (since v2).
  - IME output events: `preedit_string`, `preedit_hint` (v2), `commit_string`, `delete_surrounding_text`, `action` (v2), `language` (v2), `done`.
  - Enums: `change_cause`, `content_hint` (expanded in v2), `content_purpose` (includes `pin`), `action`, `error.invalid_action`, `preedit_hint`.
  - Key model: double-buffered pending/current state; `done(serial)` as apply boundary; commit count used as compositor serial source.
- **Dependencies:**
  - Wayland core: `wl_surface`, `wl_seat`, `wl_surface.commit` interaction (notably for cursor-rectangle application timing in v2).
  - UTF-8 byte indexing rules with strict valid-boundary constraints.
  - IETF BCP 47 language tags.
- **Integration role:** Primary modern unstable text-input contract for compositor-toolkit interoperability; designed to synchronize IME UI placement and text mutations atomically with surface/frame updates.
- **Risks:**
  - Complex state machine (enable/disable + commit + done + surface commit coupling) is easy to mis-implement.
  - Serial mismatch handling in `done` requires special recovery path; ignoring this can desync IME/editor state.
  - `set_cursor_rectangle` v2 two-stage application introduces frame-timing pitfalls.
  - Invalid `set_available_actions` payloads must trigger protocol error (`invalid_action`), so validation is mandatory.
- **Study notes:** v3 is materially different from v1 (seat-bound object, atomic batching, explicit `done` algorithm). Implementers should model it as transactional state propagation, not incremental ad-hoc event handling.

