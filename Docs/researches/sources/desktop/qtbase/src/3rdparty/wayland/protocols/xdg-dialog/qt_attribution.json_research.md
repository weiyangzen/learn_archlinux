# Research: sources/desktop/qtbase/src/3rdparty/wayland/protocols/xdg-dialog/qt_attribution.json

Source group: `group-014074-78445959fbfa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/3rdparty/wayland/protocols/xdg-dialog/REUSE.toml`

- **Purpose**: Declares REUSE/SPDX metadata for the `xdg-dialog` protocol asset in Qt’s vendored Wayland protocol tree.
- **Important symbols/configuration**:
  - `version = 1` (REUSE spec format version for this file).
  - `[[annotations]]` entry scoped to `path = "xdg-dialog-v1.xml"`.
  - `precedence = "closest"`: this annotation should win for that file path.
  - SPDX fields:
    - `SPDX-FileCopyrightText = "Copyright 2023 Carlos Garnacho"`
    - `SPDX-License-Identifier = "MIT"`
- **Dependencies**: Depends on REUSE tooling/CI conventions that parse `REUSE.toml` for license compliance.
- **Integration role**: Keeps third-party protocol XML correctly attributed/licensed inside Qt source distribution and compliance checks.
- **Risks**:
  - Drift between this metadata and actual upstream XML copyright/license text.
  - Wrong path or precedence could cause compliance scanners to miss/apply wrong metadata.
- **Study notes**: This is compliance metadata only; no runtime behavior impact.

---

### `sources/desktop/qtbase/src/3rdparty/wayland/protocols/xdg-dialog/qt_attribution.json`

- **Purpose**: Qt third-party attribution manifest entry for the Wayland `xdg-dialog-v1` protocol.
- **Important symbols/configuration**:
  - Identity: `"Id": "xdg-dialog-v1"`, `"Name": "Wayland Dialog Protocol"`, `"Version": "1"`.
  - Qt linkage: `"QDocModule": "qtwaylandcompositor"`, `"QtUsage": "Used in the Qt Wayland platform plugin"`.
  - File mapping: `"Files": "xdg-dialog-v1.xml"`.
  - Licensing: `"LicenseId": "MIT"`, `"License": "MIT License"`, `"LicenseFile": "../MIT_LICENSE.txt"`.
  - Origin/description: homepage and short functional description (“Register toplevel as dialogs”).
- **Dependencies**: Consumed by Qt attribution/documentation/release tooling; references shared license text file path.
- **Integration role**: Provides structured provenance and license disclosure for packaged third-party protocol assets.
- **Risks**:
  - Metadata inconsistency with actual usage (`QtUsage`) or module association.
  - Empty `"DownloadLocation"` may reduce traceability in strict audits.
- **Study notes**: Complements `REUSE.toml`; both should stay aligned for legal metadata integrity.

---

### `sources/desktop/qtbase/src/3rdparty/wayland/protocols/xdg-dialog/xdg-dialog-v1.xml`

- **Purpose**: Defines Wayland unstable/testing protocol `dialog_v1` for marking `xdg_toplevel` windows as dialogs related to a parent toplevel.
- **Important symbols/configuration**:
  - Protocol: `<protocol name="dialog_v1">`.
  - Manager interface: `xdg_wm_dialog_v1` (v1):
    - Error enum: `already_used = 0` when a toplevel is bound to multiple dialog objects.
    - Requests:
      - `destroy` (destructor).
      - `get_xdg_dialog(id:new_id xdg_dialog_v1, toplevel:xdg_toplevel)`.
  - Dialog interface: `xdg_dialog_v1` (v1):
    - Requests:
      - `destroy` (destructor).
      - `set_modal` (modal hint).
      - `unset_modal` (remove modal hint).
  - Behavioral notes encoded in descriptions:
    - Dialog semantics are hints, especially tied to `xdg_toplevel.set_parent`.
    - If associated toplevel is destroyed, dialog object becomes inert.
    - Protocol is in testing phase; versioning warns about compatible vs incompatible evolution.
- **Dependencies**:
  - Depends on core Wayland protocol mechanics and `xdg-shell` objects (`xdg_toplevel`).
  - Intended for compositor/client implementations supporting this extension.
- **Integration role**:
  - Enables Qt Wayland-side integration to express dialog/modality intent to compositors for placement/interaction policy.
  - Acts as vendored protocol spec input for code generation/bindings in the Wayland stack.
- **Risks**:
  - Unstable/testing status can change across versions; integration must handle protocol evolution.
  - `set_modal` is advisory; compositor behavior may vary, so UX/input policy is not guaranteed.
  - Misuse of `get_xdg_dialog` on same toplevel triggers protocol error (`already_used`), potentially disconnecting misbehaving clients.
- **Study notes**:
  - Key semantic split: parent/child relation is still via `xdg_toplevel.set_parent`; this extension adds dialog/modality hints.
  - Modal event filtering is explicitly client-responsibility; compositor may or may not enforce strong modality.

