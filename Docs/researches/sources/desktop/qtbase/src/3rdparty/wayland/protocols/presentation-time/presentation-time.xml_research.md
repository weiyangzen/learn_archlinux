# Research: sources/desktop/qtbase/src/3rdparty/wayland/protocols/presentation-time/presentation-time.xml

Source group: `group-014060-0cba96e0bb6d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/3rdparty/wayland/protocols/presentation-time/REUSE.toml`

- **Purpose**: REUSE/SPDX metadata for this third-party protocol directory; declares licensing/copyright attribution for `presentation-time.xml`.
- **Important symbols/configuration**:
  - `version = 1` (REUSE file format version).
  - `[[annotations]]` with `path = "presentation-time.xml"` and `precedence = "closest"` (annotation applies at nearest scope).
  - `SPDX-FileCopyrightText = "Copyright 2013, 2014 Collabora, Ltd."`
  - `SPDX-License-Identifier = "MIT"`
- **Dependencies**: Depends on REUSE/SPDX compliance tooling and downstream license scanners.
- **Integration role**: Supports Qt’s vendored third-party compliance flow by attaching machine-readable license info to the protocol XML.
- **Risks**: If `presentation-time.xml` changes/moves and annotation path is not updated, compliance reports can drift.
- **Study notes**: This file is metadata-only; no runtime behavior.

### FILE: `sources/desktop/qtbase/src/3rdparty/wayland/protocols/presentation-time/presentation-time.xml`

- **Purpose**: Wayland protocol spec (`presentation_time`) defining how clients receive accurate presentation timing feedback for `wl_surface.commit` submissions.
- **Important symbols/configuration**:
  - Interface `wp_presentation` (`version="1"`): requests `feedback(surface, callback)` and event `clock_id(clk_id)`.
  - Fatal `error` enum: `invalid_timestamp`, `invalid_flag`.
  - Interface `wp_presentation_feedback` (`version="1"`): events `sync_output`, `presented`, `discarded`.
  - Bitfield enum `kind`: `vsync`, `hw_clock`, `hw_completion`, `zero_copy`.
  - Timestamp model uses `tv_sec_hi`, `tv_sec_lo`, `tv_nsec` (nanosecond validity range documented as `[0, 999999999]`).
- **Dependencies**:
  - Wayland core objects/interfaces: `wl_surface`, `wl_output`.
  - Platform clock domain semantics via `clock_id` (Linux/glibc note references `clock_gettime()` IDs).
  - Protocol consumers/producers in compositor and client implementations.
- **Integration role**:
  - Lets clients correlate submitted frames with actual on-screen presentation time and output sync behavior.
  - Feeds A/V sync and frame pacing logic with richer signals (`refresh`, `seq_hi/seq_lo`, flags quality metadata).
  - In Qt context, this is vendored protocol input for Qt Wayland compositor-related components.
- **Risks**:
  - Clock-domain misuse (mixing presentation clock with other event clocks) can break timing logic.
  - Misinterpreting `refresh`/sequence semantics on variable refresh outputs can create bad frame prediction.
  - `discarded` handling is essential; assuming every commit gets `presented` is incorrect.
  - Flag reliability is implementation-dependent; clients must not over-trust hardware-related flags.
- **Study notes**:
  - Lifecycle is one-shot: each `wp_presentation_feedback` auto-destroys after `presented` or `discarded`.
  - `sync_output` may be absent if client did not bind the matching `wl_output`.
  - Good candidate to cross-read with generated protocol stubs and compositor-side dispatch code to confirm actual support level.

### FILE: `sources/desktop/qtbase/src/3rdparty/wayland/protocols/presentation-time/qt_attribution.json`

- **Purpose**: Qt third-party attribution manifest entry for this vendored protocol.
- **Important symbols/configuration**:
  - Identifies asset: `"Id": "presentation-time.xml"`, `"Name": "Presentation Time Protocol"`, `"Version": "1"`.
  - Usage mapping: `"QDocModule": "qtwaylandcompositor"`, `"QtUsage": "Used in the Qt Wayland Compositor"`.
  - Provenance: homepage and download URL from `wayland-protocols` 1.18 stable path.
  - License metadata: MIT, license file reference `../MIT_LICENSE.txt`, Collabora copyright.
- **Dependencies**: Consumed by Qt documentation/compliance/release attribution tooling.
- **Integration role**: Connects legal/provenance metadata to the specific vendored protocol file for distribution obligations.
- **Risks**:
  - Description typo (`"presentaton"`) may leak into generated notices/docs.
  - Version/download location can become stale relative to vendored content if updates are not synchronized.
  - Attribution must stay aligned with `REUSE.toml` and actual file contents to avoid compliance inconsistencies.
- **Study notes**: This is governance metadata, not executable config; useful for tracing upstream origin and license chain quickly.

