# Research: sources/desktop/qtbase/src/3rdparty/wayland/protocols/text-input/v1/text-input-unstable-v1.xml

Source group: `group-014064-f53e01d490bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/3rdparty/wayland/protocols/text-input/v1/REUSE.toml`
- **Purpose**: Declares REUSE/SPDX metadata for the v1 text-input protocol asset in this directory.
- **Important symbols/config**:
  - `version = 1` (REUSE spec format version for this metadata file).
  - One `[[annotations]]` entry targeting `text-input-unstable-v1.xml`.
  - `precedence = "closest"` means this annotation applies at nearest scope.
  - License/copyright tags:
    - `SPDX-License-Identifier = "MIT"`
    - `SPDX-FileCopyrightText = "Copyright 2012, 2013 Intel Corporation"`
- **Dependencies**: Depends on REUSE tooling and SPDX interpretation in Qt/legal compliance workflows.
- **Integration role**: Compliance sidecar for bundled third-party Wayland protocol XML.
- **Risks**:
  - Drift risk if XML file changes or is replaced without updating annotation path/license metadata.
  - Wrong precedence or path would cause compliance misreporting.
- **Study notes**:
  - Treat as legal metadata only; no runtime behavior impact.
  - Cross-check against `qt_attribution.json` and XML embedded copyright for consistency.

## `sources/desktop/qtbase/src/3rdparty/wayland/protocols/text-input/v1/qt_attribution.json`
- **Purpose**: Qt third-party attribution manifest entry for Wayland Text Input Protocol v1.
- **Important symbols/config**:
  - `Id`: `wayland-text-input-unstable-v1`
  - `QDocModule`: `qtwaylandcompositor`
  - `QtUsage`: used in Qt Wayland platform plugin
  - `Files`: `text-input-unstable-v1.xml`
  - `Version`: `unstable v1`
  - `DownloadLocation`: upstream Wayland protocol XML URL
  - License fields point to MIT and `../../MIT_LICENSE.txt`
- **Dependencies**:
  - Qt documentation/packaging attribution pipeline.
  - Upstream Wayland protocol source as provenance reference.
- **Integration role**: Connects bundled protocol file to Qt’s legal notice system and module usage documentation.
- **Risks**:
  - Upstream URL/version may become stale if vendored file diverges.
  - Incorrect module/usage text can mislead downstream compliance docs.
- **Study notes**:
  - Keep this synchronized with `REUSE.toml` SPDX data and actual vendored XML contents.
  - This file is metadata for disclosure, not protocol behavior.

## `sources/desktop/qtbase/src/3rdparty/wayland/protocols/text-input/v1/text-input-unstable-v1.xml`
- **Purpose**: Defines the unstable Wayland text input protocol v1 (`text_input_unstable_v1`) used for IME/text-entry interaction.
- **Important symbols/config**:
  - Interfaces:
    - `zwp_text_input_v1` (core text input object)
    - `zwp_text_input_manager_v1` (factory/global singleton)
  - Lifecycle requests: `activate`, `deactivate`, `reset`, `commit_state`.
  - UI/IME requests: `show_input_panel`, `hide_input_panel`, `set_surrounding_text`, `set_content_type`, `set_cursor_rectangle`, `set_preferred_language`, `invoke_action`.
  - Core events: `enter`, `leave`, `preedit_string`, `commit_string`, `delete_surrounding_text`, `cursor_position`, `keysym`, `language`, `text_direction`.
  - Enums:
    - `content_hint` (bitfield), `content_purpose`
    - `preedit_style`
    - `text_direction`
  - Protocol notes explicitly state UTF-8 with **byte offsets** and serial-based state synchronization.
- **Dependencies**:
  - Wayland core interfaces: `wl_seat`, `wl_surface`, keyboard key-state conventions.
  - XKB keysyms for `keysym` event.
  - IME/editor implementations that honor serial/state sequencing.
- **Integration role**:
  - Contract between Wayland compositor/input method and Qt client/editor behavior when compositor supports only `text-input-unstable-v1`.
  - Likely used to generate protocol bindings/stubs consumed by Qt Wayland plugin code.
- **Risks**:
  - Marked unstable/experimental; backward-incompatible protocol evolution is expected.
  - Byte-index semantics over UTF-8 are error-prone (cursor/selection/deletion bugs with multibyte chars).
  - Serial mismatch handling is critical; stale events must be ignored to avoid state corruption.
  - `keysym` misuse for normal text input can create inconsistent IME behavior.
- **Study notes**:
  - Focus on event batching semantics: `preedit_styling`/`preedit_cursor` tie to next `preedit_string`; `cursor_position`/`delete_surrounding_text` tie to next `commit_string`.
  - Verify how Qt maps this unstable v1 flow versus newer text-input protocol versions.
  - Pay close attention to activation focus coupling (`seat` + `surface`) and leave/focus-loss behavior.

