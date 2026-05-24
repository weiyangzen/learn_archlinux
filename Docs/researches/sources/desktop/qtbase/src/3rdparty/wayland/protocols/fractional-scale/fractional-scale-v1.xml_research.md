# Research: sources/desktop/qtbase/src/3rdparty/wayland/protocols/fractional-scale/fractional-scale-v1.xml

Source group: `group-014054-fdc9ce4a65a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/3rdparty/wayland/protocols/fractional-scale/REUSE.toml`

**Purpose**
- REUSE compliance metadata for the vendored fractional-scale protocol file.

**Important symbols / configuration**
- `version = 1`: REUSE spec format version.
- `[[annotations]]` scoped to `path = "fractional-scale-v1.xml"`.
- `precedence = "closest"`: this annotation should take priority for that file.
- SPDX tags:
  - `SPDX-FileCopyrightText = "Copyright 2022 Kenny Levinsen"`
  - `SPDX-License-Identifier = "MIT"`

**Dependencies**
- Depends on the presence of `fractional-scale-v1.xml` in the same directory.
- Consumed by license/compliance tooling (REUSE/SPDX scanners), not runtime code.

**Integration role**
- Ensures third-party protocol XML is properly attributed and license-tagged inside Qt’s `3rdparty/wayland/protocols` tree.

**Risks**
- Path drift risk: if XML filename/location changes, annotation may silently stop applying.
- Compliance drift if SPDX text here diverges from `qt_attribution.json`.

**Study notes**
- Quick consistency check target: this file, protocol XML copyright block, and `qt_attribution.json` should agree on license/copyright.

---

### `sources/desktop/qtbase/src/3rdparty/wayland/protocols/fractional-scale/fractional-scale-v1.xml`

**Purpose**
- Defines Wayland protocol `fractional_scale_v1` (v1) so a compositor can suggest fractional rendering scale per `wl_surface`.

**Important symbols / configuration**
- Protocol-level guidance:
  - Client should keep `wl_surface` buffer scale at `1`.
  - Use `wp_viewport` destination rectangle to map logical surface size.
  - Buffer size = logical size × intended fractional scale.
- Interface `wp_fractional_scale_manager_v1`:
  - `destroy` (destructor).
  - `get_fractional_scale(id, surface)` creates `wp_fractional_scale_v1` per `wl_surface`.
  - Error enum `fractional_scale_exists` if already associated.
- Interface `wp_fractional_scale_v1`:
  - `destroy` (destructor).
  - Event `preferred_scale(scale: uint)` where scale is numerator over denominator `120` (fixed denominator contract).

**Dependencies**
- Explicitly references core Wayland `wl_surface`.
- Relies on viewport protocol usage (`wp_viewport`) for practical client-side scaling behavior.
- Intended for protocol code generation/consumption by Wayland client/compositor stacks.

**Integration role**
- Acts as vendored protocol spec used by Qt Wayland components/plugins to interoperate with compositors that advertise fractional scale preferences.

**Risks**
- Protocol is preference-based (`preferred_scale`), so client behavior may vary if not honored.
- Rounding behavior is only defined for toplevel surfaces (“halfway away from zero”); subsurface rounding is unspecified, creating potential compositor/client mismatch.
- One-object-per-surface invariant enforced by protocol error; lifecycle bugs can trigger hard protocol errors.

**Study notes**
- Key semantic to remember: `preferred_scale` is not direct float; convert as `scale / 120`.
- For implementation review, focus on object lifetime (`destroy`) and duplicate-association guard handling.

---

### `sources/desktop/qtbase/src/3rdparty/wayland/protocols/fractional-scale/qt_attribution.json`

**Purpose**
- Qt third-party attribution manifest entry for the fractional-scale protocol artifact.

**Important symbols / configuration**
- Identity and packaging:
  - `"Id": "fractional-scale-v1"`, `"Name": "Wayland Fractional Scale Protocol"`, `"Version": "1"`.
- Usage metadata:
  - `"QDocModule": "qtwaylandcompositor"`
  - `"QtUsage": "Used in the Qt Wayland platform plugin"`
- Source mapping:
  - `"Files": "fractional-scale-v1.xml"`
  - `"DownloadLocation"` points to wayland-protocols `1.31` raw XML path.
- Licensing:
  - `"LicenseId": "MIT"`, `"License": "MIT License"`, `"LicenseFile": "../MIT_LICENSE.txt"`.
  - `"Copyright": "Copyright © 2022 Kenny Levinsen"`

**Dependencies**
- Coupled to local file `fractional-scale-v1.xml` and shared license text at `../MIT_LICENSE.txt`.
- Used by Qt documentation/compliance/reporting pipelines.

**Integration role**
- Provides formal legal/provenance metadata for this vendored third-party protocol within Qt’s build/documentation ecosystem.

**Risks**
- Potential metadata skew versus actual vendored XML (version/source URL/license text mismatch).
- `"QtUsage"` and `"QDocModule"` can become stale if integration points move.

**Study notes**
- Good audit triad: `qt_attribution.json` ↔ `REUSE.toml` ↔ XML header/license block.
- Download URL embeds upstream release context (`wayland-protocols` 1.31), useful for provenance tracing.

