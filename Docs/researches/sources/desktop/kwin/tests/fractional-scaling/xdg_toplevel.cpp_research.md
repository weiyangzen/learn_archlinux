# Research: sources/desktop/kwin/tests/fractional-scaling/xdg_toplevel.cpp

Source group: `group-011463-b0ab9774f6a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/tests/fractional-scaling/.gitignore`
- **Purpose:** Keeps local build artifacts out of source control for this standalone test app.
- **Important symbols/configuration:** Ignores `build/` and `compile_commands.json`.
- **Dependencies:** None at runtime; tooling convention for CMake builds.
- **Integration role:** Supports clean repository state during iterative protocol/client testing.
- **Risks:** If build dir naming changes, artifacts may leak into git status.
- **Study notes:** Signals this test is expected to be built out-of-tree with CMake.

## `sources/desktop/kwin/tests/fractional-scaling/CMakeLists.txt`
- **Purpose:** Defines a Qt6 + Wayland client executable (`fractionalscalingtest`) for fractional scaling behavior experiments.
- **Important symbols/configuration:** C++23/C99, `ECM` modules, protocol codegen via `ecm_add_wayland_client_protocol`, required `Qt::Gui`, `Wayland::Client`, and multiple protocols including staging `fractional-scale-v1` plus KWin-local `xx-fractional-scale-v2`.
- **Dependencies:** KDE ECM, Wayland client libs, wayland-protocols package, local protocol XML in `../../src/wayland/protocols/`.
- **Integration role:** Build glue that generates protocol stubs and compiles all test components into one executable.
- **Risks:** Tight coupling to protocol file locations and protocol stability (staging/unstable/custom); build breaks if paths or protocol names change.
- **Study notes:** `feature_summary(...FATAL_ON_MISSING_REQUIRED_PACKAGES)` enforces hard fail on missing deps, useful for deterministic test setup.

## `sources/desktop/kwin/tests/fractional-scaling/README.md`
- **Purpose:** Minimal operator guide for building/running the test.
- **Important symbols/configuration:** Requires `KWIN_WAYLAND_SUPPORT_XX_FRACTIONAL_SCALE_V2=1` when launching `kwin_wayland`.
- **Dependencies:** Assumes a compositor with KWin experimental v2 support enabled.
- **Integration role:** Documents the required compositor feature flag for exercising v2 protocol path.
- **Risks:** If env var name or behavior changes in KWin, instructions become stale.
- **Study notes:** Confirms this test explicitly targets both standard and experimental fractional-scale flows.

## `sources/desktop/kwin/tests/fractional-scaling/buffer.cpp`
- **Purpose:** Wraps a shared-memory Wayland buffer backed by a temporary file and exposes it as `QImage` for painting.
- **Important symbols/configuration:** `Buffer::Buffer`, `wl_shm_create_pool`, `wl_shm_pool_create_buffer`, `QImage::Format_ARGB32_Premultiplied`, `WL_SHM_FORMAT_ARGB8888`.
- **Dependencies:** `Display::shm()`, Wayland SHM API, Qt `QTemporaryFile` and `QImage`.
- **Integration role:** Core pixel transport path from Qt painting to Wayland `wl_buffer` attachment.
- **Risks:** Uses `qFatal` on setup failure; hard exits on transient resource issues. Lifetime must ensure buffer survives until compositor consumes attach/commit.
- **Study notes:** Unlinks temp file immediately after creation, so backing storage is anonymous but still valid via fd.

## `sources/desktop/kwin/tests/fractional-scaling/buffer.h`
- **Purpose:** Declares SHM buffer abstraction with image access and Wayland handle access.
- **Important symbols/configuration:** `Buffer` QObject, `handle()`, `image()`, members `m_backingStore`, `m_image`, `m_handle`.
- **Dependencies:** Forward-declared `wl_buffer`; depends on `Display` in implementation.
- **Integration role:** Interface consumed by `Surface::attachBuffer` and repaint pipeline in `main.cpp`.
- **Risks:** API exposes mutable `QImage*`; caller misuse could cause invalid rendering content.
- **Study notes:** QObject inheritance is mostly structural here; no signals/slots used in this class.

## `sources/desktop/kwin/tests/fractional-scaling/display.cpp`
- **Purpose:** Manages Wayland connection, global object binding, and async event dispatch via a custom thread.
- **Important symbols/configuration:** `EventThread`, quit pipe, `wl_display_prepare_read/read_events/cancel_read` cycle, registry listener `onGlobal`.
- **Dependencies:** Wayland core APIs, generated protocol headers (`viewporter`, `fractional-scale-v1`, `xx-fractional-scale-v2`, `xdg-shell`, `xdg-decoration-v1`), Qt threading/synchronization primitives.
- **Integration role:** Central broker providing compositor globals (`shm`, `compositor`, scale managers, shell/decorations) to all other wrappers.
- **Risks:** Concurrency complexity around read/dispatch coordination; potential deadlocks/races if sequencing assumptions break. Missing error checks on some calls (`poll`, `write`, `wl_display_flush` return handling).
- **Study notes:** `onGlobalRemove` is empty, so dynamic global removal is ignored; acceptable for test app but not robust client behavior.

## `sources/desktop/kwin/tests/fractional-scaling/display.h`
- **Purpose:** Declares `Display` facade for Wayland connection and bound protocol managers.
- **Important symbols/configuration:** Accessors for all bound globals, `flush()` slot, static registry callbacks, owned `EventThread`.
- **Dependencies:** Wayland forward declarations, Qt QObject, C++ `std::unique_ptr`.
- **Integration role:** Shared dependency injected into `Surface`, `Buffer`, `SubSurface`, and `XdgToplevel`.
- **Risks:** No explicit nullability contract on accessors; callers assume required globals exist.
- **Study notes:** Lifetime ordering in destructor is critical because other wrappers depend on objects provided here.

