# Research: sources/desktop/qtbase/src/3rdparty/wayland/protocols/fullscreen-shell/fullscreen-shell-unstable-v1.xml

Source group: `group-014055-354b98a1a5ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/3rdparty/wayland/protocols/fullscreen-shell/REUSE.toml`

- **Purpose**: REUSE/ SPDX metadata for license compliance of the fullscreen-shell protocol asset.
- **Important symbols/config**:
  - `version = 1` (REUSE schema version).
  - One `[[annotations]]` entry targeting `fullscreen-shell-unstable-v1.xml`.
  - `precedence = "closest"` means this annotation applies at nearest scope.
  - Declares `SPDX-License-Identifier = "MIT"` and file-level copyright holders.
- **Dependencies**: Consumed by REUSE/compliance tooling; no runtime dependency.
- **Integration role**: Ensures Qt’s vendored Wayland protocol file is legally attributed and machine-auditable.
- **Risks**: If protocol file changes/renames without updating this annotation, compliance scans may fail or misreport.
- **Study notes**: Minimal but critical legal metadata; treat as part of third-party import hygiene.

### `sources/desktop/qtbase/src/3rdparty/wayland/protocols/fullscreen-shell/fullscreen-shell-unstable-v1.xml`

- **Purpose**: Defines unstable Wayland protocol `fullscreen_shell_unstable_v1` for presenting one fullscreen surface per output.
- **Important symbols/config**:
  - Interface `zwp_fullscreen_shell_v1` (version `1`) with requests:
    - `release` (destructor),
    - `present_surface(surface, method, output)`,
    - `present_surface_for_mode(surface, output, framerate, feedback)`.
  - Capability enum: `arbitrary_modes`, `cursor_plane`; delivered via `capability` event.
  - Presentation enum `present_method`: `default`, `center`, `zoom`, `zoom_crop`, `stretch`.
  - Error enum: `invalid_method`.
  - Feedback interface `zwp_fullscreen_shell_mode_feedback_v1` events:
    - `mode_successful`, `mode_failed`, `present_cancelled`.
- **Dependencies**:
  - Core Wayland objects: `wl_surface`, `wl_output`, `wl_display.sync`, `wl_pointer.cursor`.
  - Used by code generators/build tooling that convert XML protocol into client/server bindings.
- **Integration role**:
  - Third-party protocol spec vendored in QtBase; used by Qt Wayland integration paths that support fullscreen-shell behavior.
  - Encodes compositor-client contract for mode switching and fullscreen presentation policy hints.
- **Risks**:
  - Marked unstable; backward-incompatible changes are expected across protocol revisions.
  - Compositor may ignore hints (`present_method`, `framerate`), so behavior is implementation-dependent.
  - Race conditions around mode switching are explicitly acknowledged (`present_cancelled` path).
  - Output scaling/buffer scaling interactions can yield ambiguous sizing behavior.
- **Study notes**:
  - Focus on lifecycle: bind -> receive `capability` events -> `wl_display.sync` -> present requests -> feedback object teardown.
  - Understand that “single surface per output” replacement semantics are central.
  - Null-surface and null-output behavior is compositor-specific and important for robustness.

### `sources/desktop/qtbase/src/3rdparty/wayland/protocols/fullscreen-shell/qt_attribution.json`

- **Purpose**: Qt third-party attribution manifest entry for the vendored fullscreen-shell protocol.
- **Important symbols/config**:
  - `Id`: `wayland-fullscreen-protocol`, `Name`, `Description`, `Version: "unstable v1"`.
  - `QDocModule`: `qtwaylandcompositor`; `QtUsage`: used in Qt Wayland platform plugin.
  - Source tracking: `DownloadLocation` pinned to wayland-protocols `1.18` raw XML URL.
  - Licensing fields: `LicenseId: MIT`, `LicenseFile: ../MIT_LICENSE.txt`, copyright text.
- **Dependencies**: Qt documentation/compliance/release metadata pipelines that aggregate third-party notices.
- **Integration role**: Bridges vendored file to Qt’s legal and documentation systems; provides provenance and usage statement.
- **Risks**:
  - Version/source URL can drift from actual vendored file if updates are not synchronized.
  - Mismatch between `QtUsage`/`QDocModule` and real usage can create documentation or compliance inaccuracies.
- **Study notes**:
  - Cross-check this file whenever protocol XML is updated.
  - Keep attribution, REUSE metadata, and imported file version in lockstep.

