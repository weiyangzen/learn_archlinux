# Research: sources/graphics/wayland-protocols/stable/xdg-shell/xdg-shell.xml

Source group: `group-022189-df0f60db80b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wayland-protocols/stable/xdg-shell/README`

**Purpose**
- Minimal metadata file identifying this as the stable `xdg-shell` Wayland protocol and listing maintainers.

**Important symbols/configuration**
- No protocol symbols or config knobs here.
- Maintainer identities:
  - Jonas Ådahl (`@jadahl`)
  - Mike Blumenkrantz (`@zmike`)

**Dependencies**
- Indirectly depends on the XML protocol definition in the same directory for actual API semantics.

**Integration role**
- Human-oriented ownership/discovery pointer for contributors and downstream packagers.
- Useful for governance/escalation, not runtime behavior.

**Risks**
- Very sparse; if stale, it can mislead about ownership contacts.

**Study notes**
- Treat as repository metadata only; all technical behavior is in `xdg-shell.xml`.

---

## `sources/graphics/wayland-protocols/stable/xdg-shell/xdg-shell.xml`

**Purpose**
- Canonical wire protocol spec for desktop-style Wayland surfaces (`xdg_shell`, version 7).
- Defines client-compositor contract for toplevel windows and popups, including lifecycle, configure/ack flow, and interactive window operations.

**Important symbols/configuration**
- Core interfaces:
  - `xdg_wm_base`: global entry point (`get_xdg_surface`, `create_positioner`, `ping/pong`).
  - `xdg_surface`: base role carrier and configure sequencing (`ack_configure`, `set_window_geometry`).
  - `xdg_toplevel`: main window role (title/app_id, move/resize, max/fullscreen/minimize, state machine).
  - `xdg_popup`: transient role (grab, dismissal, reposition).
  - `xdg_positioner`: popup placement rules (anchor, gravity, constraint adjustments, reactive behavior).
- Key protocol errors enforce invariants:
  - Role/lifecycle integrity (`role`, `defunct_surfaces`, `defunct_role_object`, `not_constructed`).
  - State/serial correctness (`invalid_surface_state`, `invalid_serial`, `unconfigured_buffer`).
  - Input/value validity (`invalid_input`, `invalid_size`, `invalid_resize_edge`, `invalid_popup_parent`).
- Versioned additions:
  - v2: tiled states.
  - v3: reactive popup positioning/reposition tokens.
  - v4: `configure_bounds`.
  - v5: `wm_capabilities`.
  - v6: `suspended`.
  - v7: constrained-edge states.

**Dependencies**
- Explicit Wayland core types: `wl_surface`, `wl_seat`, `wl_output`; also relies on `wl_surface.commit` semantics and serial/event ordering.
- Depends on compositor policy decisions (many requests are advisory and may be ignored).

**Integration role**
- Primary ABI contract used by:
  - Client toolkits/apps (GTK/Qt/wlroots-based clients) to map/manage windows.
  - Compositors to validate behavior, send configure state, and enforce policy.
- Governs sequencing for initial map:
  - Create role object -> initial empty commit -> receive configure -> `ack_configure` -> attach buffer/commit.
- Governs popup stack discipline and parent-child behavior across mapped/unmapped transitions.

**Risks**
- High sensitivity to event ordering:
  - Mis-acked or stale configure serials trigger `invalid_serial`.
  - Buffer attach before first configure is protocol error.
- Lifecycle pitfalls:
  - Destroying parent objects before children triggers defunct errors.
  - Popup destruction must follow topmost-first nested order.
- Geometry pitfalls:
  - Invalid min/max relationships or non-positive sizes trigger `invalid_size`.
  - Incorrect window geometry can cause clipping or bad compositor placement.
- Capability assumptions:
  - Clients must gate UI/actions by `wm_capabilities`; unsupported requests may be ignored.

**Study notes**
- Focus first on three state machines:
  - `xdg_surface` configure/ack/commit.
  - `xdg_toplevel` state transitions (max/fullscreen/resizing/activated/tiled/constrained).
  - `xdg_popup` grab/dismiss/reposition sequencing.
- Treat compositor as authoritative:
  - Client requests are often intents; effective state arrives via configure events.
- For robust implementations, model serial consumption and per-surface pending/applied state explicitly.

