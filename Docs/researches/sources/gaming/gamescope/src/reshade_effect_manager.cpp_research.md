# Research: sources/gaming/gamescope/src/reshade_effect_manager.cpp

Source group: `group-017868-10dc55314ca3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [reshade_effect_manager.cpp](/home/sansha/Github/learn_archlinux/sources/gaming/gamescope/src/reshade_effect_manager.cpp)
- Purpose: Implements ReShade effect loading, shader compilation, Vulkan resource setup, per-frame uniform updates, and pass execution for gamescope.
- Important symbols/configuration: `ReshadeUniform` hierarchy (`FrameTimeUniform`, `RuntimeUniform`, etc.), `createReshadeUniforms`, `ReshadeEffectPipeline::{init,update,execute}`, global `g_runtimeUniforms` map, `ReshadeEffectFlag::AlwaysScanout`, color/format/filter conversion helpers.
- Dependencies: ReShade FX parser/codegen/preprocessor, Vulkan (`CVulkanDevice`, pipelines, descriptors), `stb_image` + `stb_image_resize`, `steamcompmgr` cursor/refresh globals, Wayland-facing runtime uniform path.
- Integration role: Bridges external ReShade protocol/config into compositor render path; compiles `.fx`, binds textures/samplers/uniforms, runs graphics/compute passes, returns output texture for composition.
- Risks: Multiple TODO uniforms (`key`, `mousebutton`, `mousedelta`, depth) are stubs; `std::localtime` is non-thread-safe; global runtime uniform ownership (`uint8_t*` + `delete[]`) is fragile; lock scope around runtime uniform lookup is narrow; very broad pipeline barriers may hurt performance.
- Study notes: Follow call chain `reshade_effect_manager_set_effect` -> manager `pipeline()` -> `ReshadeEffectPipeline::init` -> per-frame `execute`; verify protocol writer alloc/free contract for runtime uniform buffers.

## [reshade_effect_manager.hpp](/home/sansha/Github/learn_archlinux/sources/gaming/gamescope/src/reshade_effect_manager.hpp)
- Purpose: Public interface and object model for ReShade pipeline creation/caching and effect control.
- Important symbols/configuration: `ReshadeEffectKey` (path, dimensions, colorspace, format, technique index), descriptor set enum, `ReshadeEffectPipeline` members, `ReshadeEffectManager` single-entry cache (`m_lastKey`, `m_lastPipeline`), global control functions.
- Dependencies: Vulkan renderer types (`CVulkanDevice`, `CVulkanTexture`), ReShade module forward declaration, STL containers/optional.
- Integration role: Defines API used by compositor and Wayland protocol layer to enable/disable effects and set runtime uniforms.
- Risks: Cache only stores one pipeline key; repeated switching can force recompiles.
- Study notes: Compare `ReshadeEffectKey` equality usage with effect switching behavior to understand cache hit/miss patterns.

## [sdlscancodetable.hpp](/home/sansha/Github/learn_archlinux/sources/gaming/gamescope/src/sdlscancodetable.hpp)
- Purpose: Static translation table from SDL scancodes to Linux input key codes and SDL mouse buttons to Linux button codes.
- Important symbols/configuration: `s_ScancodeTable`, `SDLScancodeToLinuxKey`, `SDLButtonToLinuxButton`.
- Dependencies: Linux input key/button constants (`KEY_*`, `BTN_*`) and SDL button/scancode values.
- Integration role: Normalizes input events when bridging SDL-side inputs into Linux-style event paths.
- Risks: Unknown/unmapped codes collapse to `KEY_RESERVED`/`0`; behavior depends on SDL scancode stability.
- Study notes: Useful for debugging mismatched key mapping in controller/keyboard emulation flows.

## [steamcompmgr.hpp](/home/sansha/Github/learn_archlinux/sources/gaming/gamescope/src/steamcompmgr.hpp)
- Purpose: Core compositor-facing declarations for timing helpers, repaint nudges, cursor handling, selection/effect hooks, and global compositor state.
- Important symbols/configuration: `MouseCursor` class, `force_repaint`, `nudge_steamcompmgr`, `gamescope_set_reshade_effect`, z-position constants (`g_zpos*`), global focus/touch scaling state.
- Dependencies: wlroots buffer/texture headers, Vulkan rendering types, X11/Xfixes, wlserver/vblank headers.
- Integration role: Shared API boundary between render loop, input/cursor logic, wlserver, and effect systems.
- Risks: Heavy use of globals and cross-thread shared state requires strict lock discipline.
- Study notes: Track which APIs require wlserver lock vs compositor thread access.

## [steamcompmgr_shared.hpp](/home/sansha/Github/learn_archlinux/sources/gaming/gamescope/src/steamcompmgr_shared.hpp)
- Purpose: Shared data structures for X11/XDG surface tracking, window metadata, focus helpers, and screenshot request management.
- Important symbols/configuration: `wlserver_x11_surface_info`, `wlserver_xdg_surface_info`, `steamcompmgr_win_t` variant model, `GetVirtualConnectorKey`, `CScreenshotManager`.
- Dependencies: wlroots surface/box types, Xwayland context, gamescope control protocol enums.
- Integration role: Canonical window/surface state exchanged across wlserver, steamcompmgr, focus logic, and presentation/screenshot paths.
- Risks: Mixed atomic and non-atomic fields can hide race hazards; `current_surface()` prioritization is critical for override semantics.
- Study notes: Read alongside `wlserver.cpp` to understand lifecycle (`map/unmap/destroy`) and commit queues.

## [vblankmanager.cpp](/home/sansha/Github/learn_archlinux/sources/gaming/gamescope/src/vblankmanager.cpp)
- Purpose: Implements adaptive vblank wakeup scheduling and notification delivery to compositor.
- Important symbols/configuration: `CVBlankTimer`, `CalcNextWakeupTime`, `ArmNextVBlank`, `OnPollIn`, `NudgeThread`, decay/redzone tuning (`m_ulVBlankRateOfDecayPercentage`, `m_ulVBlankDrawBufferRedZone`), VRR path.
- Dependencies: timerfd/pipe syscalls, backend connector/frame-sync APIs, refresh conversion helpers, tracing/logging.
- Integration role: Provides next-frame wake timing so compositor submits near target vblank with feedback from measured draw time.
- Risks: Timing heuristics are complex and sensitive; stale nudge messages are dropped; cross-thread state (`m_bArmed`, schedule mutex) must remain consistent.
- Study notes: Compare timerfd vs nudge-thread modes and when `GetBackend()->NeedsFrameSync()` flips behavior.

## [vblankmanager.hpp](/home/sansha/Github/learn_archlinux/sources/gaming/gamescope/src/vblankmanager.hpp)
- Purpose: Declares vblank scheduling data structures and timer API.
- Important symbols/configuration: `VBlankScheduleTime`, `VBlankTime`, `CVBlankTimer` tunable constants (`kDefaultVBlankRedZone`, `kVRRFlushingTime`, etc.), feedback update methods.
- Dependencies: `ITimerWaitable` from waitable utilities, STL optional/thread/atomics.
- Integration role: Contract used by main render loop to arm/wait/process vblank events and feed draw-time/compositing feedback.
- Risks: Large tunable surface; incorrect constants can destabilize pacing/latency.
- Study notes: Defaults encode platform assumptions (draw time/redzone); verify against target hardware behavior.

## [vulkan_include.h](/home/sansha/Github/learn_archlinux/sources/gaming/gamescope/src/vulkan_include.h)
- Purpose: Central Vulkan include wrapper with `VK_NO_PROTOTYPES`.
- Important symbols/configuration: `#define VK_NO_PROTOTYPES` before including `vulkan_core.h`.
- Dependencies: Vulkan headers and local loader/dispatch code elsewhere.
- Integration role: Enforces explicit function-pointer loading strategy across project.
- Risks: Any code expecting linked Vulkan prototypes will fail.
- Study notes: Check Vulkan dispatch setup when investigating unresolved Vulkan symbols.

