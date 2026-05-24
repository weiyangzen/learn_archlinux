# Research: sources/gaming/gamescope/src/Backends/HeadlessBackend.cpp

Source group: `group-017870-a83cf5124794`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/gamescope/src/Backends/DRMBackend.cpp`

- **Purpose:** Main KMS/DRM backend for direct scanout, atomic modesets, plane/layer assignment (via libliftoff), connector/mode selection, HDR/VRR/color-management programming, and commit/page-flip lifecycle.
- **Important symbols/configuration:** `drm_t g_DRM` (global mutable backend state), `CDRMPlane/CDRMCRTC/CDRMConnector/CDRMAtomicProperty` wrappers, `CDRMBackend` implementation, `drm_prepare()` + `Commit()` pipeline, many `ConVar` toggles (`cv_drm_*`) for debug/features, `g_nDRMFormat`/`g_nDRMFormatOverlay`, `g_bSupportsAsyncFlips`, `g_bSupportsSyncObjs`, liftoff cache `g_LiftoffStateCache`.
- **Dependencies:** libdrm/KMS atomic APIs, wlroots DRM format helpers, libliftoff, libdisplay-info (EDID/CTA), Vulkan compositor path (`vulkan_composite`, textures/fbs), wlserver/session helpers, color/HDR utilities and LUT blobs.
- **Integration role:** Decides per-frame direct scanout vs composition fallback, owns presentation feedback pacing via page-flip handler thread, updates wlserver output metadata/EDID patching, exposes backend capabilities (modifiers, explicit sync, tearing, connectors, refresh switching).
- **Risks:** Heavy global shared state plus multi-thread access (req thread + page-flip thread) increases race risk; many driver-specific branches/workarounds (`IN_FENCE_FD` fallback, syncobj/async flip caps) can regress on new kernels/drivers; atomic rollback correctness is critical; mode/connector hotplug transitions are complex and failure-prone.
- **Study notes:** Trace the flow `Present -> drm_prepare -> drm_prepare_liftoff -> Commit -> page_flip_handler`; review property state model (`pending/current/rollback`); map all `needs_modeset` triggers; verify connector EDID parsing and dynamic refresh generation path; review color-management interactions between per-plane TF/LUT/CTM and output TF.

## `sources/gaming/gamescope/src/Backends/DeferredBackend.h`

- **Purpose:** Wrapper backend that initializes Vulkan/session immediately but defers child backend initialization until runtime polling succeeds.
- **Important symbols/configuration:** `CDeferredBackend`, `TryInittingChild()`, atomics `m_bInittedChild`, `m_bJustInittedClient`, `m_bJustInittedPoll`, `m_bDonePostInit`, guarded by `std::shared_mutex m_mutInit`.
- **Dependencies:** Delegates almost all behavior to child `IBackend`; uses refresh/output globals for initial fallback sizing; requires Vulkan and wl session init even before child is ready.
- **Integration role:** Smooths startup/failure conditions where child backend cannot init immediately; preserves backend interface while returning safe defaults pre-init (paused/no connector/etc.).
- **Risks:** Mixed atomic + shared_mutex coordination is subtle; some methods call child without init lock because they assume safety (`SupportsExplicitSync`, `ShouldFitWindows`, etc.); if child init partially succeeds/fails, caller-visible state transitions may be racy.
- **Study notes:** Audit every method’s pre-init behavior for invariants expected by callers; verify that post-init replay (`m_bDonePostInit`) is always correct; inspect where `NewlyInitted()` is consumed to avoid missing first-frame state updates.

## `sources/gaming/gamescope/src/Backends/HeadlessBackend.cpp`

- **Purpose:** Minimal non-display backend for headless operation/testing with a virtual internal connector and no real presentation.
- **Important symbols/configuration:** `CHeadlessConnector` (fixed SDR/no VRR/no EDID modes), `CHeadlessBackend` (dummy blob/FB import behavior, `Present` always success via connector returning `0`).
- **Dependencies:** Vulkan init + wl session init still required; otherwise minimal interaction with platform APIs.
- **Integration role:** Provides a no-op presentation target while keeping compositor/backend contracts alive.
- **Risks:** Reports `SupportsExplicitSync()` true despite being virtual/no real sync path; dummy FB import (`new CBaseBackendFb`) can hide integration bugs that only appear on real backends.
- **Study notes:** Useful baseline for isolating compositor logic from DRM/VR specifics; compare capability flags with other backends to ensure feature gating is consistent.

## `sources/gaming/gamescope/src/Backends/OpenVRBackend.cpp`

- **Purpose:** VR overlay backend integrating gamescope output/input with OpenVR overlays, including multi-connector virtualized windows, DMA-BUF import to SteamVR IPC resource manager, and VR event-driven input routing.
- **Important symbols/configuration:** `COpenVRBackend`, `COpenVRConnector`, `COpenVRPlane`, `COpenVRFb`; many `cv_vr_*` controls (cursor/trackpad/modifiers/visibility); focus atomics (`g_FocusedVROverlayMouse/Keyboard`), overlay visibility counters, per-plane queued/visible FB refs.
- **Dependencies:** OpenVR APIs (`VRSystem`, `VROverlay`, `VRCompositor`, IPC resource manager), Vulkan, wlserver input injection, EDID patch generation, virtual connector strategy logic.
- **Integration role:** Acts as a nested backend with virtual connectors per app/window, translates VR events to wlserver mouse/touch/keyboard, manages overlay composition path (direct planes or fallback composite), and coordinates focus/visibility semantics with gamescope.
- **Risks:** Complex threading (flip thread, event polling, shared connector/plane vectors) with many atomics/mutexes; extension list builders use static vectors without clear reset; overlay lifecycle/focus changes can desync under rapid create/destroy; modifier support path diverges based on deferred backend and SteamVR capabilities.
- **Study notes:** Follow lifecycle `Init/PostInit -> CreateVirtualConnector -> Plane Init/Present -> FlipHandlerThread OnPageFlip`; audit input event translations (trackpad mode vs touch passthrough); verify resource ref/unref in `COpenVRFb` and focus handoff correctness.

## `sources/gaming/gamescope/src/Backends/SDLBackend.cpp`

- **Purpose:** Nested desktop/window backend using SDL for window creation, Vulkan surface presentation, and input event forwarding into wlserver.
- **Important symbols/configuration:** `CSDLBackend` + `CSDLConnector`, dedicated SDL thread (`SDLThreadFunc`), custom SDL user events (`GAMESCOPE_SDL_EVENT_*`) for nested hints updates (title/icon/visibility/grab/cursor), globals for pixel/point dimensions and focus refresh behavior.
- **Dependencies:** SDL2 (video/events/vulkan/clipboard), Vulkan swapchain path (`vulkan_present_to_window`), wlserver input APIs, X11 include for SDL/X11 environments.
- **Integration role:** Provides nested compositor execution in an SDL window; handles runtime input translation (mouse/touch/keyboard), window state shortcuts (fullscreen/filter/grab/screenshot), and app-driven metadata updates via nested hints.
- **Risks:** Dual-thread model (backend thread + SDL event thread) with atomic/shared pointer handoff and SDL event queue ordering concerns; global output size/refresh mutation from window events can race with rendering assumptions; shortcut handling consumes some key events intentionally and could surprise clients.
- **Study notes:** Trace init split (`CSDLBackend::Init` waits on SDL thread init state); study input path differences for grabbed relative mouse vs touch emulation; check DPI/size handling (`GetWindowSize` vs `GetWindowSizeInPixels`) and refresh update logic on move/focus events.

