# Research: sources/graphics/wayland-protocols/stable/tablet/tablet-v2.xml

Source group: `group-022187-6461937771b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/wayland-protocols/stable/tablet/README`

**Purpose**
- Minimal module marker for the stable tablet protocol area.
- Declares maintainer ownership/contact for protocol stewardship.

**Important symbols/configuration**
- Maintainer: `Peter Hutterer <peter.hutterer@who-t.net>` (`@whot`).

**Dependencies**
- No technical/runtime dependency details in this file.

**Integration role**
- Entry-point metadata for humans navigating protocol sources; points to who reviews/spec-evolves tablet protocol changes.

**Risks**
- Sparse content: no versioning, scope, or migration hints here; consumers must rely on `tablet-v2.xml`.

**Study notes**
- Treat this as ownership metadata only; all behavior is in the XML spec.

---

## FILE: `sources/graphics/wayland-protocols/stable/tablet/tablet-v2.xml`

**Purpose**
- Canonical Wayland stable protocol spec (`tablet_v2`) for graphics tablet input: tablet devices, tools, pads, and pad subcontrols (ring/strip/dial), with event sequencing and object lifecycle rules.

**Important symbols/configuration**
- Core interfaces:
  - `zwp_tablet_manager_v2`: root access via `get_tablet_seat(wl_seat)`.
  - `zwp_tablet_seat_v2`: emits discovery events `tablet_added`, `tool_added`, `pad_added`.
  - `zwp_tablet_v2`: tablet identity metadata (`name`, `id`, `path`, `bustype` since v2), `done`, `removed`.
  - `zwp_tablet_tool_v2`: stylus/tool state stream (`proximity_*`, `down/up`, motion/axes/button, `frame`), tool metadata (`type`, serial, Wacom ID, capabilities), cursor role via `set_cursor`.
  - `zwp_tablet_pad_v2`: pad-level metadata/focus/buttons and grouping.
  - `zwp_tablet_pad_group_v2`: per-group composition (buttons/rings/strips/dials), modes, `mode_switch`.
  - `zwp_tablet_pad_ring_v2`, `zwp_tablet_pad_strip_v2`, `zwp_tablet_pad_dial_v2`: per-control events + `frame`, feedback hooks.
- Protocol patterns:
  - Initial descriptive bursts terminated by `done`.
  - Runtime input grouped by `frame` as atomic hardware-state boundary.
  - Explicit object destruction requirements on `removed` events.
- Enums/units:
  - Tool `type`, capability enum, button states, tablet `bustype`.
  - Normalized ranges: pressure/distance `[0,65535]`, strip `[0,65535]`, slider `[-65535,65535]`.
  - Physical/semantic units: tilt/rotation degrees, dial `value120` detent fractions.
- Versioning:
  - Interface version is `2`; notable additions include tablet `bustype` and pad-group `dial`.

**Dependencies**
- Wayland core types/interfaces: `wl_seat`, `wl_surface`, fixed-point values, serial semantics, surface role rules.
- Linux input taxonomy implied for `bustype` values (`linux/input.h` BUS_* definitions).
- External enrichment path: `path` strings may be used with `libwacom` (explicitly mentioned).
- Behavioral interoperability with compositor policy (tool retention, grabs, mode switching behavior).

**Integration role**
- Defines compositor-client contract for tablet ecosystems beyond `wl_pointer`, including multi-device and multi-tool reuse.
- Separates discovery (seat/tablet/tool/pad objects) from live input streams, enabling robust client-side device modeling and per-feature UI mapping.
- Supports advanced UX: per-tool cursor surfaces, mode-aware pad feedback, source-aware kinetic interactions (ring/strip).

**Risks**
- Ordering sensitivity: clients must respect `done`/`frame` boundaries and serial gating; misordering yields incorrect state/UI.
- Lifecycle hazards: failing to destroy objects after `removed` can leak resources or keep stale mappings.
- Compositor policy variance: tool removal timing, grabs, reserved pad buttons, and mode behavior are not fully deterministic.
- Capability sparsity: virtual/emulated devices may omit IDs/paths/bustype/serial; code must tolerate partial metadata.
- Cursor-role errors: `set_cursor` can raise protocol error if `wl_surface` role constraints are violated.
- Unit confusion risk: mixing wheel `degrees` and `clicks`, or assuming all axes are physical vs normalized.

**Study notes**
- Model it as two pipelines: `discovery burst -> static cache` and `runtime events -> per-frame state apply`.
- Track state per `zwp_tablet_tool_v2` object, not per tablet alone; tool identity may persist across tablets if serial exists.
- For pad UX, treat `mode_switch(serial)` as trigger to refresh all relevant feedback strings immediately.
- Build robust fallback paths for missing metadata and compositor-specific behavior.