## `sources/desktop/kwin/tests/fractional-scaling/main.cpp`
- **Purpose:** Implements the demo client: creates toplevel window, tiles subsurfaces, repaints on configure, and visually checks for fractional-scaling gaps.
- **Important symbols/configuration:** `repaint` template helper, `scaledRect`/`roundedRect`, `Window` class, `--force-scale-factor`, `QT_QPA_PLATFORM=offscreen`, tile grid `3x5`.
- **Dependencies:** Qt GUI/painter/CLI parser, project wrappers (`Buffer`, `Display`, `Surface`, `SubSurface`, `XdgToplevel`).
- **Integration role:** End-to-end orchestration of protocol wrappers; exercises v1 scale hints + v2 coordinate scaling in resize flow.
- **Risks:** Rounding and integer conversion can still create edge artifacts; test relies on visual validation, not automated assertions. Offscreen QPA may hide platform-specific behavior differences.
- **Study notes:** Inline commentary documents protocol intent: v1 for buffer scale, v2 for logical coordinate scaling.

## `sources/desktop/kwin/tests/fractional-scaling/subsurface.cpp`
- **Purpose:** Thin wrapper around `wl_subsurface` creation/destruction and positioning.
- **Important symbols/configuration:** `wl_subcompositor_get_subsurface`, `wl_subsurface_set_position`.
- **Dependencies:** `Display::subcompositor()`, `Surface::object()`, Wayland subsurface protocol.
- **Integration role:** Places child tile surfaces within the parent window for gap/alignment testing.
- **Risks:** No null checks on created subsurface handle.
- **Study notes:** Behavior is intentionally minimal to isolate scaling/layout logic in higher-level code.

## `sources/desktop/kwin/tests/fractional-scaling/subsurface.h`
- **Purpose:** Declares subsurface helper API.
- **Important symbols/configuration:** `SubSurface` QObject with `setPosition`.
- **Dependencies:** Forward-declared `wl_subsurface`; `Display`/`Surface` in implementation.
- **Integration role:** Provides positional control abstraction for tile arrangement in `main.cpp`.
- **Risks:** Constructor/destructor assume successful protocol object lifecycle.
- **Study notes:** No signal/slot use; QObject mainly for consistency with other wrappers.

## `sources/desktop/kwin/tests/fractional-scaling/surface.cpp`
- **Purpose:** Wraps `wl_surface` and scale-related protocol objects; tracks scale factors and exposes attach/damage/commit/viewport controls.
- **Important symbols/configuration:** `wl_surface_listener`, `wp_fractional_scale_v1_listener`, optional `xx_fractional_scale_v2_listener`, `m_preferredBufferScale = scale/120.0`, `scale_8_24` fixed-point conversion, `xx_fractional_scale_v2_set_scale_factor`.
- **Dependencies:** `Display` globals (`compositor`, `fractionalScaleManagerV1/V2`, `viewporter`), Wayland protocol stubs, `Buffer`.
- **Integration role:** Core surface abstraction used by both main toplevel content and child tile surfaces.
- **Risks:** Destructor does not destroy `m_fractionalScaleV2` (potential leak). Several wl_surface callbacks are no-op, so compositor hints (enter/leave/transform) are ignored.
- **Study notes:** v2 callback currently mirrors compositor/client scale both ways, indicating experimental negotiation semantics.

## `sources/desktop/kwin/tests/fractional-scaling/surface.h`
- **Purpose:** Declares surface wrapper state and scale API.
- **Important symbols/configuration:** `preferredBufferScale`, `compositorToClientScale`, `clientToCompositorScale`, commit pipeline methods.
- **Dependencies:** Wayland object forward declarations, Qt QObject/QSize.
- **Integration role:** Stable interface for rendering path and geometry transforms used throughout test.
- **Risks:** Scale fields default to `1.0`; early configure/paint before protocol events may use fallback scaling.
- **Study notes:** Static callback design keeps C listener interop localized and predictable.

## `sources/desktop/kwin/tests/fractional-scaling/xdg_toplevel.cpp`
- **Purpose:** Manages xdg-surface/xdg-toplevel/decorations lifecycle and emits Qt signals for configure/close.
- **Important symbols/configuration:** `onSurfaceConfigure` ack + emit, `onToplevelConfigure` converting compositor size to client size via `compositorToClientScale()`, decoration mode setter.
- **Dependencies:** `Display::xdgShell()` and `xdgDecorationManagerV1()`, `Surface`, generated xdg protocol headers.
- **Integration role:** Bridges Wayland shell events into Qt signal-driven rendering updates in `main.cpp`.
- **Risks:** Assumes decoration manager availability; no null-guard around `m_xdgToplevelDecoration`. Unused callbacks ignore bounds/capabilities updates.
- **Study notes:** Two-stage configure handling (store size in toplevel callback, emit on surface configure) matches xdg protocol sequencing.

## `sources/desktop/kwin/tests/fractional-scaling/xdg_toplevel.h`
- **Purpose:** Declares toplevel shell wrapper and its signals.
- **Important symbols/configuration:** Signals `configured(const QSizeF&)` and `closed()`, static protocol callbacks, optional pending `m_configureSize`.
- **Dependencies:** Wayland xdg/deco forward declarations, Qt QObject/QSize, `std::optional`.
- **Integration role:** Event adapter consumed by `Window` for repaint and exit behavior.
- **Risks:** Public API has no explicit error state if underlying xdg object creation fails.
- **Study notes:** `m_configureSize` buffering is key to emitting size only after `xdg_surface_ack_configure` timing point.

