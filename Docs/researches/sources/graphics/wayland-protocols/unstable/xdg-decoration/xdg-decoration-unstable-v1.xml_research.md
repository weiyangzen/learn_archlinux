# Research: sources/graphics/wayland-protocols/unstable/xdg-decoration/xdg-decoration-unstable-v1.xml

Source group: `group-022235-ff0619143601`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/wayland-protocols/unstable/xdg-decoration/README`

**Purpose**
- Minimal identifier file for the `xdg_decoration` unstable Wayland protocol.
- Declares protocol maintainer/contact: Simon Ser.

**Important symbols/configuration**
- No protocol schema, constants, or behavior here.
- Only maintainer metadata:
  - `Simon Ser <contact@emersion.fr> (@emersion)`

**Dependencies**
- Implicitly tied to the XML spec in the same directory (`xdg-decoration-unstable-v1.xml`).

**Integration role**
- Acts as provenance/ownership metadata for the protocol definition.

**Risks**
- None technically in this file; risk is informational only (if stale maintainer info, escalation path may be unclear).

**Study notes**
- Treat as metadata, not normative behavior.
- Real implementation requirements are entirely in the XML protocol file.

---

## FILE: `sources/graphics/wayland-protocols/unstable/xdg-decoration/xdg-decoration-unstable-v1.xml`

**Purpose**
- Defines unstable Wayland extension `xdg_decoration_unstable_v1` for negotiating client-side vs server-side window decorations on `xdg_toplevel` surfaces.

**Important symbols/configuration**
- Protocol/interface versioning:
  - Protocol name includes unstable marker (`z` prefix + version suffix).
  - Interfaces at `version="2"`.
  - Explicit warning: backward-incompatible changes are allowed between unstable revisions.
- Interface: `zxdg_decoration_manager_v1`
  - `destroy` (destructor): destroys manager object only.
  - `get_toplevel_decoration(id, toplevel)`: creates `zxdg_toplevel_decoration_v1` bound to an `xdg_toplevel`.
  - Version-sensitive behavior:
    - v1: creating decoration after buffer attach/commit is an error (`unconfigured_buffer` class of issues).
    - v2+: creation after attach/commit allowed, with defined initial-mode rules based on prior decoration object history and commits.
- Interface: `zxdg_toplevel_decoration_v1`
  - Lifecycle rule: must be destroyed before its `xdg_toplevel`.
  - `error` enum:
    - `unconfigured_buffer` (0)
    - `already_constructed` (1)
    - `orphaned` (2)
    - `invalid_mode` (3)
  - `mode` enum:
    - `client_side` (1)
    - `server_side` (2)
  - Requests:
    - `destroy`: returns surface toward undecorated/server-decoration-off state at next commit unless replaced.
    - `set_mode(mode)`: client preference hint; compositor may override.
    - `unset_mode`: no specific preference; same commit/configure semantics as `set_mode`.
  - Event:
    - `configure(mode)`: authoritative effective mode from compositor; must be handled via `xdg_surface.configure`/`ack_configure` flow.

**Dependencies**
- Hard dependency on `xdg-shell` objects and sequencing:
  - `xdg_toplevel` (object arg in `get_toplevel_decoration`)
  - `xdg_surface.configure`
  - `xdg_surface.ack_configure`
- Runtime dependency on compositor support for this unstable protocol.

**Integration role**
- Negotiation layer between client and compositor for decoration responsibility.
- Keeps fallback behavior explicit: without successful negotiation, clients self-decorate.
- Participates in Wayland configure/commit state machine; mode changes are synchronized through configure/ack cycles.

**Risks**
- Unstable protocol risk: API/semantics may change across versions.
- High state-machine sensitivity:
  - Incorrect ordering around initial configure/attach/commit can trigger protocol errors.
  - Easy to create configure loops if client naively sends repeated `set_mode` requests.
- Lifecycle hazards:
  - Multiple decoration objects per toplevel (`already_constructed`) and destruction ordering (`orphaned`) errors.

**Study notes**
- Focus on v1 vs v2 `get_toplevel_decoration` semantics; this is the main compatibility trap.
- Implement strict deduping for `set_mode` to avoid self-induced configure churn.
- Treat compositor’s `configure(mode)` as final truth; `set_mode` is advisory, not guaranteed.

