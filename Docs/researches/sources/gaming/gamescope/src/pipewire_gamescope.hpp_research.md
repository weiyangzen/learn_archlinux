# Research: sources/gaming/gamescope/src/pipewire_gamescope.hpp

Source group: `group-017867-51de427c8877`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/gamescope/src/meson.build`
- **Purpose:** Main build orchestration for `gamescope` binaries, shader codegen, optional backends, and helper apps/tests.
- **Important symbols/config:** Optional feature gates via Meson options (`drm_backend`, `sdl2_backend`, `avif_screenshots`, `rt_cap`, `input_emulation`, `benchmark`); generated compile defs `HAVE_DRM/HAVE_SDL2/HAVE_AVIF/HAVE_LIBCAP/HAVE_LIBEIS/HAVE_SCRIPTING`.
- **Dependencies:** Heavy stack across X11, Wayland, wlroots (`0.18.x` only), Vulkan, DRM, PipeWire/OpenVR optional, LuaJIT, libinput, libdecor, pixman, udev, plus static fallbacks (`wlroots`, `libdisplay-info`, `libliftoff`).
- **Integration role:** Adds backend-specific sources conditionally (`DRMBackend.cpp`, `SDLBackend.cpp`, `OpenVRBackend.cpp`, `pipewire.cpp`), injects generated SPIR-V headers, validates required wlroots features at configure time.
- **Risks/study notes:** Build reproducibility depends on `glslang` behavior (`--depfile` probing workaround); strict wlroots ABI window (`>=0.18,<0.19`) is a frequent portability constraint; version header depends on `git describe` availability.

### `sources/gaming/gamescope/src/messagey.h`
- **Purpose:** Small dialog/message-box utility (adapted from SDL Wayland code) that shells out to `zenity`.
- **Important symbols/config:** `MessageBoxData`, `MessageBoxButtonData`, `Show`, `ShowSimple`, `MessageBoxFlag::*`; `MaxButtons=8`; env gate `GAMESCOPE_ZENITY_DISABLE`.
- **Dependencies:** POSIX process/pipe APIs (`fork`, `execvp`, `pipe`, `waitpid`, `dup2`), libc stdio/strings.
- **Integration role:** Provides user-facing error/confirmation dialogs without linking a GUI toolkit directly.
- **Risks/study notes:** Requires `zenity` in runtime PATH; button matching is by returned text (locale/text collision risk); blocking `waitpid` path; ad-hoc argv entries like `--title=\"\"` are literal args (not shell-expanded), worth verifying behavior across zenity versions.

### `sources/gaming/gamescope/src/modegen.cpp`
- **Purpose:** Generates DRM mode timings from CVT formulas and from fixed base modes.
- **Important symbols/config:** CVT constants (`CVT_*` macros), `generate_cvt_mode(...)`, `generate_fixed_mode(...)`; supports reduced blanking and interlace flags.
- **Dependencies:** `drmModeModeInfo` fields/flags from libdrm.
- **Integration role:** Supplies synthetic display modes when explicit EDID/connector modes are unavailable or when forcing target refresh.
- **Risks/study notes:** Integer rounding/step quantization (`CVT_CLOCK_STEP`) can produce slight refresh drift; many “magic” timing constants are spec-derived and should be kept aligned with upstream/Xorg behavior.

### `sources/gaming/gamescope/src/modegen.hpp`
- **Purpose:** Public interface for mode generation helpers.
- **Important symbols/config:** Declarations for `generate_cvt_mode` and `generate_fixed_mode`.
- **Dependencies:** `xf86drmMode.h`, shared project types via `gamescope_shared.h`.
- **Integration role:** Header boundary used by mode selection/configuration code elsewhere.
- **Risks/study notes:** Very thin wrapper; correctness depends entirely on `modegen.cpp` implementation and caller-provided parameters.

### `sources/gaming/gamescope/src/pipewire.cpp`
- **Purpose:** PipeWire video source implementation for streaming/capture export from the compositor.
- **Important symbols/config:** Global `pipewire_state`, cross-thread atomics `out_buffer`/`in_buffer`, format negotiation (`build_format_params`), buffer handlers (`stream_handle_add/remove_buffer`), poll loop thread `run_pipewire`, wakeup pipe `nudgePipe`.
- **Dependencies:** PipeWire/SPA APIs, Vulkan texture path (`CVulkanTexture`), wlroots dmabuf attrs, POSIX shm/mmap/poll/threading.
- **Integration role:** Bridges compositor frames to PipeWire clients using either DMA-BUF or MemFD; negotiates size/format (BGRx/NV12), supports requested capture size metadata and colorspace tagging.
- **Risks/study notes:** Concurrency is subtle (atomic ownership handoff + `copying` non-atomic flag); renegotiation on output size change can race with in-flight buffers; NV12 linear/export assumptions are called out as TODOs.

