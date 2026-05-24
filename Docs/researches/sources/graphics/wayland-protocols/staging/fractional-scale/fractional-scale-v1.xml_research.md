# Research: sources/graphics/wayland-protocols/staging/fractional-scale/fractional-scale-v1.xml

Source group: `group-022207-b7bcb4e6f059`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/wayland-protocols/staging/fractional-scale/README`

**Purpose**
- Minimal module marker for the staging `wp_fractional_scale` protocol and maintainer ownership.

**Important symbols / configuration**
- No protocol/runtime symbols here.
- Maintainer metadata: Kenny Levinsen (`kl@kl.wtf`, `@kennylevinsen`).

**Dependencies**
- None directly in this file; acts as pointer to the XML protocol spec in same directory.

**Integration role**
- Repository navigation and provenance: indicates who owns/specifies behavior for this staging protocol.

**Risks**
- Very low technical risk, but sparse content means implementation teams must rely on XML/comments elsewhere for real semantics.

**Study notes**
- Treat as metadata only; all behavioral details live in `fractional-scale-v1.xml`.

---

### FILE: `sources/graphics/wayland-protocols/staging/fractional-scale/fractional-scale-v1.xml`

**Purpose**
- Defines Wayland staging protocol `fractional_scale_v1` for compositor-suggested **fractional** rendering scale per `wl_surface`.
- Enables clients to render non-integer scale buffers while keeping `wl_surface` buffer scale at `1`, typically via `wp_viewport`.

**Important symbols / configuration**
- Protocol: `fractional_scale_v1`.
- Interface: `wp_fractional_scale_manager_v1` (global factory).
  - `destroy` (manager teardown).
  - `get_fractional_scale(id, surface)` creates per-surface addon object.
  - Error enum: `fractional_scale_exists` if multiple addons requested for one `wl_surface`.
- Interface: `wp_fractional_scale_v1` (per-surface object).
  - `destroy` (stop scale notifications).
  - Event `preferred_scale(scale: uint)`.
- Scale encoding: `scale` is numerator over denominator `120` (e.g., 180 => 1.5x).

**Dependencies**
- Core Wayland: `wl_surface`.
- Viewporter protocol usage is explicitly referenced (`wp_viewport`) for destination rectangle mapping.
- Client-side buffer allocation logic must follow compositor’s preferred fractional scale.

**Integration role**
- Bridges compositor output scaling policy and client buffer generation.
- Typical flow: bind manager global → call `get_fractional_scale` for a surface → receive `preferred_scale` updates → resize/render buffer accordingly and set viewport destination to logical surface size.
- Important for crisp rendering on mixed-DPI / fractional-scale environments.

**Risks**
- Rounding ambiguity: subsurface position/size rounding is explicitly unspecified; can cause cross-compositor inconsistencies.
- Protocol misuse risk: creating multiple `wp_fractional_scale_v1` on one surface triggers protocol error.
- If clients ignore `preferred_scale`, visual quality/perf may degrade (blurry scaling or unnecessary large buffers).
- Staging status implies potential evolution and compatibility churn.

**Study notes**
- Key invariant: keep `wl_surface` buffer scale at `1`; express scaling through buffer dimensions + viewport destination.
- Toplevel rounding rule is defined (“halfway away from zero”); subsurface rounding must be tested compositor-by-compositor.
- Denominator `120` is central for conversion; audit client math paths for precision and resize churn handling.

