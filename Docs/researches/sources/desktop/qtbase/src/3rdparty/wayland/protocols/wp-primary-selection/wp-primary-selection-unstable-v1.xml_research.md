# Research: sources/desktop/qtbase/src/3rdparty/wayland/protocols/wp-primary-selection/wp-primary-selection-unstable-v1.xml

Source group: `group-014071-26ee1f3e1e81`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/3rdparty/wayland/protocols/wp-primary-selection/REUSE.toml`

- **Purpose**: REUSE compliance metadata for the bundled Wayland primary selection protocol file.
- **Important symbols/config**:
  - `version = 1`: REUSE spec format version.
  - `[[annotations]]` scoped to `path = "wp-primary-selection-unstable-v1.xml"`.
  - `precedence = "closest"`: this annotation should take nearest-path precedence.
  - `SPDX-FileCopyrightText = "Copyright 2015, 2016 Red Hat"`.
  - `SPDX-License-Identifier = "MIT"`.
- **Dependencies**: Depends on REUSE/SPDX tooling conventions; references the XML file in same directory.
- **Integration role**: Enables license scanners and Qt’s compliance workflows to correctly classify third-party protocol source licensing.
- **Risks**:
  - If file path changes and annotation is not updated, compliance automation may miss license attribution.
  - Metadata and attribution must stay aligned with `qt_attribution.json` and XML header.
- **Study notes**: This file carries no runtime behavior; it is purely legal/compliance infrastructure.

## FILE: `sources/desktop/qtbase/src/3rdparty/wayland/protocols/wp-primary-selection/qt_attribution.json`

- **Purpose**: Qt third-party attribution manifest entry for the Wayland Primary Selection Protocol.
- **Important symbols/config**:
  - `Id`: `wayland-primary-selection-protocol`.
  - `QDocModule`: `qtwaylandcompositor`.
  - `QtUsage`: used in Qt Wayland platform plugin.
  - `Files`: `wp-primary-selection-unstable-v1.xml`.
  - `Version`: `1`.
  - `DownloadLocation`: points to wayland-protocols 1.18 raw XML.
  - License fields: `LicenseId`/`License` = MIT, `LicenseFile` = `../MIT_LICENSE.txt`.
- **Dependencies**:
  - Tied to Qt’s attribution/documentation pipeline.
  - Refers to upstream Wayland project (`wayland.freedesktop.org`) and local MIT license file.
- **Integration role**: Provides machine-readable provenance/licensing and usage context for this vendored protocol inside QtBase/QtWayland.
- **Risks**:
  - Version drift: local XML may diverge from linked upstream URL over time.
  - Incorrect module/usage metadata could mislead downstream compliance or docs generation.
- **Study notes**: This is metadata glue between vendored protocol artifacts and Qt legal/docs systems.

## FILE: `sources/desktop/qtbase/src/3rdparty/wayland/protocols/wp-primary-selection/wp-primary-selection-unstable-v1.xml`

- **Purpose**: Defines the unstable Wayland protocol `wp_primary_selection_unstable_v1` for X-style primary selection (select-to-copy, middle-click paste semantics).
- **Important symbols/config**:
  - **Protocol name/version**: `wp_primary_selection_unstable_v1`; interfaces are `..._v1` and declared `version="1"`.
  - **Interfaces**:
    - `zwp_primary_selection_device_manager_v1`: factory/global; requests `create_source`, `get_device(seat)`, `destroy`.
    - `zwp_primary_selection_device_v1`: per-seat device; request `set_selection(source, serial)`; events `data_offer`, `selection`; `destroy`.
    - `zwp_primary_selection_offer_v1`: receiving side; request `receive(mime_type, fd)`; event `offer(mime_type)`; `destroy`.
    - `zwp_primary_selection_source_v1`: source side; request `offer(mime_type)`; events `send(mime_type, fd)`, `cancelled`; `destroy`.
  - **Data-transfer model**: fd-based IPC transfer; receiver requests MIME type, owner writes data then closes fd.
  - **Focus/serial semantics**:
    - Selection events with non-NULL offer only for keyboard-focused client.
    - Requests should use a recent input serial for compositor validation.
- **Dependencies**:
  - Core Wayland types/protocol behavior, especially `wl_seat` and Wayland object/event/request lifecycle.
  - Client/compositor implementations that generate bindings from XML protocol definitions.
- **Integration role**:
  - Acts as authoritative schema for generated protocol bindings used by Qt Wayland components.
  - Supplies interoperability contract between Qt clients/compositor behavior and Wayland ecosystem for primary selection.
- **Risks**:
  - It is explicitly **unstable** (`unstable-v1`): potential incompatibility with future protocol revisions.
  - Serial/focus rules are strict; misuse can cause ignored selection requests or unexpected NULL selections.
  - fd lifecycle handling is error-prone (must close promptly; handle peer disappearance/cancel paths).
  - Event ordering requirements (`data_offer` then `offer` MIME advertisements) must be respected.
- **Study notes**:
  - Trace end-to-end flow: source creation → MIME advertise → `set_selection` → consumer receives `data_offer/selection` → `receive` → source `send`.
  - Compare semantics with `wl_data_device` clipboard flow to understand overlap vs primary-selection-specific behavior.