### `sources/gaming/gamescope/src/pipewire.hpp`
- **Purpose:** Data model and API surface for PipeWire integration.
- **Important symbols/config:** `pipewire_state`, `pipewire_buffer`, APIs `init_pipewire`, `dequeue_pipewire_buffer`, `push_pipewire_buffer`, `nudge_pipewire`, `pipewire_is_streaming`.
- **Dependencies:** PipeWire headers, SPA video format types, Vulkan texture wrapper.
- **Integration role:** Defines thread-sharing contract between PipeWire thread and compositor thread.
- **Risks/study notes:** `pipewire_buffer` documents mixed thread-safe/non-thread-safe fields; callers must respect ownership protocol to avoid stale/double-free paths.

### `sources/gaming/gamescope/src/pipewire_gamescope.hpp`
- **Purpose:** Extends SPA format/meta IDs with gamescope-specific fields and parsing helper.
- **Important symbols/config:** Custom keys `SPA_FORMAT_VIDEO_requested_size`, `SPA_FORMAT_VIDEO_gamescope_focus_appid`, `SPA_META_requested_size_scale`; `spa_gamescope` struct and parser helper.
- **Dependencies:** SPA POD parse API and video format types.
- **Integration role:** Enables request/feedback channel between PipeWire consumer and gamescope producer for target capture size/focus app metadata.
- **Risks/study notes:** Uses high custom numeric IDs (`0x70000+`) that must remain consistent on both producer/consumer sides; no namespace enforcement beyond convention.

### `sources/gaming/gamescope/src/rc.h`
- **Purpose:** Custom intrusive reference-counting primitives with “public” and “private/owning” ref tracks.
- **Important symbols/config:** `RcObject`, `IRcObject`, templated `Rc<T, Public>`, alias `OwningRc = Rc<T,false>`.
- **Dependencies:** C++ atomics/templates only.
- **Integration role:** Core lifetime mechanism for Vulkan textures/backend Fbs and other shared objects without `shared_ptr` overhead/ABI coupling.
- **Risks/study notes:** Private refcount uses high-bit sentinel trick before delete (non-obvious); pointer comparison operator `operator!=(T*)` appears incorrect (`==` in body), worth auditing; intrusive ownership means object layout/inheritance discipline is critical.

### `sources/gaming/gamescope/src/refresh_rate.h`
- **Purpose:** constexpr helpers for Hz/mHz/cycle conversions.
- **Important symbols/config:** `ConvertHztomHz`, `ConvertmHzToHz` overloads, `RefreshCycleTomHz`, `mHzToRefreshCycle`.
- **Dependencies:** None beyond `<cstdint>`.
- **Integration role:** Centralizes refresh-unit conversion and rounding behavior used in timing/control logic.
- **Risks/study notes:** Integer rounding choices are opinionated (`+499`); naming around cycle/mHz conversion is easy to misuse, so call-site unit clarity matters.

### `sources/gaming/gamescope/src/rendervulkan.cpp`
- **Purpose:** Main Vulkan renderer implementation: device setup, format/modifier probing, texture/memory management, compute pipelines, composition, screenshot/capture conversion, swapchain/output handling.
- **Important symbols/config:** Global `g_device`, `g_output`; shader modules from generated SPIR-V headers; pipeline cache keyed by `PipelineInfo_t`; `CVulkanTexture::BInit`; `vulkan_composite`, `vulkan_screenshot`, `vulkan_make_output`; color conversion matrices for NV12 export.
- **Dependencies:** Vulkan (extensive extension usage), DRM/libdrm, wlroots dmabuf/renderer interfaces, PipeWire capture flow, FSR/NIS shader assets, reshade manager, backend abstraction.
- **Integration role:** Rendering core that all backends feed/consume; owns GPU resource lifecycle and cross-subsystem export paths (KMS/swapchain/PipeWire/screenshots).
- **Risks/study notes:** High complexity and many extension-dependent branches; queue-family/external ownership barriers are correctness-critical; several TODOs around sync and multi-planar DMA-BUF; detached background threads (pipeline compile/present wait) require careful shutdown assumptions.

### `sources/gaming/gamescope/src/rendervulkan.hpp`
- **Purpose:** Public and internal declarations for Vulkan renderer types, APIs, constants, and data contracts.
- **Important symbols/config:** `CVulkanDevice`, `CVulkanCmdBuffer`, `CVulkanTexture`, `FrameInfo_t`, `VulkanOutput_t`, `ShaderType`, `CompositeDebugFlag`, format conversion helpers.
- **Dependencies:** Vulkan headers (no prototypes), wlroots render interfaces, backend/main shared headers, descriptor constants.
- **Integration role:** Defines the renderer boundary consumed by compositor/backends, including composition inputs (`FrameInfo_t`) and resource creation utilities.
- **Risks/study notes:** Header is large and mixes API + substantial inline logic; many globals/externs imply tight coupling; bit-packed state and custom hashing structs should be regression-tested when fields change.

