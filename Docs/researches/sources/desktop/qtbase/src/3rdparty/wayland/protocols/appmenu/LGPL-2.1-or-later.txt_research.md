# Research: sources/desktop/qtbase/src/3rdparty/wayland/protocols/appmenu/LGPL-2.1-or-later.txt

Source group: `group-014051-200f517f911c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/3rdparty/wayland/protocols/appmenu/LGPL-2.1-or-later.txt`
- **Purpose**: Full legal text of LGPL-2.1-or-later bundled for the appmenu Wayland protocol artifact.
- **Important symbols/configuration**: Defines key LGPL concepts and obligations, especially for libraries and linked executables (`Section 2`, `Section 5`, `Section 6`), redistribution conditions, and no-warranty clauses (`Section 15-16`).
- **Dependencies**: Legal dependency for any distributed artifact declared as LGPL-2.1-or-later.
- **Integration role**: Serves as the authoritative license file referenced by attribution metadata and REUSE annotations in this directory.
- **Risks**: Compliance risk if distribution flow does not satisfy LGPL requirements (source/object relinking expectations, notices, license copy delivery).
- **Study notes**: Read together with local SPDX/REUSE metadata to verify declared license and copyright are consistent.

### `sources/desktop/qtbase/src/3rdparty/wayland/protocols/appmenu/REUSE.toml`
- **Purpose**: Machine-readable REUSE metadata for license/copyright attribution.
- **Important symbols/configuration**:
  - `version = 1`
  - `[[annotations]]` over `["LGPL-2.1-or-later.txt", "appmenu.xml"]`
  - `precedence = "closest"`
  - `SPDX-FileCopyrightText = ["Copyright 2017 David Edmundson"]`
  - `SPDX-License-Identifier = "LGPL-2.1-or-later"`
- **Dependencies**: REUSE/SPDX tooling and repository compliance checks.
- **Integration role**: Normalizes legal metadata for both protocol spec and license file in this subtree.
- **Risks**: If files are added/renamed without updating annotations, automated compliance checks can drift.
- **Study notes**: Cross-check with inline SPDX block in `appmenu.xml` and `qt_attribution.json`.

### `sources/desktop/qtbase/src/3rdparty/wayland/protocols/appmenu/appmenu.xml`
- **Purpose**: Wayland protocol definition for associating a window/surface with a DBus appmenu endpoint.
- **Important symbols/configuration**:
  - Protocol: `appmenu`
  - Interface `org_kde_kwin_appmenu_manager` (v1):
    - Request `create(new_id org_kde_kwin_appmenu, object wl_surface)`
  - Interface `org_kde_kwin_appmenu` (v1):
    - Request `set_address(service_name: string, object_path: string)`
    - Request `release` (destructor)
  - Description constraints: object should be on session bus before `set_address`; strings should follow Latin-1 formatting per DBus expectations.
- **Dependencies**: Wayland core object `wl_surface`; DBus naming/path semantics; compositor/client codegen that consumes Wayland XML protocol specs.
- **Integration role**: Source protocol contract used by Qt Wayland-related components (as attributed in local Qt metadata) to expose KDE appmenu linkage.
- **Risks**: Runtime mismatch if DBus service/path are invalid or not registered; protocol is version `1` only (feature evolution requires explicit versioning path); encoding expectation (Latin-1 wording) may be mishandled by clients.
- **Study notes**: This file is the functional center; legal files only govern reuse/distribution.

### `sources/desktop/qtbase/src/3rdparty/wayland/protocols/appmenu/qt_attribution.json`
- **Purpose**: Qt third-party attribution manifest for this protocol bundle.
- **Important symbols/configuration**:
  - Identity: `"Id": "appmenu"`, `"Name": "Wayland KDE DBus Menu Protocol"`
  - Usage/module: `"QDocModule": "qtwaylandcompositor"`, `"QtUsage": "Used in the Qt Wayland platform plugin"`
  - Upstream reference: `"DownloadLocation": ".../plasma-wayland-protocols/.../appmenu.xml"`, `"Version": "1"`
  - License mapping: `"LicenseId": "LGPL-2.1-or-later"`, `"LicenseFile": "LGPL-2.1-or-later.txt"`
- **Dependencies**: Qt’s attribution/compliance pipeline and documentation tooling.
- **Integration role**: Connects source file (`appmenu.xml`) with licensing and provenance metadata required for Qt distribution.
- **Risks**: Metadata drift (upstream URL/version/license) can cause compliance/reporting inaccuracies.
- **Study notes**: Confirms intended consumption context and should stay aligned with `REUSE.toml` + SPDX in `appmenu.xml`.

