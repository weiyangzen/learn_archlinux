# Research: sources/graphics/wayland-protocols/staging/fifo/fifo-v1.xml

Source group: `group-022206-2df270bc9836`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/wayland-protocols/staging/fifo/README`

**Purpose**
- Minimal metadata stub for the staging `fifo` protocol.
- Declares maintainer ownership for protocol evolution/review.

**Important symbols/configuration**
- Maintainer: `Derek Foreman <derek.foreman@collabora.com> (@derekf)`.

**Dependencies**
- No technical/runtime content here; acts as governance metadata alongside protocol XML.

**Integration role**
- Helps downstream contributors know who to contact for design questions, review, and compatibility changes in this staging protocol.

**Risks**
- Sparse documentation: no usage guidance, lifecycle notes, or compositor/client expectations in README itself.

**Study notes**
- Treat this README as pointer metadata only; technical behavior is entirely in `fifo-v1.xml`.

---

### FILE: `sources/graphics/wayland-protocols/staging/fifo/fifo-v1.xml`

**Purpose**
- Defines Wayland staging protocol `fifo_v1` to add a **display-refresh-cycle-based readiness constraint** for surface updates.
- Lets clients coordinate commits so a frame can be guaranteed to persist at least one refresh cycle under normal latching behavior.

**Important symbols/configuration**
- Protocol/interface versions:
  - `protocol name="fifo_v1"`
  - `wp_fifo_manager_v1` (version `1`)
  - `wp_fifo_v1` (version `1`)
- Manager requests:
  - `destroy` (destructor)
  - `get_fifo(id: new_id wp_fifo_v1, surface: wl_surface)`
- Manager errors:
  - `already_exists` (`0`): only one fifo object per `wl_surface`.
- Per-surface fifo requests:
  - `set_barrier`: sets a `fifo_barrier` condition when committed state applies; barrier clears after following non-tearing latching deadline (or earlier for forward progress).
  - `wait_barrier`: marks update as not ready while barrier exists.
  - `destroy` (destructor).
- Fifo errors:
  - `surface_destroyed` (`0`) for requests after associated `wl_surface` is gone.
- Buffering model:
  - `set_barrier` and `wait_barrier` are **double-buffered surface state** (`wl_surface.commit` semantics).

**Dependencies**
- Direct Wayland dependency on `wl_surface` object lifecycle and commit model.
- Semantics rely on compositor timing concepts: latching deadlines, refresh cycles, tearing/non-tearing paths.
- Intended to be combined with other pacing signals (frame callbacks/timestamps).

**Integration role**
- Client side: create one fifo object per surface, attach barrier/wait operations to specific commits.
- Compositor side: enforce/ignore constraints based on visibility/subsurface sync/off-screen policy.
- Fits presentation/throttling pipelines where explicit refresh-bound gating is needed beyond fence readiness.

**Risks**
- Staging warning: protocol is in testing phase; compatible changes may arrive with version bumps.
- Constraint is not absolute:
  - compositor may clear early for forward progress,
  - may ignore for synchronized subsurfaces or non-updated/off-screen/occluded surfaces.
- Misuse risk in multi-component apps: only attach-driving component should typically own fifo operations.
- Lifecycle hazards: issuing requests after surface destruction triggers fatal protocol error.

**Study notes**
- Core mental model: `set_barrier` creates a temporary refresh-bound gate; `wait_barrier` makes a later commit wait on that gate.
- Do not assume universal throttling; always pair with frame callbacks/timestamps for robust pacing across compositor policies.
- One-object-per-surface invariant is key for architecture decisions in layered clients/toolkits.

