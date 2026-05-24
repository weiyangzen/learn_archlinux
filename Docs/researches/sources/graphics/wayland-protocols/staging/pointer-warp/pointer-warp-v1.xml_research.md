# Research: sources/graphics/wayland-protocols/staging/pointer-warp/pointer-warp-v1.xml

Source group: `group-022209-01b520594f71`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/wayland-protocols/staging/pointer-warp/README`

**Purpose**
- Minimal metadata file identifying this extension as the `pointer-warp` protocol and listing current maintainers.

**Important symbols/configuration**
- No protocol symbols or runtime config here.
- Maintainer roster is the key governance signal:
  - Neal Gompa
  - Xaver Hugl
  - Matthias Klumpp
  - Vlad Zahorodnii

**Dependencies**
- None declared in this file.

**Integration role**
- Acts as ownership/contact context for the staging protocol directory.
- Useful for downstream packagers, reviewers, and implementers tracking stewardship.

**Risks**
- Functional details are absent; implementers must rely on XML spec for behavior.
- If maintainer info drifts from reality, coordination/debug routing can degrade.

**Study notes**
- Treat as administrative metadata only; pair with `pointer-warp-v1.xml` for all technical behavior.

---

## FILE: `sources/graphics/wayland-protocols/staging/pointer-warp/pointer-warp-v1.xml`

**Purpose**
- Defines staging Wayland extension `pointer_warp_v1` to let clients request pointer repositioning to a surface-local coordinate.

**Important symbols/configuration**
- Protocol: `pointer_warp_v1`
- Interface: `wp_pointer_warp_v1` (version `1`)
- Requests:
  - `destroy` (destructor)
  - `warp_pointer(surface, pointer, x, y, serial)`
- `warp_pointer` arguments:
  - `surface`: `wl_surface`
  - `pointer`: `wl_pointer`
  - `x`, `y`: `fixed` coordinates (surface-local)
  - `serial`: `uint` from pointer `enter` event
- Behavioral guidance (implementation-defined overall):
  - Should honor when target surface has pointer focus (including implicit grab)
  - Should reject incorrect enter serial
  - Should reject coordinates outside surface
  - Enter serial may come from any client surface (not necessarily target one)
- Stability note:
  - Marked testing/staging; compatible changes may bump interface version, incompatible changes require new major extension.

**Dependencies**
- Core Wayland objects: `wl_surface`, `wl_pointer`.
- Explicitly related alternatives for other use-cases: pointer constraints and pointer lock protocols.

**Integration role**
- Adds controlled pointer warp capability to compositor/client stacks where focus + serial validation gate behavior.
- Fits between core pointer event flow and higher-level interaction patterns needing explicit repositioning.

**Risks**
- Interop variance: compositor honoring is implementation-defined, so client behavior may differ across compositors.
- Validation/race complexity: serial correctness and focus timing can cause non-deterministic failures if client timing is weak.
- Misuse risk: attempting to emulate lock/constrain with this protocol is explicitly unreliable.
- Staging churn: API/semantics may evolve before wider stabilization.

**Study notes**
- Key implementation checkpoints:
  - Track latest valid `enter` serial per client.
  - Verify target coordinate bounds before requesting warp.
  - Build fallback UX for rejected/ignored warps.
- For compositor-side review, focus on focus-state checks, serial verification, and rejection behavior consistency.

