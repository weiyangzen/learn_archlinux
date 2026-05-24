# Research: sources/graphics/wayland-protocols/unstable/tablet/tablet-unstable-v2.xml

Source group: `group-022233-68e084af7fbf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wayland-protocols/unstable/tablet/README`
- **Purpose:** Minimal ownership metadata for the unstable tablet protocol subtree.
- **Important symbols/configuration:** No protocol schema; only maintainer identity (`Peter Hutterer`).
- **Dependencies:** None directly; organizationally tied to Wayland protocol maintenance workflow.
- **Integration role:** Acts as a maintenance pointer for contributors/reviewers, not runtime behavior.
- **Risks:** Extremely sparse; no versioning, compatibility, or migration guidance here, so implementers must rely on XML specs.
- **Study notes:** Treat this file as provenance/contact only; all technical semantics are in `tablet-unstable-v1.xml` and `tablet-unstable-v2.xml`.

## `sources/graphics/wayland-protocols/unstable/tablet/tablet-unstable-v1.xml`
- **Purpose:** Defines unstable v1 Wayland tablet protocol for tablet devices and tools (`zwp_tablet_manager_v1`, `zwp_tablet_seat_v1`, `zwp_tablet_v1`, `zwp_tablet_tool_v1`).
- **Important symbols/configuration:**  
  - Manager/seat discovery path: `get_tablet_seat(wl_seat)` then `tablet_added`/`tool_added`.  
  - Tool lifecycle and batching: descriptive burst ending in `done`; dynamic input grouped by `frame`.  
  - Tool capabilities/types enums: `type`, `capability`, `button_state`, plus `error.role` for cursor-role conflicts.  
  - Axis semantics: normalized `pressure/distance/slider`; physical units for `tilt/rotation/wheel` in **0.01 degree integer units**.
  - Cursor binding via `set_cursor` with serial checks and wl_surface role constraints (shared role model with pointer cursor per description).
- **Dependencies:** Core Wayland objects `wl_seat`, `wl_surface`; expected ecosystem use of device `path` with `libwacom`; protocol codegen from XML in compositor/client stacks.
- **Integration role:** Client-compositor contract for stylus proximity, contact (`down/up`), motion/axes/buttons, per-seat multi-tablet handling, and static device/tool identity exchange.
- **Risks:**  
  - Marked experimental/backward-incompatible by design; clients must expect protocol churn.  
  - Compositor policy variability (`removed`, grab/proximity behavior) can create behavior differences across compositors.  
  - Event ordering is critical; mishandling `frame` boundaries or synthetic releases around proximity changes can cause state bugs.
- **Study notes:** Focus on the three-phase flow: discovery (`tablet_added`/`tool_added`) -> descriptor burst (`...done`) -> runtime framed events; explicitly model optional descriptor events (`id`, `path`, serial/hardware ids).

## `sources/graphics/wayland-protocols/unstable/tablet/tablet-unstable-v2.xml`
- **Purpose:** Transitional unstable v2 copy of tablet protocol, explicitly marked as superseded by stable protocol; retained for backward compatibility.
- **Important symbols/configuration:**  
  - Keeps v1 core objects with `v2` names, and extends seat with `pad_added`.  
  - Adds full pad stack: `zwp_tablet_pad_v2`, `zwp_tablet_pad_group_v2`, `zwp_tablet_pad_ring_v2`, `zwp_tablet_pad_strip_v2`.  
  - Pad mode model: group-scoped `modes` + `mode_switch(time, serial, mode)`; feedback APIs (`set_feedback`) for buttons/rings/strips keyed by latest mode-switch serial.  
  - Unit/type changes vs v1 tool axes: `tilt`, `rotation`, `wheel.degrees` move to `fixed` **degrees** (not 0.01-degree ints).  
  - Cursor role rule text is stricter: surface can only be cursor for one tablet tool; prior use by different tool is protocol error.
- **Dependencies:** Same core Wayland deps (`wl_seat`, `wl_surface`), plus stronger compositor support requirements for pad grouping/modes and focus enter/leave semantics.
- **Integration role:** Bridges old clients/compositors while introducing tablet-pad input model (buttons/rings/strips, grouped modes, focus and feedback loops) that maps closer to advanced tablet hardware.
- **Risks:**  
  - Dual-protocol landscape (unstable v2 copy vs stable canonical) increases negotiation/compatibility complexity.  
  - Unit changes from v1 can silently break clients if assumptions are reused without version gating.  
  - Serial-scoped feedback requests are ignored when stale, so clients need strict last-serial tracking to avoid no-op UX.
- **Study notes:** Prioritize version-aware parsing paths: separate v1/v2 axis units and cursor semantics; implement robust mode-switch state machines for pad groups and immediate feedback updates after mode changes.

