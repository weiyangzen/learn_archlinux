# Research: sources/desktop/qtbase/src/3rdparty/wayland/protocols/wlr-data-control/wlr-data-control-unstable-v1.xml

Source group: `group-014070-3af9853fc6f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/3rdparty/wayland/protocols/wlr-data-control/REUSE.toml`
- **Purpose**: REUSE licensing metadata for the bundled Wayland protocol file.
- **Important symbols/configuration**:
  - `version = 1` (REUSE metadata format version).
  - One `[[annotations]]` entry targeting `wlr-data-control-unstable-v1.xml`.
  - `precedence = "closest"` so this annotation applies at nearest scope.
  - `SPDX-FileCopyrightText` and `SPDX-License-Identifier = "MIT"`.
- **Dependencies**: REUSE/SPDX compliance tooling; the annotated XML file must exist at the given path.
- **Integration role**: Ensures third-party protocol source is machine-readable for license scans in Qt’s vendored `3rdparty` tree.
- **Risks**: Any mismatch between this metadata and actual upstream file/license text can cause compliance/reporting drift.
- **Study notes**: This file is purely compliance metadata; no runtime impact.

### `sources/desktop/qtbase/src/3rdparty/wayland/protocols/wlr-data-control/qt_attribution.json`
- **Purpose**: Qt third-party attribution record for the wlr data-control protocol.
- **Important symbols/configuration**:
  - `Id`: `wlr-data-control-unstable-v1-protocol`.
  - `QDocModule`: `qtwaylandcompositor`; `QtUsage`: used in Qt Wayland platform plugin.
  - Source file: `wlr-data-control-unstable-v1.xml`.
  - Upstream/versioning: `Version: "2"`, `Homepage`, `DownloadLocation`.
  - Licensing: `LicenseId: "MIT"`, `LicenseFile: "../MIT_LICENSE.txt"`, copyright text.
- **Dependencies**: Qt documentation/attribution pipeline; expected local license file path; upstream URL for provenance.
- **Integration role**: Feeds legal/about-box/doc attribution for bundled third-party protocol definitions.
- **Risks**: Stale `Version`/`DownloadLocation` or incorrect license linkage can create legal/process issues.
- **Study notes**: Describes the component as **privileged client clipboard/data-device control**, matching XML semantics.

### `sources/desktop/qtbase/src/3rdparty/wayland/protocols/wlr-data-control/wlr-data-control-unstable-v1.xml`
- **Purpose**: Protocol spec (`wlr_data_control_unstable_v1`) for privileged clipboard/data-device control on Wayland.
- **Important symbols/configuration**:
  - Protocol is explicitly **experimental/unstable**; interface compatibility can break.
  - Core interfaces:
    - `zwlr_data_control_manager_v1` (v2): creates `data_source` and per-seat `data_device`, has `destroy`.
    - `zwlr_data_control_device_v1` (v2): `set_selection`, `set_primary_selection` (since v2), emits `data_offer`, `selection`, `primary_selection` (since v2), `finished`; `error.used_source`.
    - `zwlr_data_control_source_v1` (v1): source-side MIME offers, `send`, `cancelled`; `error.invalid_offer`.
    - `zwlr_data_control_offer_v1` (v1): receiver-side `receive`, MIME `offer`, `destroy`.
  - Uses `wl_seat` binding and FD-based data transfer (`arg type="fd"`).
- **Dependencies**: Wayland core objects (`wl_seat`), compositor support for protocol + optional primary selection, generated bindings in Qt Wayland stack.
- **Integration role**: Defines IPC contract that Qt’s Wayland components can use to observe/control selection/clipboard flows, including clipboard-manager behavior.
- **Risks**:
  - **Security/privilege**: protocol grants clipboard control to privileged clients.
  - **Protocol correctness**: reusing a source after `set_selection`/`set_primary_selection` is an error.
  - **Lifecycle hazards**: clients must destroy replaced offers/sources; handle `finished`/`cancelled`.
  - **Compatibility**: unstable protocol + version-gated features (`since="2"`).
- **Study notes**:
  - Event order matters: `data_offer` then per-MIME `offer` events, then `selection`/`primary_selection`.
  - `NULL` source unsets selection/primary selection.
  - Primary selection requests may be ignored if compositor does not support it.

