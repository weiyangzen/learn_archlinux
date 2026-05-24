# Research: sources/desktop/qtbase/src/3rdparty/wayland/protocols/xdg-shell/xdg-shell-unstable-v6.xml

Source group: `group-014077-d6ebe63a7f5b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/3rdparty/wayland/protocols/xdg-shell/REUSE.toml`

- **Purpose**: REUSE/SPDX metadata for license attribution of bundled XDG shell protocol XML files.
- **Important configuration/symbols**:
  - `version = 1` (REUSE schema version).
  - Two `[[annotations]]` blocks:
    - `path = "xdg-shell.xml"` with MIT license and expanded copyright list.
    - `path = "xdg-shell-unstable-v6.xml"` with MIT license and comment `missing from qt_atttribution.json`.
  - `precedence = "closest"` indicates nearest-path annotation takes priority.
- **Dependencies**: Depends on REUSE tooling and the presence of the referenced XML files.
- **Integration role**: Compliance layer for Qt’s third-party source import; complements but does not replace `qt_attribution.json`.
- **Risks**:
  - Attribution drift: explicit note that unstable v6 XML is missing from Qt attribution JSON can cause audit/release inconsistencies.
  - Typo risk in ecosystem: comment references `qt_atttribution.json` (double `tt`) while actual file is `qt_attribution.json`.
- **Study notes**: Treat this as legal metadata, not runtime protocol logic; verify sync with Qt attribution manifests during updates.

## FILE: `sources/desktop/qtbase/src/3rdparty/wayland/protocols/xdg-shell/qt_attribution.json`

- **Purpose**: Qt third-party attribution entry for Wayland XDG Shell protocol package.
- **Important configuration/symbols**:
  - `Id`: `wayland-xdg-shell-protocol`
  - `QDocModule`: `qtwaylandcompositor`
  - `QtUsage`: used by Qt Wayland compositor and platform plugin.
  - `Files`: only `xdg-shell.xml` (stable spec).
  - Versioning/source metadata: `Version` `1.18`, upstream `Homepage` and `DownloadLocation`.
  - License fields point to MIT and `../MIT_LICENSE.txt`.
- **Dependencies**: Qt documentation/compliance pipeline; upstream wayland-protocols release metadata.
- **Integration role**: Bridges bundled upstream protocol file to Qt’s legal/distribution reporting.
- **Risks**:
  - Does not list `xdg-shell-unstable-v6.xml`, matching the REUSE comment and creating a probable compliance gap.
  - Version pin (`1.18`) can become stale relative to imported XML revisions.
- **Study notes**: Cross-check `Files` coverage against actual directory contents whenever protocol XMLs are added/updated.

## FILE: `sources/desktop/qtbase/src/3rdparty/wayland/protocols/xdg-shell/xdg-shell-unstable-v6.xml`

- **Purpose**: Unstable v6 XDG shell Wayland protocol definition (`xdg_shell_unstable_v6`), older pre-stable interface set.
- **Important symbols/configuration**:
  - Core interfaces: `zxdg_shell_v6`, `zxdg_positioner_v6`, `zxdg_surface_v6`, `zxdg_toplevel_v6`, `zxdg_popup_v6`.
  - Lifecycle/control primitives: `ping`/`pong`, `configure`/`ack_configure`, role creation (`get_toplevel`, `get_popup`), popup `grab`.
  - Error enums guard protocol misuse (e.g., invalid popup parent, invalid positioner, invalid input).
  - Positioning model includes anchor/gravity/constraint adjustment and offset.
- **Dependencies**:
  - Wayland core objects/types: `wl_surface`, `wl_seat`, `wl_output`.
  - Compositor/client behavior contract for serial handling and configure sequencing.
- **Integration role**: Legacy compatibility spec for components still supporting unstable-v6 protocol names (`zxdg_*_v6`).
- **Risks**:
  - Deprecated/unstable semantics can diverge from stable `xdg_wm_base` behavior and features.
  - Easy client-side protocol errors around ordering (role assignment, first configure, popup stacking/topmost destruction rules).
  - Missing attribution entry in `qt_attribution.json` (seen in REUSE comment) is a process risk.
- **Study notes**: Compare one-to-one with stable XML when debugging compatibility; key migration signal is `zxdg_*_v6` namespace.

## FILE: `sources/desktop/qtbase/src/3rdparty/wayland/protocols/xdg-shell/xdg-shell.xml`

- **Purpose**: Stable XDG shell Wayland protocol definition (`xdg_shell`) used for desktop window/popup management.
- **Important symbols/configuration**:
  - Global entrypoint: `xdg_wm_base` (version `6`) replaces unstable `zxdg_shell_v6`.
  - Core interfaces: `xdg_positioner`, `xdg_surface`, `xdg_toplevel`, `xdg_popup`.
  - Robust error model includes `unresponsive`, `invalid_serial`, `invalid_size`, `defunct_role_object`, etc.
  - Versioned additions:
    - `xdg_positioner` since v3: `set_reactive`, `set_parent_size`, `set_parent_configure`.
    - `xdg_toplevel` since v4/v5/v6: `configure_bounds`, `wm_capabilities`, `state.suspended`.
    - `xdg_popup` since v3: `reposition`, `repositioned`.
  - Strong sequencing rules: initial commit without buffer, configure/ack handshake, role/lifecycle constraints.
- **Dependencies**:
  - Wayland core protocol (`wl_surface`, `wl_output`, `wl_seat`) and compositor policy behavior.
  - Downstream codegen/bindings generation from XML protocol schema.
- **Integration role**: Primary protocol contract for Qt Wayland compositor/plugin behavior for modern desktop surfaces and popups.
- **Risks**:
  - High behavioral complexity: serial consumption and ack ordering can trigger protocol disconnects.
  - Feature negotiation risk if clients ignore `wm_capabilities` and issue unsupported requests.
  - State handling drift between compositor and client if configure sequences are not applied atomically.
- **Study notes**: For implementation/debugging, focus on three critical flows: `ping/pong` liveness, `configure/ack_configure` correctness, and popup grab/reposition lifecycle.

