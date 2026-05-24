# Research: sources/graphics/wayland-protocols/staging/tearing-control/tearing-control-v1.xml

Source group: `group-022212-6457dfb76fcc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/wayland-protocols/staging/tearing-control/README`

### Purpose
Minimal metadata file identifying this staging protocol as **“Tearing control protocol”** and naming the maintainer.

### Important symbols / configuration
- Maintainer contact:
  - `Xaver Hugl <xaver.hugl@gmail.com>`
  - handle: `@Zamundaaa`

### Dependencies
- No technical dependency declarations in this file; it is documentation metadata only.

### Integration role
- Acts as ownership and contact pointer for protocol evolution/review in `wayland-protocols` staging.

### Risks
- No behavioral/runtime risk in the file itself.
- Process risk: only maintainer metadata means implementation details must be sourced from XML spec.

### Study notes
- Use this file to identify who governs changes/questions.
- Treat it as index/ownership, not normative protocol behavior.

---

## FILE: `sources/graphics/wayland-protocols/staging/tearing-control/tearing-control-v1.xml`

### Purpose
Defines Wayland staging protocol `tearing_control_v1` that lets clients express whether a `wl_surface` should prioritize **tear-free vsync** or **low-latency async (tearing-allowed)** presentation.

### Important symbols / configuration
- Protocol name: `tearing_control_v1`
- Interfaces:
  - `wp_tearing_control_manager_v1` (global factory, `version="1"`)
  - `wp_tearing_control_v1` (per-surface extension, `version="1"`)
- Manager requests:
  - `get_tearing_control(id, surface)` creates one tearing-control object per `wl_surface`
  - `destroy` (destructor)
- Manager error enum:
  - `error.tearing_control_exists = 0` if surface already associated
- Per-surface enum:
  - `presentation_hint.vsync = 0` (tear-free preference)
  - `presentation_hint.async = 1` (latency preference, tearing acceptable)
- Per-surface requests:
  - `set_presentation_hint(hint)` (double-buffered; applied with `wl_surface.commit`)
  - `destroy` (destructor; reverts hint to `vsync` on next commit)

### Dependencies
- Core Wayland objects/semantics:
  - `wl_surface`
  - `wl_surface.commit` for state application timing
- Potential interaction caveat with EGL/Vulkan-managed surfaces:
  - Spec says clients using APIs that internally manage commits for a surface should not directly use this extension on that same surface.

### Integration role
- Optional policy hint channel from client to compositor for frame presentation mode.
- Compositor retains authority: may ignore hints due to hardware limits, surface state, or user preferences.
- Staging-status protocol warning indicates evolving API surface (versioned compatibility expectations).

### Risks
- Protocol misuse:
  - Creating multiple tearing objects for one surface triggers `tearing_control_exists`.
  - Using it directly on surfaces already managed by graphics API integration layers can conflict.
- Behavioral assumptions:
  - Client cannot assume async hint is always honored.
- Lifecycle pitfalls:
  - If `wl_surface` is destroyed, object becomes inert and should be destroyed by client.
  - Hint changes are not immediate; commit boundary matters.

### Study notes
- Key model: **hint, not guarantee**.
- Track object lifetime tightly with `wl_surface`.
- For compositor/client implementations, validate commit-time state transitions and fallback-to-vsync behavior on object destruction.
- Because it is staging, expect possible additive changes with interface version bumps.

