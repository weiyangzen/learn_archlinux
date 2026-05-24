# Research: sources/desktop/qtbase/src/3rdparty/wayland/protocols/viewporter/qt_attribution.json

Source group: `group-014067-512564df6191`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/3rdparty/wayland/protocols/viewporter/REUSE.toml`
- **Purpose:** REUSE/SPDX metadata for the vendored `viewporter.xml` protocol file.
- **Important symbols/configuration:**
  - `version = 1` selects REUSE spec format version.
  - `[[annotations]]` entry targets `path = "viewporter.xml"` with `precedence = "closest"`.
  - Declares `SPDX-FileCopyrightText` and `SPDX-License-Identifier = "MIT"`.
- **Dependencies:** Depends on REUSE-compatible license scanning/compliance tooling.
- **Integration role:** Supplies machine-readable licensing for Qt’s third-party Wayland protocol copy, supporting audits and packaging.
- **Risks:** If this file and actual source headers diverge, automated compliance output can become incorrect.
- **Study notes:** `precedence = "closest"` implies this annotation should override broader parent-level metadata for this file.

## `sources/desktop/qtbase/src/3rdparty/wayland/protocols/viewporter/qt_attribution.json`
- **Purpose:** Qt third-party attribution manifest entry for Wayland Viewporter protocol.
- **Important symbols/configuration:**
  - Identity: `"Id": "wayland-viewporter-protocol"`, `"Name": "Wayland Viewporter Protocol"`.
  - Qt linkage: `"QDocModule": "qtwaylandcompositor"`, `"QtUsage": "Used in the Qt Wayland Compositor API"`.
  - Provenance: version `"1"`, upstream `DownloadLocation`, homepage.
  - Licensing: `"LicenseId": "MIT"`, `LicenseFile` points to `../MIT_LICENSE.txt`.
- **Dependencies:** Consumed by Qt attribution/legal documentation tooling and release metadata pipelines.
- **Integration role:** Bridges vendored protocol file to Qt module docs/compliance output and upstream source traceability.
- **Risks:** Stale `DownloadLocation` or mismatched `Version` can mislead provenance checks; incorrect `LicenseFile` path can break legal-report generation.
- **Study notes:** This is metadata only; protocol behavior is defined in `viewporter.xml`.

## `sources/desktop/qtbase/src/3rdparty/wayland/protocols/viewporter/viewporter.xml`
- **Purpose:** Canonical Wayland protocol spec for `viewporter` extension (`wp_viewporter`/`wp_viewport`) enabling crop+scale semantics on `wl_surface`.
- **Important symbols/configuration:**
  - Interfaces:
    - `wp_viewporter` (global factory): `get_viewport`, `destroy`, error `viewport_exists`.
    - `wp_viewport` (per-surface state): `set_source`, `set_destination`, `destroy`.
  - Error enums in `wp_viewport`: `bad_value`, `bad_size`, `out_of_buffer`, `no_surface`.
  - State model: crop/scale state is **double-buffered** and applied at `wl_surface.commit`.
  - Unset conventions:
    - `set_source(-1.0, -1.0, -1.0, -1.0)` unsets source rect.
    - `set_destination(-1, -1)` unsets destination size.
  - Coordinate ordering explicitly depends on prior `wl_surface` transform/scale steps.
- **Dependencies:** Relies on core Wayland objects/types (`wl_surface`, `wl_buffer`, fixed/int args, commit lifecycle) and protocol-codegen consumers in Qt/Wayland stacks.
- **Integration role:** Defines wire-level contract that Qt Wayland compositor/client-side bindings can generate from and enforce at runtime.
- **Risks:**
  - Easy client-side misuse around coordinate spaces and non-integer source sizes.
  - Lifecycle hazards when surface is destroyed (`no_surface`) but viewport object still referenced.
  - Out-of-buffer validation happens on state application, so errors may appear delayed until commit.
- **Study notes:**
  - Distinguish source-rectangle rules from destination-size rules; they are independent but jointly determine final surface size.
  - Pay attention to when protocol errors are raised immediately vs. on commit-time state application.
  - This file includes full MIT license text inline, aligning with REUSE and attribution metadata.

