# Research: sources/graphics/xserver/hw/kdrive/ephyr/man/Xephyr.man

Source group: `group-022365-3613cb2526cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/xserver/hw/kdrive/ephyr/man/Xephyr.man`

**Purpose**
- Man page for `Xephyr`, describing it as a kdrive-based nested X server that renders into a host X server window.
- Clarifies positioning vs `Xnest`: `Xephyr` is documented as a real X server (not just a proxy), using host-side SHM XImages as its framebuffer path.

**Important symbols / configuration**
- CLI options documented:
  - `-screen <width>x<height>`: set virtual screen size.
  - `-parent <id>`: embed into an existing host window; can combine with `-screen`.
  - `-host-cursor`: reuse host cursor (debug-oriented, negligible perf gain).
  - `-resizeable`: allow window resizing even when not parent-embedded.
  - `-no-host-grab`: disable keyboard/mouse grabbing.
  - `-name <name>`: WM_CLASS.
  - `-title <title>`: WM_NAME.
- Signal/debug controls:
  - `SIGUSR1` toggles paint-debug mode (red rectangles before real paint).
  - `XEPHYR_PAUSE` environment variable controls debug pause in microseconds.
- Inherits standard `Xserver` options in addition to the above.

**Dependencies / external interfaces**
- Runtime dependency on an existing host X display.
- Relies on shared-memory XImage path (implies host X SHM support for intended performance).
- Integrates with window-manager metadata via `WM_CLASS` and `WM_NAME`.
- Uses UNIX signals (`SIGUSR1`) and env vars (`XEPHYR_PAUSE`) as control channels.

**Integration role**
- User/operator-facing operational reference for nested X server usage and debugging.
- Documents embedding behavior (`-parent`) relevant to test harnesses, compositing experiments, and UI-in-window integration scenarios.
- Cross-references `X` and `Xserver` man pages for broader server option context.

**Risks / caveats noted by source**
- Rotated display updates use full blits and are slower; debug mode less useful there.
- `-host-cursor` appearance is static.
- Build warning around `nanosleep`/`-D` flags is acknowledged unresolved (claimed non-breaking).
- Keyboard handling described as basic.
- Mouse button 5 likely unsupported.

**Study notes**
- This file is documentation, not implementation; behavior claims should be verified against current `ephyr` source/options if doing functional or compatibility analysis.
- The signal/env-var debug path (`SIGUSR1`, `XEPHYR_PAUSE`) is a useful anchor for tracing paint/debug code paths in the server implementation.

