# Research: sources/graphics/wayland-protocols/stable/presentation-time/presentation-time.xml

Source group: `group-022186-7fa936a5a75f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/wayland-protocols/stable/presentation-time/README`

**Purpose**
- Minimal module marker for the stable Wayland `presentation-time` protocol.
- Identifies maintainer ownership for spec stewardship.

**Important symbols/configuration**
- Maintainer: `Pekka Paalanen <pekka.paalanen@collabora.co.uk> (@pq)`.
- No protocol mechanics or config in this file.

**Dependencies**
- Organizationally depends on Wayland protocol repo structure (`stable/...`), but no technical declarations here.

**Integration role**
- Serves as metadata/entry point alongside the XML spec file.
- Useful for tracing spec authority and potential upstream discussion/contact path.

**Risks**
- Very sparse; implementers cannot rely on README for behavior details.
- Risk of assuming README has normative guidance (it does not).

**Study notes**
- Treat this as administrative metadata only.
- All technical behavior must be derived from `presentation-time.xml`.

---

### FILE: `sources/graphics/wayland-protocols/stable/presentation-time/presentation-time.xml`

**Purpose**
- Defines stable Wayland protocol `presentation_time` for accurate frame presentation feedback.
- Enables clients (notably media/rendering apps) to align submission timing with actual display presentation for smooth playback and A/V sync.

**Important symbols/configuration**
- Protocol: `presentation_time`.
- Interfaces:
  - `wp_presentation` (version `2`): global entrypoint.
    - Requests: `destroy`, `feedback(surface -> wp_presentation_feedback)`.
    - Event: `clock_id(clk_id)` defines compositor presentation clock domain.
    - Errors: `invalid_timestamp` (`tv_nsec` range violation), `invalid_flag`.
  - `wp_presentation_feedback` (version `2`): one-shot object per `wl_surface.commit`.
    - Events: `sync_output(output)`, `presented(...)` (destructor), `discarded` (destructor).
    - Bitfield enum `kind`: `vsync`, `hw_clock`, `hw_completion`, `zero_copy`.
- Timestamp/sequence model:
  - 64-bit seconds split as `tv_sec_hi/tv_sec_lo`, plus `tv_nsec`.
  - `refresh` is predicted nanoseconds until next refresh (version-dependent guidance for variable refresh outputs).
  - `seq_hi/seq_lo` form 64-bit retrace counter (GLX_OML MSC-compatible when available).

**Dependencies**
- Wayland core objects: `wl_surface`, `wl_output`, `wl_surface.commit` lifecycle.
- Platform clock support (POSIX `clock_gettime` style `clockid_t` semantics implied).
- Compositor/display pipeline telemetry (vblank/retrace/hardware timing) for richer flags and accurate `presented` data.

**Integration role**
- Client flow:
  1. Bind `wp_presentation`.
  2. Receive stable `clock_id`.
  3. Before/around `wl_surface.commit`, call `feedback(surface)` to create callback object.
  4. Consume terminal result: `presented` (with timing/quality metadata) or `discarded`.
- Compositor responsibilities:
  - Keep clock domain consistent per client connection.
  - Emit per-commit feedback and correctly destroy feedback objects via terminal events.
  - Provide conservative/accurate flags; avoid overstating hardware guarantees.

**Risks**
- Clock-domain misuse: comparing presentation timestamps with unrelated clocks (input/event clocks may differ).
- Invalid `tv_nsec` handling or incorrect timestamp splitting can trigger fatal protocol errors.
- Misinterpretation of `refresh` on VRR/non-constant refresh outputs (version 1 vs 2 behavior differs).
- Over-trusting `kind` flags may produce wrong QoS decisions if compositor/hardware fidelity is weak.
- Missing `sync_output` in multi-output scenarios can reduce client prediction accuracy.

**Study notes**
- Key semantic point: feedback is for a specific committed content update, not generic surface state.
- `presented` timestamp means first light emission approximation, not necessarily same instant as scanout counter reference when path latency exists.
- `discarded` is normal for superseded updates; clients must handle it as non-exceptional.
- For performance analysis tooling, combine `presented` time, `refresh`, and `seq` only when clock and output assumptions are validated.

