# Research: sources/desktop/qtbase/src/3rdparty/wayland/protocols/xdg-decoration/xdg-decoration-unstable-v1.xml

Source group: `group-014073-9c7f9c7231c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/3rdparty/wayland/protocols/xdg-decoration/REUSE.toml`

- **Purpose**: REUSE/SPDX metadata for license compliance of the vendored xdg-decoration protocol file.
- **Important symbols/config**:
  - `version = 1` (REUSE spec format version in use).
  - One `[[annotations]]` entry targeting `xdg-decoration-unstable-v1.xml`.
  - `precedence = "closest"` means this annotation applies at the closest path scope.
  - Declares `SPDX-FileCopyrightText` and `SPDX-License-Identifier = "MIT"`.
- **Dependencies**: Consumed by REUSE/license-scanning tooling; no runtime dependency.
- **Integration role**: Ensures third-party protocol XML in Qt’s tree carries explicit machine-readable copyright/license tags.
- **Risks**:
  - If filename/path changes without updating this file, compliance tooling may miss coverage.
  - Metadata drift vs `qt_attribution.json` can create audit inconsistencies.
- **Study notes**: This file is compliance-only; behavior of Wayland decoration protocol is defined in the XML, not here.

---

### `sources/desktop/qtbase/src/3rdparty/wayland/protocols/xdg-decoration/qt_attribution.json`

- **Purpose**: Qt third-party attribution manifest entry for Wayland xdg-decoration protocol.
- **Important symbols/config**:
  - `Id`: `wayland-xdg-decoration-protocol`
  - `QDocModule`: `qtwaylandcompositor`
  - `QtUsage`: used by Qt Wayland Compositor API and platform plugin.
  - `Files`: `xdg-decoration-unstable-v1.xml`
  - `Version`: `unstable v1, version 1`
  - `DownloadLocation`: pinned upstream raw URL (wayland-protocols 1.18 path)
  - Licensing fields: `LicenseId`/`License` = MIT, `LicenseFile` = `../MIT_LICENSE.txt`
- **Dependencies**: Used by Qt documentation/release/compliance pipelines that enumerate bundled third-party components.
- **Integration role**: Bridges legal + provenance metadata for this vendored protocol into Qt’s attribution system.
- **Risks**:
  - Upstream protocol revisions may outpace this pinned attribution text.
  - Potential confusion between protocol/interface XML versioning (`version="2"` in interfaces) and attribution’s “unstable v1, version 1”.
- **Study notes**: Treat as source-of-truth for legal attribution in Qt packaging, not for wire semantics.

---

### `sources/desktop/qtbase/src/3rdparty/wayland/protocols/xdg-decoration/xdg-decoration-unstable-v1.xml`

- **Purpose**: Wayland protocol definition for negotiating client-side vs server-side decorations on `xdg_toplevel` surfaces.
- **Important symbols/config**:
  - Protocol name: `xdg_decoration_unstable_v1` (explicitly unstable/experimental).
  - Interfaces:
    - `zxdg_decoration_manager_v1` (`version="2"`)
      - `destroy`
      - `get_toplevel_decoration(id, toplevel)`
    - `zxdg_toplevel_decoration_v1` (`version="2"`)
      - Errors: `unconfigured_buffer`, `already_constructed`, `orphaned`, `invalid_mode`
      - Requests: `destroy`, `set_mode(mode)`, `unset_mode`
      - Event: `configure(mode)`
  - Enum `mode`: `client_side=1`, `server_side=2`.
  - Lifecycle/state rules around buffer attachment and initial configure differ between v1 and v2 behavior (notably relaxed in v2).
- **Dependencies**:
  - Relies on core Wayland object model and `xdg-shell` types/events (`xdg_toplevel`, `xdg_surface.configure`, `ack_configure`).
  - Typically fed into protocol code generators used by compositor/client implementations.
- **Integration role**: Defines the wire contract Qt Wayland components use to advertise/request decoration mode and react to compositor-enforced mode changes.
- **Risks**:
  - Unstable protocol: backward-incompatible renames/version bumps are expected across protocol generations.
  - State-machine sensitivity: misordered buffer commits, missing `ack_configure`, or repeated `set_mode` can trigger protocol errors or configure loops.
  - Strict object lifetime constraints (`zxdg_toplevel_decoration_v1` must die before `xdg_toplevel`).
- **Study notes**:
  - Focus on negotiation timeline: create decoration object → mode preference (`set_mode`/`unset_mode`) → compositor `configure(mode)` → client `ack_configure` + commit.
  - Pay attention to v1 vs v2 create-time semantics when reading Qt-side handling for existing attached buffers.

