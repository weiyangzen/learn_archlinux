# Research: sources/graphics/wlroots/tinywl/meson.build

Source group: `group-022310-7a9409753e8e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wlroots/tinywl/.gitignore`
- **Purpose:** Ignore TinyWL build artifacts and generated protocol headers.
- **Important symbols/configuration:** `tinywl`, `tinywl.o`, `*-protocol.h`.
- **Dependencies implied:** Build may generate protocol headers (typically from Wayland protocol tooling), though generation is not shown in this folder.
- **Integration role:** Keeps the sample directory clean for iterative local builds.
- **Risks:** `*-protocol.h` is broad and could hide intentionally checked-in headers if naming overlaps.
- **Study notes:** Compare ignored outputs with actual build system behavior (`make` vs Meson) to confirm all generated files are covered.

## `sources/graphics/wlroots/tinywl/LICENSE`
- **Purpose:** Places TinyWL under **CC0 1.0 Universal** (public-domain-style dedication).
- **Important symbols/configuration:** Waiver of copyright/related rights; fallback permissive license if waiver is invalid.
- **Dependencies implied:** None at runtime/build time; legal policy only.
- **Integration role:** Makes this example easy to reuse in proprietary or open projects with minimal license friction.
- **Risks:** CC0 disclaims warranties/liability; users must handle third-party rights/patents/trademarks separately.
- **Study notes:** For redistribution in corporate settings, still run standard legal review for patents and bundled dependencies.

## `sources/graphics/wlroots/tinywl/Makefile`
- **Purpose:** Standalone manual build path for `tinywl.c`.
- **Important symbols/configuration:**  
  - `PKGS="wlroots-0.21" wayland-server xkbcommon`  
  - `CFLAGS_PKG_CONFIG!=...`, `LIBS!=...` via `pkg-config`  
  - Compile/link with `-g -Werror -DWLR_USE_UNSTABLE`.
- **Dependencies:** `wlroots-0.21`, `wayland-server`, `xkbcommon`, compiler toolchain, `pkg-config`.
- **Integration role:** Demonstrates minimal external build outside the main wlroots build graph.
- **Risks:** Version pin (`wlroots-0.21`) can break on ABI/API upgrades; `-Werror` may fail on stricter/new compilers; unstable API macro required.
- **Study notes:** Good reference for required compile/link flags when bootstrapping a custom compositor project.

## `sources/graphics/wlroots/tinywl/README.md`
- **Purpose:** Explains TinyWL goals, build/run flow, keybindings, and explicit non-goals.
- **Important symbols/configuration:** Startup command `-s [cmd]`, keybindings `Alt+Escape` and `Alt+F1`, `WAYLAND_DISPLAY` usage.
- **Dependencies:** States `wlroots` and `wayland-protocols`.
- **Integration role:** User/operator guide for running the sample as nested compositor or on TTY.
- **Risks:** Doc/build drift risk (README dependency list vs Makefile specifics/versioning); limitations are substantial (no HiDPI/config/Xwayland/etc.).
- **Study notes:** Treat this as scope boundary documentation; missing features listed here map directly to extension opportunities in `tinywl.c`.

## `sources/graphics/wlroots/tinywl/meson.build`
- **Purpose:** Meson target declaration for TinyWL binary.
- **Important symbols/configuration:** `executable('tinywl', 'tinywl.c', dependencies: wlroots)`.
- **Dependencies:** Assumes a Meson `wlroots` dependency object already exists in parent context.
- **Integration role:** In-tree/simple Meson path contrasting with standalone Makefile path.
- **Risks:** Very thin definition; won’t work standalone unless surrounding Meson project wires `wlroots` and related deps.
- **Study notes:** Useful as minimal Meson pattern, but real projects usually add warnings, feature options, and protocol codegen steps.

## `sources/graphics/wlroots/tinywl/tinywl.c`
- **Purpose:** Minimal wlroots-based Wayland compositor showing end-to-end event wiring for outputs, input, xdg-shell windows, scene graph rendering, and seat focus.
- **Important symbols/configuration:**  
  - Core state: `struct tinywl_server` (display/backend/renderer/allocator/scene/seat/cursor/output layout/listeners).  
  - Window/input objects: `tinywl_toplevel`, `tinywl_popup`, `tinywl_keyboard`, `tinywl_output`.  
  - Modes: `enum tinywl_cursor_mode` (`PASSTHROUGH`, `MOVE`, `RESIZE`).  
  - Key paths: `focus_toplevel`, `server_new_output`, `server_new_input`, `server_new_xdg_toplevel`, `process_cursor_motion`, `begin_interactive`, `main`.  
  - Protocol behavior: xdg initial commit configure handling, pointer/keyboard seat notifications, scene output frame commit + frame-done.
- **Dependencies:** Heavy wlroots API usage (`backend`, `scene`, `xdg_shell`, `seat`, `cursor`, `output_layout`, renderer/allocator), Wayland server core, `xkbcommon`, POSIX (`fork`, `execl`, `clock_gettime`).
- **Integration role:** Canonical learning sample for compositor authors; demonstrates how wlroots primitives connect rather than offering production policy/features.
- **Risks:**  
  - Security/policy minimalism: interactive move/resize requests are not serial-validated (comment explicitly notes this).  
  - Many `calloc`/resource operations lack null checks.  
  - Feature omissions (no config, no HiDPI policy, no extra protocols, no Xwayland).  
  - Tight coupling to unstable wlroots API surface (`WLR_USE_UNSTABLE` in build).
- **Study notes:** Read in control-flow order: `main` setup → event listener registration → per-event handlers. Track wl_listener lifetimes carefully; this file is a strong reference for cleanup ordering and seat/cursor focus semantics.

