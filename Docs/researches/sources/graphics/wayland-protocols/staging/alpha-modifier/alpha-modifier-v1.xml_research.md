# Research: sources/graphics/wayland-protocols/staging/alpha-modifier/alpha-modifier-v1.xml

Source group: `group-022190-c56fff153a0f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/wayland-protocols/staging/alpha-modifier/README`

**Purpose**
- Minimal metadata file naming the protocol (“Alpha modifier protocol”) and maintainer contact.

**Important symbols/configuration**
- Maintainer: Xaver Hugl (`xaver.hugl@kde.org`, `@Zamundaaa`).

**Dependencies**
- No technical/runtime dependencies declared here; serves project/process metadata.

**Integration role**
- Helps ownership/routing for protocol discussions, reviews, and issue escalation.

**Risks**
- Very sparse documentation; implementers must rely on XML spec for behavior details.

**Study notes**
- Treat this file as provenance/ownership only; pair with `alpha-modifier-v1.xml` for all semantics.


### FILE: `sources/graphics/wayland-protocols/staging/alpha-modifier/alpha-modifier-v1.xml`

**Purpose**
- Defines a **staging Wayland protocol** (`alpha_modifier_v1`) allowing clients to set a per-surface alpha multiplier, potentially offloaded by compositor/KMS.

**Important symbols/configuration**
- Interfaces:
  - `wp_alpha_modifier_v1` (manager)
  - `wp_alpha_modifier_surface_v1` (per-`wl_surface` alpha control)
- Manager requests:
  - `destroy` (destructor; does not destroy child objects)
  - `get_surface(id, surface)` to bind one modifier object to one `wl_surface`
- Manager errors:
  - `already_constructed` when `wl_surface` already has a modifier object
- Surface requests:
  - `destroy` (equivalent to resetting multiplier to `UINT32_MAX`, double-buffered semantics)
  - `set_multiplier(factor: uint)` where `0` = fully transparent, `UINT32_MAX` = fully opaque
- Surface errors:
  - `no_surface` if underlying `wl_surface` was destroyed
- State model:
  - Multiplier is **double-buffered** and applied on `wl_surface.commit`.

**Dependencies**
- Relies on core Wayland object lifecycle and commit semantics (`wl_surface`).
- Semantics depend on compositor blending space; exact visual meaning can be undefined unless another extension defines blending space.

**Integration role**
- Extends surface composition control without changing buffer content.
- Enables compositor-side/global alpha behavior (including for buffers lacking alpha channel, where alpha=1 baseline is assumed).

**Risks**
- Protocol is explicitly in **testing/staging** phase; compatibility can evolve (version bumps for backward-compatible changes, new major for incompatible).
- Ambiguous blending-space semantics may lead to compositor-to-compositor visual differences.
- Lifecycle pitfalls: surface modifier must be destroyed before `wl_surface`, otherwise requests error.

**Study notes**
- Verify client implementations respect one-modifier-per-surface invariant and double-buffered timing.
- Check compositor behavior for non-alpha buffers and rounding/precision at extremes (`0`, `UINT32_MAX`).
- Track future revisions since this is not yet a stable protocol.

