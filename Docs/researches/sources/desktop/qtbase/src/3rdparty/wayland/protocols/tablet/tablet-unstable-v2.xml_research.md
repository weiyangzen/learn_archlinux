# Research: sources/desktop/qtbase/src/3rdparty/wayland/protocols/tablet/tablet-unstable-v2.xml

Source group: `group-014063-4c7be1f87d8d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/3rdparty/wayland/protocols/tablet/REUSE.toml`

- **Purpose**: REUSE compliance metadata for the bundled Wayland tablet protocol XML.
- **Important symbols/config**:
  - `version = 1`: REUSE spec format version.
  - `[[annotations]]` for `path = "tablet-unstable-v2.xml"` with `precedence = "closest"`.
  - Declares `SPDX-FileCopyrightText` and `SPDX-License-Identifier = "MIT"`.
- **Dependencies**: Depends on REUSE/SPDX tooling conventions; points at sibling XML file.
- **Integration role**: Ensures license scanners and Qt compliance pipelines can attribute the vendored protocol correctly.
- **Risks**:
  - Filename/path drift would break annotation coverage.
  - If XML is updated upstream without metadata update, compliance mismatch can occur.
- **Study notes**:
  - This file does not affect runtime behavior; it is purely legal/compliance infrastructure.

---

### `sources/desktop/qtbase/src/3rdparty/wayland/protocols/tablet/qt_attribution.json`

- **Purpose**: Qt third-party attribution record for Wayland tablet protocol inclusion.
- **Important symbols/config**:
  - `Id: "wayland-tablet-protocol"`, `Name`, `QDocModule: "qtwaylandcompositor"`.
  - `QtUsage`: used in Qt Wayland platform plugin.
  - `Files: "tablet-unstable-v2.xml"` ties attribution to actual vendored source.
  - Source provenance: `DownloadLocation` from `wayland-protocols` cgit.
  - License block: `LicenseId: "MIT"`, `LicenseFile: "../MIT_LICENSE.txt"`.
  - Version string: `"unstable v2, version 1"`.
- **Dependencies**: Consumed by Qt documentation/licensing attribution tooling; references sibling MIT license text.
- **Integration role**: Bridges technical inclusion and legal disclosure in Qt deliverables.
- **Risks**:
  - `Description` is empty; weaker internal discoverability.
  - “unstable” protocol version means API semantics may diverge from future stable protocol while attribution still appears static.
- **Study notes**:
  - Good place to confirm provenance when auditing vendored protocol updates.

---

### `sources/desktop/qtbase/src/3rdparty/wayland/protocols/tablet/tablet-unstable-v2.xml`

- **Purpose**: Canonical Wayland protocol definition for tablet input (`tablet_unstable_v2`) used to generate client/server protocol bindings.
- **Important symbols/config**:
  - Protocol/interface namespace is `zwp_*_v2`, **interface version is mostly `1`**.
  - Core manager/seat discovery chain:
    - `zwp_tablet_manager_v2.get_tablet_seat(wl_seat) -> zwp_tablet_seat_v2`
    - Seat emits `tablet_added`, `tool_added`, `pad_added`.
  - Tool model (`zwp_tablet_tool_v2`):
    - Static descriptors before `done`: `type`, `hardware_serial`, `hardware_id_wacom`, repeated `capability`.
    - Runtime events grouped by `frame`: proximity, contact (`down/up`), motion/axes (`pressure`, `distance`, `tilt`, `rotation`, `slider`, `wheel`), `button`.
    - `set_cursor` assigns `wl_surface` role; protocol `error.role` on role conflict.
  - Tablet model (`zwp_tablet_v2`): static identity (`name`, `id`, `path`) then `done`; no motion events itself.
  - Pad model:
    - `zwp_tablet_pad_v2` plus `group`, `ring`, `strip` sub-objects.
    - Mode system via `zwp_tablet_pad_group_v2.mode_switch` and feedback requests (`set_feedback`) keyed by serial.
    - Ring/strip interactions include `source`, value event (`angle`/`position`), optional `stop`, then `frame`.
  - Lifecycle discipline: most objects have explicit `destroy`; `removed` events require client cleanup.
- **Dependencies**:
  - Wayland core types: `wl_seat`, `wl_surface`, fixed-point and object/new_id semantics.
  - Typically paired with Wayland scanner-generated code and Qt Wayland plugin/compositor integration.
  - Mentions `libwacom`-relevant `path` usage (informational, not hard dependency in protocol file).
- **Integration role**:
  - Defines ABI contract between compositor and Qt Wayland client-side handling for advanced tablet + pad input.
  - Enables high-fidelity stylus/pad workflows beyond generic pointer input.
- **Risks**:
  - Explicitly marked **experimental/unstable**; backward-incompatible revisions are expected across protocol generations.
  - Event ordering/frame semantics are strict; incorrect client state handling can cause missed presses/releases or inconsistent tool state.
  - Serial-coupled feedback requests (`mode_switch` serial) are easy to misuse and silently ignored when stale.
  - Cursor role constraints can trigger protocol errors if a `wl_surface` is reused improperly.
- **Study notes**:
  - Focus first on event sequencing invariants: `initial descriptive burst -> done`, runtime batching by `frame`, removal cleanup obligations.
  - Treat tool/tablet/pad as separate lifecycles; don’t assume pointer-like single-device behavior.
  - For behavior debugging, map logs around `proximity_in/out`, `down/up`, `button`, `frame`, and pad `mode_switch` serials.