## [waitable.h](/home/sansha/Github/learn_archlinux/sources/gaming/gamescope/src/waitable.h)
- Purpose: Generic FD wait/poll abstractions (epoll, timerfd, nudge pipes) plus async waiter thread helpers.
- Important symbols/configuration: `IWaitable`, `CNudgeWaitable`, `ITimerWaitable`, `CWaiter`, `CAsyncWaiter`, `CRawPointer`.
- Dependencies: Linux `epoll`, `timerfd`, pipes, atomics/mutex/thread, logging.
- Integration role: Infrastructure used by subsystems (including vblank/input servers) to unify event-driven threading.
- Risks: Lifetime tracking in templated `CAsyncWaiter` depends on `HasLiveReferences()` semantics for non-raw pointer types; error handling mostly logs and continues.
- Study notes: Inspect add/remove waitable flows when chasing missed wakeups or use-after-free in async threads.

## [win32_styles.h](/home/sansha/Github/learn_archlinux/sources/gaming/gamescope/src/win32_styles.h)
- Purpose: Defines Win32 `WS_*` and `WS_EX_*` bit constants locally.
- Important symbols/configuration: Window style and extended style masks plus composite aliases (`WS_OVERLAPPEDWINDOW`, etc.).
- Dependencies: None beyond integer types.
- Integration role: Enables interpretation of Wine/X11 window style properties without Windows headers.
- Risks: Must stay consistent with real Win32 constants; duplicates/aliases require careful use.
- Study notes: Used with `wineHwndStyle`/`wineHwndStyleEx` atoms in Xwayland context.

