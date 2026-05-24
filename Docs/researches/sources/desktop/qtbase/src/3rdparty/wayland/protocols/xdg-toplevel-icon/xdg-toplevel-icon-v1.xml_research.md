# Research: sources/desktop/qtbase/src/3rdparty/wayland/protocols/xdg-toplevel-icon/xdg-toplevel-icon-v1.xml

Source group: `group-014080-0b53b44fb5ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/3rdparty/wayland/protocols/xdg-toplevel-icon/REUSE.toml`

- **Purpose:** REUSE/SPDX metadata for this vendored protocol directory; defines licensing/copyright annotation for the XML protocol file.
- **Important symbols/configuration:**
  - `version = 1` (REUSE schema version).
  - `[[annotations]]` with `path = "xdg-toplevel-icon-v1.xml"` and `precedence = "closest"`.
  - `SPDX-FileCopyrightText` names Matthias Klumpp and David Edmundson (2024).
  - `SPDX-License-Identifier = "MIT"`.
- **Dependencies:** Consumed by REUSE/license-compliance tooling during audits/packaging; no runtime dependency.
- **Integration role:** Ensures third-party Wayland protocol source in Qt carries machine-readable license provenance.
- **Risks:** Copyright line formatting is compact and differs from XML copyright years (2023–2024 vs 2024-only here), which can cause compliance review questions if strict matching is expected.
- **Study notes:** Treat this as compliance metadata, not behavior/spec logic.

## `sources/desktop/qtbase/src/3rdparty/wayland/protocols/xdg-toplevel-icon/qt_attribution.json`

- **Purpose:** Qt third-party attribution manifest entry for the `xdg-toplevel-icon` Wayland protocol.
- **Important symbols/configuration:**
  - `Id`: `wayland-xdg-toplevel-icon-protocol`.
  - `QDocModule`: `qtwaylandcompositor`.
  - `QtUsage`: used by Qt Wayland Compositor API and Qt Wayland platform plugin.
  - `Files`: `xdg-toplevel-icon-v1.xml`.
  - `DownloadLocation`: pinned to wayland-protocols `1.37` staging XML URL.
  - `LicenseId`: `MIT`, `LicenseFile`: `../MIT_LICENSE.txt`.
- **Dependencies:** Qt attribution/doc/license pipeline; ties to upstream Wayland protocol distribution and local MIT license file.
- **Integration role:** Bridges vendored protocol file to Qt’s legal attribution and module-level documentation.
- **Risks:** Version drift risk if local XML changes but `Version`/`DownloadLocation` remain stale; staging protocol status implies potential future updates.
- **Study notes:** Useful anchor for tracing provenance and intended Qt module consumers.

## `sources/desktop/qtbase/src/3rdparty/wayland/protocols/xdg-toplevel-icon/xdg-toplevel-icon-v1.xml`

- **Purpose:** Wayland protocol spec (`xdg_toplevel_icon_v1`) enabling clients to define per-window (toplevel) icons via icon name and/or pixel buffers.
- **Important symbols/configuration:**
  - Protocol: `xdg_toplevel_icon_v1` (testing/staging warning included).
  - Manager interface: `xdg_toplevel_icon_manager_v1` (v1).
  - Icon interface: `xdg_toplevel_icon_v1` (v1).
  - Manager requests: `destroy`, `create_icon`, `set_icon`.
  - Manager events: `icon_size(size)`, `done` (preferred-size announcement sequence).
  - Icon requests: `destroy`, `set_name(icon_name)`, `add_buffer(buffer, scale)`.
  - Errors: `invalid_buffer`, `immutable`, `no_buffer`.
  - Behavioral contract: state is double-buffered and applied on `wl_surface.commit` of associated `xdg_toplevel`.
- **Dependencies:**
  - Wayland core objects/types: `wl_buffer` (must be `wl_shm`-backed, square).
  - XDG shell object: `xdg_toplevel`.
  - XDG icon theme spec for resolving icon names.
- **Integration role:** Defines IPC contract that Qt Wayland components can generate/consume for compositor and client-side icon negotiation and fallback behavior.
- **Risks:**
  - **Protocol maturity:** explicitly in testing phase; forward-compatible changes with version bumps likely.
  - **Lifetime hazards:** `wl_buffer` must outlive icon object; premature destroy triggers `no_buffer`.
  - **Immutability trap:** once assigned via `set_icon`, subsequent mutation (`set_name`/`add_buffer`) is protocol error.
  - **Validation strictness:** non-square/non-`wl_shm` buffers must be rejected (`invalid_buffer`), easy interop failure point.
  - **Policy ambiguity:** compositor may prefer name or buffer; client assumptions about selection can mismatch compositor behavior.
- **Study notes:**
  - Track object lifecycle sequence carefully: create icon -> set name/add buffers -> assign to toplevel -> icon object may be destroyed while assignment persists.
  - `icon_size`/`done` is advisory preference signaling, not mandatory fixed-size negotiation.
  - Empty icon semantics are explicit: equivalent to resetting to default icon.

