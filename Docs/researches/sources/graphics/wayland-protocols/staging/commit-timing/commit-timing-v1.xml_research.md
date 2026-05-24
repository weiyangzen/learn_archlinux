# Research: sources/graphics/wayland-protocols/staging/commit-timing/commit-timing-v1.xml

Source group: `group-022193-b480391e4ba4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/wayland-protocols/staging/commit-timing/README`

### Purpose
Defines the extension name (“Commit Timing Protocol”) and maintainer ownership for this staging Wayland protocol.

### Important symbols / configuration
- Maintainer: Derek Foreman (`@derekf`, Collabora).
- No behavioral config, API schema, or versioning details in this file.

### Dependencies
- Implicitly depends on the XML protocol spec in the same directory for actual API semantics.

### Integration role
- Repository metadata/documentation anchor for ownership and contact.
- Useful for governance/review routing rather than runtime behavior.

### Risks
- Very sparse; if used alone, it provides no implementation guidance.
- Maintainer info can drift stale without process checks.

### Study notes
- Treat this as a pointer file; the XML is the authoritative technical source.

---

## FILE: `sources/graphics/wayland-protocols/staging/commit-timing/commit-timing-v1.xml`

### Purpose
Defines staging Wayland protocol `commit_timing_v1` for attaching a presentation-time constraint to a surface commit: “present as close as possible to, but not before, target time”.

### Important symbols / configuration
- Protocol/global:
  - `wp_commit_timing_manager_v1` (version `1`): factory to create per-surface timers.
  - Warning text explicitly marks this as **testing/staging**: compatible changes may come with version bumps; incompatible changes require new major extension.
- Manager interface:
  - Error enum `commit_timer_exists` (`0`): only one timer per `wl_surface`.
  - Requests:
    - `get_timer(id, surface)` -> `wp_commit_timer_v1`
    - `destroy` (destructor for manager object only)
- Timer interface:
  - `wp_commit_timer_v1` (version `1`): per-surface timing controller.
  - Error enum:
    - `invalid_timestamp` (`0`) for bad `tv_nsec`
    - `timestamp_exists` (`1`) when already set
    - `surface_destroyed` (`2`) when surface is gone
  - Requests:
    - `set_timestamp(tv_sec_hi, tv_sec_lo, tv_nsec)` before `wl_surface.commit`
    - `destroy` (does not clear already-applied timing constraints)
- Time representation:
  - Seconds split into high/low 32-bit unsigned fields (`tv_sec_hi`, `tv_sec_lo`) plus nanoseconds (`tv_nsec`).
  - Time is in compositor presentation clock domain.

### Dependencies
- Core Wayland type dependency: `wl_surface`.
- Runtime semantic dependency on compositor presentation clock and compositor scheduling/latching behavior.
- Practical coexistence with other readiness constraints (e.g., buffer fences), as described in protocol text.

### Integration role
- Client-side pacing primitive for latency/jitter control in rendering pipelines.
- Extends commit metadata without changing ordered-commit semantics of Wayland.
- Fits between content production timing and compositor presentation policy.

### Risks
- Staging instability: protocol/API behavior may evolve.
- Clock-domain mismatch risk if client does not correctly map to compositor presentation clock.
- One-timer-per-surface and one-pending-timestamp constraints can trigger protocol errors in complex frame schedulers.
- Destroy semantics can surprise implementers: object destruction does not retroactively remove existing constraints.

### Study notes
- Verify valid `tv_nsec` bounds (`0..999,999,999`) in client bindings to avoid `invalid_timestamp`.
- Model timer lifecycle tightly with `wl_surface` lifecycle to avoid `surface_destroyed`.
- Confirm compositor support and behavior under mixed timestamped/untimestamped commits, since ordering is preserved but timing intent may interact with readiness conditions.

