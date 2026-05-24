# Research: sources/desktop/qtbase/src/3rdparty/wayland/protocols/scaler/qt_attribution.json

Source group: `group-014061-2c4c997dec67`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/3rdparty/wayland/protocols/scaler/REUSE.toml`
- **Purpose**: REUSE compliance metadata for the scaler protocol artifact in this directory.
- **Important symbols/config**:
  - `version = 1`: REUSE spec file format version.
  - `[[annotations]]` for `path = "scaler.xml"` with `precedence = "closest"`.
  - Declares `SPDX-FileCopyrightText` and `SPDX-License-Identifier = "MIT"`.
- **Dependencies**: Consumed by license/compliance tooling (REUSE/SPDX scanners), not runtime code.
- **Integration role**: Ensures the vendored Wayland protocol XML has explicit machine-readable licensing, likely used in Qt’s third-party attribution/compliance pipeline.
- **Risks**:
  - Drift if `scaler.xml` changes location/name without updating annotation path.
  - Potential mismatch risk if license text in XML and SPDX tag diverge over time.
- **Study notes**: Small but critical for legal automation; verify similar `REUSE.toml` patterns across sibling protocol dirs for consistency.

### `sources/desktop/qtbase/src/3rdparty/wayland/protocols/scaler/qt_attribution.json`
- **Purpose**: Qt third-party attribution manifest entry for the Wayland scaler protocol.
- **Important symbols/config**:
  - `Id`: `wayland-scaler-protocol`.
  - `QDocModule`: `qtwaylandcompositor`; `QtUsage`: used in compositor API.
  - `Files`: `scaler.xml`.
  - Upstream provenance: `Version: "2"`, `DownloadLocation` (Weston protocol path), `Homepage`.
  - License fields: `LicenseId`, `License`, `LicenseFile`, `Copyright`.
- **Dependencies**: Qt documentation/release tooling that aggregates third-party notices and license info.
- **Integration role**: Bridges vendored protocol file to Qt-facing attribution/docs so consumers know origin, usage, and license.
- **Risks**:
  - Stale `DownloadLocation` or `Version` can misrepresent upstream basis.
  - If `LicenseFile` path changes, attribution packaging could break.
- **Study notes**: Compare with other `qt_attribution.json` entries to confirm schema consistency and whether version tracks protocol interface version or upstream package snapshot.

### `sources/desktop/qtbase/src/3rdparty/wayland/protocols/scaler/scaler.xml`
- **Purpose**: Canonical Wayland protocol definition (`scaler`) for surface cropping/scaling extension objects.
- **Important symbols/config**:
  - Protocol/interface versions: `wl_scaler` v2, `wl_viewport` v2.
  - `wl_scaler`:
    - `get_viewport(id, surface)` creates one `wl_viewport` per `wl_surface`.
    - Error enum `viewport_exists` when duplicate viewport is requested.
    - `destroy` unbinds global scaler object.
  - `wl_viewport`:
    - Requests: `set` (legacy combined), `set_source` (since 2), `set_destination` (since 2), `destroy`.
    - Error enum `bad_value` for invalid dimensions.
    - Semantics: source rect and destination size are independent, double-buffered, applied on next `wl_surface.commit`.
    - Unset conventions: `set_source(width,height)=(-1.0,-1.0)`, `set_destination(width,height)=(-1,-1)`.
    - Coordinate ordering explicitly tied to `wl_surface` transform/scale before viewport crop/scale.
- **Dependencies**:
  - Relies on core Wayland objects/protocol semantics: `wl_surface`, `wl_buffer`, `wl_surface.commit`, `attach`, `set_buffer_transform`, `set_buffer_scale`.
  - Typically consumed by protocol code generators and compositor/client implementations.
- **Integration role**:
  - Defines wire contract used by Qt Wayland compositor/client-side support to decouple buffer size from logical surface size via crop+scale.
  - Enables protocol-generated bindings/stubs in Qt’s Wayland stack.
- **Risks**:
  - Version/feature mismatch between peers (v1 vs v2 behaviors) can cause missing requests or protocol errors.
  - Invalid dimension handling (`bad_value`) is strict; caller bugs surface as protocol disconnects.
  - Out-of-buffer source rectangles intentionally yield undefined content, which can become rendering artifacts/security-review concern if assumptions are wrong.
  - Double-buffered state means sequencing bugs around `commit` are easy to introduce.
- **Study notes**:
  - Focus on lifecycle invariants: one viewport per surface, inert behavior after surface destroy, state removal on viewport destroy.
  - Pay attention to coordinate-space transitions and unset sentinel values; these are common interop bug sources.
  - For migration/maintenance, prefer v2 split calls (`set_source`/`set_destination`) over monolithic `set` where possible.

