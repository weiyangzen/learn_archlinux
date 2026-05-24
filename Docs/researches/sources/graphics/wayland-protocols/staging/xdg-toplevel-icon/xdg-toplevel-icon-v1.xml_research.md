# Research: sources/graphics/wayland-protocols/staging/xdg-toplevel-icon/xdg-toplevel-icon-v1.xml

Source group: `group-022218-3d535e770699`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/wayland-protocols/staging/xdg-toplevel-icon/README`

### Purpose
Minimal metadata file naming the protocol (`xdg_toplevel_icon`) and maintainer contact. It signals this is a standalone protocol unit within Wayland protocols staging.

### Important symbols/configuration
- Protocol identifier: `xdg_toplevel_icon`
- Maintainer: Matthias Klumpp (`@mak`)

### Dependencies
No technical/runtime dependencies declared here; this is administrative documentation only.

### Integration role
Acts as ownership/discovery metadata for protocol consumers and contributors (who maintains spec changes, review routing).

### Risks
- No status/versioning detail in README itself; users must inspect XML for lifecycle and compatibility details.

### Study notes
- Treat README as index metadata, not normative behavior.
- For implementation behavior, rely on `xdg-toplevel-icon-v1.xml`.


## FILE: `sources/graphics/wayland-protocols/staging/xdg-toplevel-icon/xdg-toplevel-icon-v1.xml`

### Purpose
Defines a **staging Wayland protocol extension** (`xdg_toplevel_icon_v1`) for assigning **per-window (toplevel) icons** via:
- icon theme name (`set_name`)
- raw pixel buffers (`add_buffer`)

It is explicitly in testing/staging: backward-compatible additions may occur with interface version bumps.

### Important symbols/configuration
- Protocol: `xdg_toplevel_icon_v1`
- Interfaces:
  - `xdg_toplevel_icon_manager_v1` (manager/control plane)
  - `xdg_toplevel_icon_v1` (icon data object)
- Manager requests:
  - `create_icon(id)`
  - `set_icon(toplevel, icon|null)` (double-buffered, applied on next `wl_surface.commit`)
  - `destroy`
- Manager events:
  - `icon_size(size)` preferred square edge sizes
  - `done` terminates size advertisement sequence
- Icon requests:
  - `set_name(icon_name)`
  - `add_buffer(buffer, scale)` (wl_shm square buffer only)
  - `destroy`
- Icon errors (`xdg_toplevel_icon_v1.error`):
  - `invalid_buffer` (non-shm/non-square/etc.)
  - `immutable` (mutation after assignment)
  - `no_buffer` (buffer destroyed too early)

### Dependencies
- Core Wayland objects: `wl_buffer`, `wl_surface.commit`
- XDG shell object: `xdg_toplevel`
- Memory path constraint: `wl_buffer` must be `wl_shm`-backed
- External spec dependency: XDG icon theme lookup rules (freedesktop icon theme spec)

### Integration role
- Extends xdg-shell semantics with per-window icon state.
- Supports compositor policy flexibility:
  - compositor may prefer theme-name resolution or pixel data
  - clients can provide both for fallback robustness
- Fits desktop UX components (taskbars, switchers, overviews) that display individual-window icons, not only app-level icons.

### Risks
- **Lifecycle/memory risk:** client must keep icon buffers alive until icon object destruction; premature buffer free triggers protocol error (`no_buffer`).
- **Immutability trap:** once assigned via `set_icon`, icon object becomes immutable; later `set_name`/`add_buffer` is protocol error.
- **Data correctness risk:** strict buffer validation (square + shm-backed); misformatted buffers hard-fail with `invalid_buffer`.
- **Staging stability risk:** as a staging protocol, production code must tolerate evolution/version churn.
- **Commit ordering risk:** icon changes are double-buffered and only apply on next toplevel surface commit; missing commit can appear as “icon not updated”.

### Study notes
- Model icon objects as **build-once then bind**; create a new icon object for updates after assignment.
- Implement robust fallback path: provide both name and multiple buffers (sizes/scales), since compositor choice is policy-driven.
- Treat `icon_size`/`done` as advisory capability signal; compositor may send none, so client should choose sensible defaults.
- When clearing, use `set_icon(..., null)` or empty icon semantics (no name/no buffers) to reset to default icon.