## [wlr_begin.hpp](/home/sansha/Github/learn_archlinux/sources/gaming/gamescope/src/wlr_begin.hpp)
- Purpose: Pre-include macro shim to safely include C wlroots/Wayland headers in C++.
- Important symbols/configuration: opens `extern "C"` and temporarily remaps problematic C++ keywords (`static`, `class`, `namespace`, `delete`).
- Dependencies: Wayland server core headers.
- Integration role: Prevents C/C++ keyword conflicts from wlroots headers.
- Risks: Macro pollution if not paired correctly.
- Study notes: Must always be paired with `wlr_end.hpp` immediately after C headers.

## [wlr_end.hpp](/home/sansha/Github/learn_archlinux/sources/gaming/gamescope/src/wlr_end.hpp)
- Purpose: Closes the `wlr_begin.hpp` shim.
- Important symbols/configuration: `#undef` of remapped keywords and closing `extern "C"`.
- Dependencies: Inclusion ordering with `wlr_begin.hpp`.
- Integration role: Restores normal C++ compilation environment after wlroots includes.
- Risks: Missing include pairing can break parsing in later code.
- Study notes: Include hygiene here is critical in large translation units like `wlserver.cpp`.

## [wlserver.cpp](/home/sansha/Github/learn_archlinux/sources/gaming/gamescope/src/wlserver.cpp)
- Purpose: Main Wayland server implementation: backend/session setup, input routing, Xwayland/XDG surface lifecycle, commit queues, protocol globals, pointer constraints, presentation feedback, and control interfaces.
- Important symbols/configuration: global `wlserver`, `gamescope_xwayland_server_t`, `PrepareCommit`, `xwayland_surface_commit`, `wlserver_init/run/shutdown`, gamescope protocols (`control`, `swapchain`, `private`, `reshade`, `presentation-time`), input handlers (`wlserver_handle_key/mouse/touch`), lock API (`wlserver_lock/unlock`).
- Dependencies: wlroots, Wayland protocol generated headers, X11/XTest/XKB, backend/color/timeline systems, optional PipeWire/libei, steamcompmgr/vblank integration.
- Integration role: Central bridge between client surfaces/input and compositor thread; collects commits, forwards sync/presentation metadata, exposes gamescope-specific control surface to clients.
- Risks: High concurrency complexity (Wayland thread, compositor thread, pending commit lists, many globals); manual buffer lock/unlock paths are error-prone; protocol/version drift risk; large monolithic file increases regression risk.
- Study notes: Start with lifecycle sequence `wlsession_init` -> `wlserver_init` -> `wlserver_run`; then trace commit path (`handle_wl_surface_commit` -> `PrepareCommit` -> queue retrieval by compositor).

## [wlserver.hpp](/home/sansha/Github/learn_archlinux/sources/gaming/gamescope/src/wlserver.hpp)
- Purpose: Declares wlserver state model, Xwayland server wrapper, commit entry type, and public wlserver APIs.
- Important symbols/configuration: `ResListEntry_t` (surface/buffer/timing/sync metadata), `gamescope_xwayland_server_t`, global `wlserver_t` fields (focus, constraints, xdg queues, controls), exported input/focus/commit/presentation helpers.
- Dependencies: Wayland core, wlroots forward declarations, Vulkan types, shared compositor structs.
- Integration role: Contract used by steamcompmgr and related modules to interact with Wayland server thread/state.
- Risks: Very broad mutable global struct encourages tight coupling.
- Study notes: Use as map of subsystem touchpoints before diving into `wlserver.cpp` internals.

## [x11cursor.cpp](/home/sansha/Github/learn_archlinux/sources/gaming/gamescope/src/x11cursor.cpp)
- Purpose: Fetches host compositor cursor image via XFixes and converts it into gamescope cursor info.
- Important symbols/configuration: `gamescope::GetX11HostCursor`, `XFixesGetCursorImage`, `INestedHints::CursorInfo`.
- Dependencies: X11/XFixes, backend nested hints interface, defer utility.
- Integration role: Supports nested mode cursor mirroring/interop from host X display.
- Risks: Depends on `g_pOriginalDisplay` and XFixes availability; per-call display open/close may be nontrivial overhead.
- Study notes: Useful when debugging mismatched host vs nested cursor visuals/hotspots.

## [xwayland_ctx.hpp](/home/sansha/Github/learn_archlinux/sources/gaming/gamescope/src/xwayland_ctx.hpp)
- Purpose: Declares per-Xwayland-server context object handling X11 connection, window list/focus state, atoms, cursor, and event dispatch.
- Important symbols/configuration: `xwayland_ctx_t : IWaitable`, `focus_t`, `CommitDoneList_t`, massive `atoms` table (gamescope/wine/X11 properties), methods `Dispatch`, `HasQueuedEvents`, focus determination helpers.
- Dependencies: Xlib/Xextensions (Composite/Damage/Render/Shape/etc.), waitable framework, backend types, cursor class.
- Integration role: X11-side control plane feeding steamcompmgr window metadata/focus and property-driven behavior.
- Risks: Large mutable state surface and raw pointers; atom/property handling errors can cascade into focus/input/composition issues.
- Study notes: Correlate atom names here with property reads/writes in corresponding `.cpp` implementation and wlserver protocol actions.

