# Research: sources/desktop/qtbase/src/3rdparty/wayland/protocols/text-input/v3/text-input-unstable-v3.xml

Source group: `group-014066-34612cdc72c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/3rdparty/wayland/protocols/text-input/v3/REUSE.toml`
- **Purpose**: REUSE/SPDX metadata for licensing the bundled Wayland protocol XML.
- **Important symbols/config**:
  - `version = 1` (REUSE format version).
  - One `[[annotations]]` entry scoped to `text-input-unstable-v3.xml`.
  - `precedence = "closest"` means this file-level annotation should win for that path.
  - `SPDX-License-Identifier = "MIT"` and explicit multi-party copyright list.
- **Dependencies**: REUSE tooling and SPDX-aware compliance checks.
- **Integration role**: Ensures license scanners in Qt/CI treat the protocol file as correctly attributed MIT third-party content.
- **Risks**: If XML filename changes or moves, annotation can silently stop applying.
- **Study notes**: This file is legal metadata only; no runtime behavior.

### `sources/desktop/qtbase/src/3rdparty/wayland/protocols/text-input/v3/qt_attribution.json`
- **Purpose**: Qt third-party attribution manifest entry for Wayland text-input unstable v3 protocol.
- **Important symbols/config**:
  - `Id`: `wayland-text-input-unstable-v3`.
  - `QDocModule`: `qtwaylandcompositor`.
  - `QtUsage`: says it is used in Qt Wayland Compositor and Wayland platform plugin.
  - `Files`: `text-input-unstable-v3.xml`.
  - `Version`: `unstable v3`; `LicenseId`: `MIT`; `LicenseFile`: `../../MIT_LICENSE.txt`.
  - `DownloadLocation` points to upstream protocol XML.
- **Dependencies**: Qt documentation/compliance pipelines that consume attribution JSON.
- **Integration role**: Connects the bundled XML to Qt’s legal notices, module usage docs, and upstream provenance.
- **Risks**: Metadata drift (wrong URL/version/license path) can cause compliance or release-note inaccuracies.
- **Study notes**: Treat as source-of-truth for redistribution/legal attribution in Qt packaging.

### `sources/desktop/qtbase/src/3rdparty/wayland/protocols/text-input/v3/text-input-unstable-v3.xml`
- **Purpose**: Protocol spec defining unstable Wayland text input v3 behavior between clients and compositor/IME.
- **Important symbols/config**:
  - Protocol: `text_input_unstable_v3`.
  - Main interfaces: `zwp_text_input_v3` (v2), `zwp_text_input_manager_v3` (v2).
  - Core requests: `enable`, `disable`, `set_surrounding_text`, `set_text_change_cause`, `set_content_type`, `set_cursor_rectangle`, `commit`, plus v2 `set_available_actions`, `show_input_panel`, `hide_input_panel`.
  - Core events: `enter`, `leave`, `preedit_string`, `commit_string`, `delete_surrounding_text`, `done`, plus v2 `action`, `language`, `preedit_hint`.
  - Enums: `change_cause`, `content_hint` (bitfield), `content_purpose`, v2 `error`, `action`, `preedit_hint`.
  - Semantics: strong emphasis on **double-buffered state** and explicit `commit`/`done` sequencing; serial must match commit-count rules.
- **Dependencies**:
  - Wayland core objects: `wl_surface`, `wl_seat`.
  - UTF-8 byte-indexed text semantics (cursor/anchor/lengths are byte-based, not codepoint-based).
  - Generated bindings/stubs in Qt Wayland stack (implied by bundled protocol XML usage).
- **Integration role**:
  - Defines IME/text-entry contract used by Qt Wayland compositor and platform plugin.
  - Manager is factory singleton; per-seat text input objects track focus and text-edit state.
- **Risks**:
  - Marked unstable/experimental; backward-incompatible changes possible across protocol revs.
  - High implementation complexity around state invalidation and commit ordering.
  - Byte-offset handling can cause Unicode boundary bugs if clients/compositors mishandle indices.
  - `set_cursor_rectangle` v2 has special two-stage apply behavior tied to `wl_surface.commit`, easy to implement incorrectly.
  - Serial mismatch handling in `done` requires resend logic; noncompliance can desync state.
- **Study notes**:
  - Memorize the `done` application order (preedit replace → delete surrounding → commit string → recompute surrounding → new preedit/action).
  - Track lifecycle boundaries carefully: `enter/leave`, committed `enable/disable`, and focus changes all invalidate state.
  - Version-2 additions (`action`, `language`, `preedit_hint`, available actions, panel show/hide) are optional behavior extensions but affect UX and error paths (`invalid_action`).

