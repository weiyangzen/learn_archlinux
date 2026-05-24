# Research: sources/desktop/qtbase/src/3rdparty/wayland/protocols/xdg-activation/xdg-activation-v1.xml

Source group: `group-014072-ae7a16b0980c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/3rdparty/wayland/protocols/xdg-activation/REUSE.toml`

- **Purpose**: REUSE compliance metadata for licensing/copyright of the bundled Wayland protocol XML.
- **Important symbols/config**:
  - `version = 1` (REUSE spec version for this metadata file).
  - `[[annotations]]` scoped to `path = "xdg-activation-v1.xml"`.
  - `precedence = "closest"` indicates this annotation applies at closest path scope.
  - `SPDX-FileCopyrightText` names Aleix Pol Gonzalez and Carlos Garnacho (2020).
  - `SPDX-License-Identifier = "MIT"`.
- **Dependencies**: Depends on REUSE/SPDX tooling conventions; targets local file `xdg-activation-v1.xml`.
- **Integration role**: Ensures third-party protocol file is machine-readable for license audits in Qt’s vendored `3rdparty` tree.
- **Risks**:
  - Drift risk if XML file changes/moves and annotation path is not updated.
  - Compliance risk if upstream license/copyright changes and metadata is not refreshed.
- **Study notes**: This file is governance/compliance only; no runtime behavior.

## `sources/desktop/qtbase/src/3rdparty/wayland/protocols/xdg-activation/qt_attribution.json`

- **Purpose**: Qt third-party attribution manifest entry for the Wayland xdg-activation protocol.
- **Important symbols/config**:
  - `Id`: `wayland-xdg-activation`.
  - `QDocModule`: `qtwaylandcompositor`.
  - `QtUsage`: used in Qt Wayland platform plugin.
  - `Files`: `xdg-activation-v1.xml`.
  - Source metadata: homepage, version (`unstable v1, version 1`), upstream download URL.
  - Licensing: `LicenseId`/`License` = MIT, `LicenseFile` = `../MIT_LICENSE.txt`, copyright.
- **Dependencies**: Consumed by Qt attribution/documentation/release tooling; references local MIT license file and upstream protocol origin.
- **Integration role**: Connects vendored XML to Qt’s legal/documentation surface so consumers know provenance, module usage, and license.
- **Risks**:
  - Attribution staleness if upstream version/link changes.
  - Mismatch risk if `Files` or `LicenseFile` paths diverge from repository layout.
- **Study notes**: Declares this as *unstable* protocol; useful signal for compatibility expectations in downstream code.

## `sources/desktop/qtbase/src/3rdparty/wayland/protocols/xdg-activation/xdg-activation-v1.xml`

- **Purpose**: Wayland protocol definition for cross-client activation/focus handoff via compositor-validated tokens.
- **Important symbols/config**:
  - Protocol: `xdg_activation_v1`.
  - Global interface `xdg_activation_v1`:
    - `get_activation_token(new_id xdg_activation_token_v1)`.
    - `activate(token, wl_surface)`.
    - `destroy`.
  - Token interface `xdg_activation_token_v1`:
    - Setup requests: `set_serial(uint, wl_seat)`, `set_app_id(string)`, `set_surface(wl_surface)`.
    - `commit` to request token generation.
    - Event `done(token)` returns token string.
    - Error enum: `already_used = 0`.
    - `destroy`.
  - Versioning note: marked testing/unstable; compatible changes via interface bump, incompatible via new major extension.
- **Dependencies**:
  - Wayland core types: `wl_surface`, `wl_seat`.
  - External transfer path for token (out-of-band communication).
  - Runtime conventions: `XDG_ACTIVATION_TOKEN` env var, D-Bus `org.freedesktop.Application` `platform_data`.
- **Integration role**:
  - Serves as canonical schema for generated bindings/protocol handling in Qt Wayland components.
  - Enables launchers/apps/compositor coordination for controlled activation and focus-stealing prevention.
- **Risks**:
  - Token validity is intentionally opaque to requester; callers cannot confirm success pre-activation.
  - Compositor may ignore invalid/unknown tokens; behavior can vary by compositor policy.
  - One-time-use semantics (`already_used`) require careful lifecycle handling.
  - Unstable protocol status implies potential future churn.
- **Study notes**:
  - Core flow: requester creates token object → sets optional context (`serial/app_id/surface`) → `commit` → receives `done(token)` → passes token to target client → target calls `activate`.
  - Destructors are explicit; child objects must be destroyed separately as documented.

