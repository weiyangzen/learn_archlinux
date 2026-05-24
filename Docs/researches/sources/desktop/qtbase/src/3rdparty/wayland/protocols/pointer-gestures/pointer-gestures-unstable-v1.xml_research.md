# Research: sources/desktop/qtbase/src/3rdparty/wayland/protocols/pointer-gestures/pointer-gestures-unstable-v1.xml

Source group: `group-014058-091da7633d15`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/3rdparty/wayland/protocols/pointer-gestures/REUSE.toml`

- **Purpose**: REUSE metadata declaring SPDX copyright/license for the vendored Wayland pointer-gestures protocol XML.
- **Important symbols/configuration**:
  - `version = 1` (REUSE spec version for this file format).
  - One `[[annotations]]` entry targeting `pointer-gestures-unstable-v1.xml`.
  - `precedence = "closest"` indicates this annotation applies at file-level resolution.
  - `SPDX-FileCopyrightText`: `Copyright 2015, 2016 Red Hat`.
  - `SPDX-License-Identifier`: `MIT`.
- **Dependencies**: Depends on REUSE/SPDX tooling and conventions used by Qt’s compliance pipeline.
- **Integration role**: Provides machine-readable licensing provenance for third-party protocol content inside `qtbase`.
- **Risks**:
  - Drift risk if XML is replaced/renamed without updating `path`.
  - Compliance risk if attribution metadata here diverges from `qt_attribution.json`.
- **Study notes**: This file is compliance-only; no runtime behavior impact.

---

### `sources/desktop/qtbase/src/3rdparty/wayland/protocols/pointer-gestures/pointer-gestures-unstable-v1.xml`

- **Purpose**: Defines the unstable Wayland pointer gestures protocol (`pointer_gestures_unstable_v1`) used to communicate touchpad swipe/pinch gesture semantics from compositor to clients.
- **Important symbols/configuration**:
  - Global interface: `zwp_pointer_gestures_v1` (version `2`).
  - Factory requests:
    - `get_swipe_gesture(id, pointer)` -> `zwp_pointer_gesture_swipe_v1`
    - `get_pinch_gesture(id, pointer)` -> `zwp_pointer_gesture_pinch_v1`
    - `release` destructor (since v2) for the global gesture object.
  - Swipe interface: `zwp_pointer_gesture_swipe_v1` (v2)
    - lifecycle/events: `begin(serial,time,surface,fingers)`, `update(time,dx,dy)`, `end(serial,time,cancelled)`.
  - Pinch interface: `zwp_pointer_gesture_pinch_v1` (v2)
    - lifecycle/events: `begin(...)`, `update(time,dx,dy,scale,rotation)`, `end(...,cancelled)`.
  - Protocol semantics:
    - Three-stage gesture cycle: begin/update/end.
    - Cancellation explicitly signaled; clients should revert temporary gesture state on cancel.
    - No simultaneous pinch/swipe per pointer/seat (enforced compositor-side, implementation-dependent).
    - Marked unstable with explicit forward/backward compatibility policy.
- **Dependencies**:
  - Core Wayland types/interfaces: `wl_pointer`, `wl_surface`, `new_id/object/fixed/uint/int` wire types.
  - Code generation/consumption by Wayland protocol tooling in Qt Wayland stack.
- **Integration role**: Canonical schema that Qt Wayland plugin/compositor side uses to bind, generate stubs, and interpret gesture events across compositor-client boundary.
- **Risks**:
  - Unstable protocol status implies potential incompatibility across compositor/protocol revisions.
  - Client logic risk if it treats updates as committed actions before `end` (especially with `cancelled=1`).
  - Coordinate/scale/rotation interpretation errors can cause UX inconsistencies.
- **Study notes**:
  - `scale` is absolute relative to `begin`; `rotation` is incremental relative to previous event.
  - `release` on global object does **not** invalidate already created swipe/pinch objects.

---

### `sources/desktop/qtbase/src/3rdparty/wayland/protocols/pointer-gestures/qt_attribution.json`

- **Purpose**: Qt third-party attribution manifest entry for the vendored Wayland pointer gestures protocol.
- **Important symbols/configuration**:
  - `Id`: `wayland-pointer-gestures-protocol`
  - `QDocModule`: `qtwaylandcompositor`
  - `QtUsage`: used in Qt Wayland platform plugin.
  - `Files`: `pointer-gestures-unstable-v1.xml`
  - `Version`: `unstable v1, version 2`
  - Source/provenance: `Homepage` + `DownloadLocation` (freedesktop cgit raw XML URL).
  - Licensing fields: `LicenseId`/`License` = MIT, `LicenseFile` = `../MIT_LICENSE.txt`, copyright.
- **Dependencies**:
  - Qt documentation/compliance tooling that consumes `qt_attribution.json`.
  - Alignment with local license text file and REUSE metadata.
- **Integration role**: Human/tool-readable legal attribution bridge connecting vendored file, upstream origin, version, and license terms.
- **Risks**:
  - Metadata staleness if upstream protocol version changes but `Version`/`DownloadLocation` are not updated.
  - Legal consistency risk if attribution differs from `REUSE.toml` or actual file contents.
- **Study notes**: `Description` is empty; functional/technical behavior is not described here, only licensing/provenance context.

