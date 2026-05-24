# Research: sources/gaming/gamescope/src/gamescope_base_edid.bin

Source group: `group-017866-4b4ddaaf0540`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/gamescope/src/BufferMemo.cpp`
- **Purpose:** Implements buffer→Vulkan texture memoization with lifecycle cleanup tied to `wlr_buffer` destruction.
- **Important symbols/config:** `CBufferMemo`, `CBufferMemoizer`, `LookupVulkanTexture`, `MemoizeBuffer`, `UnmemoizeBuffer`, `OnBufferDestroyed`, `memo_log`.
- **Dependencies:** Wayland/wlroots (`wl_listener`, `wlr_buffer`, `wl_signal_add`), compositor lock helpers (`wlserver_lock/unlock`), `CVulkanTexture` refcounting.
- **Integration role:** Prevents duplicate texture imports while ensuring memo entries are removed when source buffers die.
- **Risks:** Lock-order sensitivity (`m_mutBufferMemos` vs `wlserver_lock`) is explicitly managed; asserts can hard-abort on unexpected state (`bSuccess`, missing memo, nonzero texture refs at destruction).
- **Study notes:** Key design is two-phase insert (`emplace` under mutex, `Finalize` outside) to avoid deadlock with Wayland signal registration.

### FILE: `sources/gaming/gamescope/src/BufferMemo.h`
- **Purpose:** Declares memoization types and listener macro plumbing for Wayland buffer destroy callbacks.
- **Important symbols/config:** `WAYLAND_LISTENER` macro, `CBufferMemo::m_DeleteListener`, `OwningRc<CVulkanTexture>`, `std::unordered_map<wlr_buffer*, CBufferMemo>`.
- **Dependencies:** `rc.h`, Vulkan render types, wlroots forward declarations.
- **Integration role:** Shared utility for components needing stable texture reuse keyed by `wlr_buffer*`.
- **Risks:** Macro-based listener wiring is compact but fragile to member renames; map key uses raw pointer identity.
- **Study notes:** `LookupVulkanTexture` returns owning ref intentionally to keep lock/ref semantics safe.

### FILE: `sources/gaming/gamescope/src/GamescopeVersion.h.in`
- **Purpose:** Build-time template exposing version/tag string.
- **Important symbols/config:** `k_szGamescopeVersion = "@VCS_TAG@"`.
- **Dependencies:** Build system substitution of `@VCS_TAG@`.
- **Integration role:** Central source for runtime/version reporting.
- **Risks:** Missing/incorrect substitution yields misleading version strings.
- **Study notes:** Static constexpr array avoids allocation/runtime formatting.

### FILE: `sources/gaming/gamescope/src/InputEmulation.cpp`
- **Purpose:** libei-based virtual input server (when `HAVE_LIBEIS`) handling client lifecycle and forwarding input into wlserver.
- **Important symbols/config:** `GamescopeInputServer::Init`, `OnPollIn`, `EIS_EVENT_*` switch, static `s_uSequence`, scroll accumulation `m_flScrollAccum`.
- **Dependencies:** `libeis`, backend notification (`GetBackend()->NotifyPhysicalInput`), wlserver injection APIs (`wlserver_mousemotion`, `wlserver_key`, etc.).
- **Integration role:** Accepts external emulated input via socket and feeds compositor input path.
- **Risks:** Broad event switch with default “Unhandled” path; touch intentionally unsupported; static sequence counter shared per process context.
- **Study notes:** Device creation/removal is capability-driven (`SEAT_BIND`), with client userdata storing active `eis_device*`.

### FILE: `sources/gaming/gamescope/src/InputEmulation.h`
- **Purpose:** Declares `GamescopeInputServer` as `IWaitable`.
- **Important symbols/config:** `Init(socketPath)`, `GetFD`, `OnPollIn`, fields `m_pEis`, `m_nFd`, `m_flScrollAccum`.
- **Dependencies:** `waitable.h`, forward-declared `eis`.
- **Integration role:** Pluggable pollable endpoint for main event loop.
- **Risks:** Lifetime requires matching `Init` success before polling.
- **Study notes:** Minimal interface mirrors other input waitables.

### FILE: `sources/gaming/gamescope/src/LibInputHandler.cpp`
- **Purpose:** Direct libinput event ingestion for contexts without session-managed wlroots input stack.
- **Important symbols/config:** `CLibInputHandler::Init`, static `s_LibInputInterface`, `OnPollIn` event switch, deferred destroy via `defer(...)`.
- **Dependencies:** `libinput`, `udev`, backend notifications, wlserver input injection.
- **Integration role:** Alternate physical input path (notably VR/global input scenarios).
- **Risks:** Open-restricted ignores session permissions beyond plain `open`; one formatting oddity in `wlserver_key` line suggests style/merge artifact.
- **Study notes:** Scroll wheel uses v120 accumulation and dispatches once after batch processing.

### FILE: `sources/gaming/gamescope/src/LibInputHandler.h`
- **Purpose:** Declares `CLibInputHandler` as pollable input source.
- **Important symbols/config:** `m_pUdev`, `m_pLibInput`, `m_flScrollAccum`, static `s_LibInputInterface`.
- **Dependencies:** `waitable.h`, forward declarations for libinput/udev types.
- **Integration role:** Header contract for non-session input backend.
- **Risks:** Raw pointers demand strict init/destruct ordering.
- **Study notes:** Symmetric structure with `InputEmulation` classes.

### FILE: `sources/gaming/gamescope/src/Ratio.h`
- **Purpose:** Generic reduced-fraction type with parsing and comparisons.
- **Important symbols/config:** `Ratio<T>`, `Set`, string ctor parsing `"num:denom"`, relational operators via cross-multiplication.
- **Dependencies:** `<numeric>` (`std::gcd`), `<charconv>`.
- **Integration role:** Utility for ratio-based config/math elsewhere.
- **Risks:** No overflow protection in cross-multiply comparisons; parse ignores `from_chars` error codes and may keep zero defaults.
- **Study notes:** Undefined represented as denominator `0`.

### FILE: `sources/gaming/gamescope/src/Timeline.cpp`
- **Purpose:** DRM syncobj + Vulkan timeline semaphore bridge; timeline points for acquire/release semantics.
- **Important symbols/config:** `CTimeline::Create`, `SyncobjFdToHandle`, `ToVkSemaphore`, templated `CTimelinePoint<Type>` methods (`Wait`, `CreateEventFd`, destructor auto-signal for release points).
- **Dependencies:** DRM ioctls (`drmSyncobj*`, `DRM_IOCTL_SYNCOBJ_EVENTFD`), `eventfd`, global Vulkan device `g_device`.
- **Integration role:** Core explicit-sync primitive between compositor, DRM, and Vulkan.
- **Risks:** Heavy dependence on valid DRM render FD and syncobj state; ioctl failures degrade synchronization path; destructor side effects (signal on release type).
- **Study notes:** `CreateEventFd` returns `{fd, alreadySignalled}` tuple convention for efficient wait registration.

### FILE: `sources/gaming/gamescope/src/Timeline.h`
- **Purpose:** Declares timeline/sync abstractions and typed timeline points.
- **Important symbols/config:** `TimelinePointType {Acquire, Release}`, `CTimeline`, `CTimelinePoint<Type>`, aliases `CAcquireTimelinePoint`, `CReleaseTimelinePoint`.
- **Dependencies:** `NonCopyable`, `VulkanTimelineSemaphore_t`.
- **Integration role:** Shared API surface for explicit synchronization across backend/framebuffer paths.
- **Risks:** Move ctor exists for `CTimeline` but no full move assignment shown; ownership semantics rely on disciplined use.
- **Study notes:** `ShouldSignalOnDestruction()` is compile-time constant per point type.

### FILE: `sources/gaming/gamescope/src/backend.cpp`
- **Purpose:** Implements backend singleton selection/setup and base backend/framebuffer helpers.
- **Important symbols/config:** `IBackend::Set/Get`, `g_bAllowDeferredBackend`, `CBaseBackendFb::IncRef/DecRef/SetBuffer/SetReleasePoint`, convars (`cv_backend`, `cv_touch_*`) and commands (`backend_info`, `backend_set_dirty`).
- **Dependencies:** Deferred backend wrapper, wlroots buffer lock/unlock, timeline release points, vblank timer helpers.
- **Integration role:** Central backend lifecycle + generic framebuffer ownership behavior.
- **Risks:** Switching backends deletes existing singleton; refcount/timeline interplay is subtle; assumes `GetCurrentConnector()` validity in debug dump paths.
- **Study notes:** `SetReleasePoint` can detach client buffer early to hand release timing to explicit sync point.

### FILE: `sources/gaming/gamescope/src/backend.h`
- **Purpose:** Major backend interface/contracts for connectors, framebuffers, capabilities, HDR metadata blobs, and virtual connectors.
- **Important symbols/config:** `IBackend`, `IBackendConnector`, `IBackendFb`, `CBaseBackend*`, `BackendConnectorHDRInfo`, `BackendBlob`, virtual connector strategy utilities and constants.
- **Dependencies:** Vulkan, DRM, convar system, timeline API, shared enums/types.
- **Integration role:** Core abstraction boundary across DRM/SDL/Wayland/OpenVR/headless implementations.
- **Risks:** Large interface surface increases implementation drift risk; several helper assumptions are single-display oriented.
- **Study notes:** `BackendBlob` destructor calls backend callback when owned, enabling backend-specific handle cleanup.

### FILE: `sources/gaming/gamescope/src/backends.h`
- **Purpose:** Backend enum and forward declarations.
- **Important symbols/config:** `GamescopeBackend {Auto, DRM, SDL, OpenVR, Headless, Wayland}`.
- **Dependencies:** None beyond namespace.
- **Integration role:** Lightweight compile-time type and selector index.
- **Risks:** Enum/order changes can affect option parsing assumptions.
- **Study notes:** Used by `main.cpp` backend selection logic.

### FILE: `sources/gaming/gamescope/src/color_bench.cpp`
- **Purpose:** Google Benchmark suite for color transform generation and custom algorithm find/contains performance.
- **Important symbols/config:** `BenchmarkCalcColorTransform`, LUT globals (`lut1d`, `lut3d`), `BENCHMARK(...)` registrations.
- **Dependencies:** `benchmark` library, `color_helpers_impl.h`, `Utils/Algorithm.h`.
- **Integration role:** Performance regression tracking for color pipeline and utility algorithms.
- **Risks:** Uses `rand()` without fixed seed control; benchmark validity may vary by environment.
- **Study notes:** Includes both HDR (`PQ`) and SDR (`Gamma22`) transform benchmark paths.

### FILE: `sources/gaming/gamescope/src/color_helpers.cpp`
- **Purpose:** Implements color science, LUT loading/interpolation, shaper + 3D LUT transform generation, gamut/tonemap helpers.
- **Important symbols/config:** conversion funcs (`xyY_to_XYZ`, `chromatic_adaptation_matrix`), LUT apply funcs (trilinear/tetrahedral), `calcColorTransform<>`, globals `g_bUseSourceEOTFForShaper`, `g_bHuePreservationWhenClipping`.
- **Dependencies:** GLM math, standard math libs, structures from `color_helpers.h`.
- **Integration role:** Central CPU-side color pipeline builder feeding render/Vulkan LUT usage.
- **Risks:** Numerical sensitivity, global mutable flags, branch-heavy interpolation paths; some behavior depends on prior LUT `finalize()`.
- **Study notes:** Supports optional “look” LUT pre-transform and virtual white adaptation with optional gain limiting.

### FILE: `sources/gaming/gamescope/src/color_helpers.h`
- **Purpose:** Declares color structs/constants/utilities and tonemapping/lut APIs.
- **Important symbols/config:** `EOTF`, `displaycolorimetry_t`, `tonemapping_t`, `eetf_2390_t`, LUT structs, static reference colorimetries (`709`, `2020`, Steam Deck variants), `calcColorTransform` template declaration.
- **Dependencies:** GLM, `<vector>`, math helpers.
- **Integration role:** Shared color API used by renderer, tests, benchmarks.
- **Risks:** Many inline math helpers can hide edge-case behavior; parse/enum stability matters because values are externally exposed.
- **Study notes:** Explicit comments note ABI/value stability requirements for Steam-exposed enums.

### FILE: `sources/gaming/gamescope/src/color_helpers_impl.h`
- **Purpose:** Centralizes LUT dimension constants and explicit template instantiation hook.
- **Important symbols/config:** `rendervulkan::s_nLutEdgeSize3d=17`, `s_nLutSize1d=4096`, `REGISTER_LUT_EDGE_SIZE(...)` under `COLOR_HELPERS_CPP`.
- **Dependencies:** `color_helpers.h`.
- **Integration role:** Keeps LUT sizing consistent between runtime and benchmarks/tests.
- **Risks:** Mismatch between declared sizes and shader/runtime expectations would break color correctness.
- **Study notes:** Only instantiates for render path edge size by default.

### FILE: `sources/gaming/gamescope/src/color_tests.cpp`
- **Purpose:** Ad-hoc executable for manual color math validation and experimentation.
- **Important symbols/config:** `color_tests()`, `test_eetf2390_mono()`, many `#if 0` blocks for optional experiments.
- **Dependencies:** `color_helpers.h`, GLM string conversion.
- **Integration role:** Developer validation utility, not formal unit tests.
- **Risks:** Mostly disabled code; easy for drift/bitrot; assertions are replaced by print inspection.
- **Study notes:** Active path currently exercises chromatic adaptation debug prints.

### FILE: `sources/gaming/gamescope/src/commit.cpp`
- **Purpose:** Implements commit object lifecycle, fence wait handling, presentation feedback cleanup, and upscale decision helper.
- **Important symbols/config:** `commit_t` ctor/dtor, `OnPollIn`, `Signal`, `SetFence`, `CloseFenceInternal`, `ShouldPreemptivelyUpscale`.
- **Dependencies:** wlserver lock/feedback APIs, Vulkan texture types, async waiter `g_ImageWaiter`, compositor nudge, Mango updates.
- **Integration role:** Represents a submitted client frame/commit crossing async fence readiness into compositor scheduling.
- **Risks:** Destructor assumes `buf` valid for unlock path; fence close/removal races guarded by mutex but still timing-sensitive; static frame-time tracking in mango nudge path.
- **Study notes:** `Signal()` pushes done-commit entries into shared list for downstream processing.

### FILE: `sources/gaming/gamescope/src/commit.h`
- **Purpose:** Declares `commit_t` data model and helper accessors for original vs upscaled texture.
- **Important symbols/config:** fields for buffer/texture, presentation metadata, fence state mutex, `GetTexture(...)`, `UpscaledTexture_t`.
- **Dependencies:** shared compositor structs (`steamcompmgr_shared.hpp`), waitable/noncopyable, Vulkan types.
- **Integration role:** Core per-frame carrier object used across render/scheduling/presentation paths.
- **Risks:** Large mutable struct with many public fields increases invariants burden.
- **Study notes:** `GetTexture` caches upscaled texture by filter/scaler/output size key.

### FILE: `sources/gaming/gamescope/src/convar.cpp`
- **Purpose:** Implements command registry/execution and built-in help/version commands.
- **Important symbols/config:** `ConCommand::Exec`, static map `GetCommands()`, `cc_help`, `cc_version`, global `console_log`.
- **Dependencies:** `convar.h`, version utility.
- **Integration role:** Runtime control plane for diagnostics/tuning.
- **Risks:** `assert` on duplicate registration; missing command returns generic warning.
- **Study notes:** Help output is sorted by command name for stable listing.

### FILE: `sources/gaming/gamescope/src/convar.h`
- **Purpose:** Templated console variable + command framework with parsing/conversion helpers.
- **Important symbols/config:** `Parse<T>`, bool specialization, `ConCommand`, `ConVar<T>`, callback mechanism, tokenization helpers.
- **Dependencies:** `Dict`, logging, C++ templates/type traits.
- **Integration role:** Widely used config system across backend/render/input subsystems.
- **Risks:** `Parse<bool>` treats any non-`"true"` non-numeric input as false; callbacks can recurse if not guarded (`m_bInCallback` guard exists).
- **Study notes:** `ConVar` inherits `ConCommand`, so querying with one arg prints value+description.

### FILE: `sources/gaming/gamescope/src/convar_script.cpp`
- **Purpose:** Optional scripting bridge (when `HAVE_SCRIPTING`) exposing `ConCommand`/`ConVar` to Lua/sol.
- **Important symbols/config:** `ConVarScriptRegistrar`, `RegisterScript`, `REGISTER_CONVAR_TYPE(...)` macro registrations.
- **Dependencies:** `Script/Script.h` (sol2), backend enums/types.
- **Integration role:** Enables script-driven runtime control and startup automation.
- **Risks:** Template registration list must track supported types manually.
- **Study notes:** Base convar map key is name string into script manager namespace.

### FILE: `sources/gaming/gamescope/src/drm_include.h`
- **Purpose:** Aggregates DRM/wlroots headers and defines fallback enums absent on some systems.
- **Important symbols/config:** custom `drm_color_encoding`, `drm_colorspace`, `amdgpu_transfer_function`, content-type defines.
- **Dependencies:** libdrm headers, wlroots dmabuf/drm_format_set, HDMI header.
- **Integration role:** Compatibility shim for cross-distro/kernel-header variability.
- **Risks:** Local enum copies can drift from upstream kernel definitions.
- **Study notes:** Explicit comment notes missing `drm_color_mgmt.h` availability issues.

### FILE: `sources/gaming/gamescope/src/edid.cpp`
- **Purpose:** EDID patch/generation utilities for rotation and HDR metadata injection plus optional write-out.
- **Important symbols/config:** `PatchEdid`, `WritePatchedEdid`, `GenerateSimpleEdid`, bit helpers, checksum helpers, `encode_max_luminance`.
- **Dependencies:** `BackendConnectorHDRInfo`, HDMI constants, libdisplay-info headers, filesystem I/O.
- **Integration role:** Produces client-visible EDID variants reflecting gamescope output policy/capabilities.
- **Risks:** Byte-level EDID mutation is brittle; CTA insertion logic assumes layout constraints; extensive heuristic bail-outs.
- **Study notes:** Returns `nullopt` when no patch is needed unless rotation requested, preserving caller ability to skip writes.

### FILE: `sources/gaming/gamescope/src/edid.h`
- **Purpose:** Public EDID patch/write/generate API.
- **Important symbols/config:** `GetPatchedEdidPath`, `WritePatchedEdid`, `GenerateSimpleEdid`, `PatchEdid`.
- **Dependencies:** standard containers/span/optional.
- **Integration role:** Interface consumed by backend/output setup code.
- **Risks:** Callers must handle `std::optional` semantics correctly.
- **Study notes:** Exposes both in-memory patching and env-driven file export.

### FILE: `sources/gaming/gamescope/src/gamescope_base_edid.bin`
- **Purpose:** Binary base EDID payload used for synthetic EDID generation.
- **Important symbols/config:** Raw 256-byte-like blob (base + extension).
- **Dependencies:** Referenced conceptually by EDID generation path (mirrored as constexpr bytes in `edid.cpp`).
- **Integration role:** Template identity/timing base for virtual/simple displays.
- **Risks:** Potential divergence between this file and hardcoded `s_GamescopeBaseEdid` in source.
- **Study notes:** Treat as data asset, not code; verify checksums if modified.

### FILE: `sources/gaming/gamescope/src/gamescope_shared.h`
- **Purpose:** Shared enums/constants for modes, screen type, colorspace, selections, orientation.
- **Important symbols/config:** `GamescopeAppTextureColorspace`, `ColorspaceIsHDR`, `GamescopeScreenType`, `kDisablePartialComposition`.
- **Dependencies:** `<cstdint>`.
- **Integration role:** Common ABI-ish definitions used across multiple modules.
- **Risks:** Enum value changes can break protocol/shared-memory expectations.
- **Study notes:** `GamescopeAppTextureColorspace_Count/Bits` suggests packed/serialized use.

### FILE: `sources/gaming/gamescope/src/gpuvis_trace_utils.h`
- **Purpose:** Single-header tracing utility for tracefs/gpuvis with optional implementation via macro.
- **Important symbols/config:** `gpuvis_trace_*` API family, RAII blocks (`GpuvisTraceBlock`), `GPUVIS_TRACE_IMPLEMENTATION`, `GPUVIS_TRACE_UTILS_DISABLE`.
- **Dependencies:** Linux tracefs/syscalls when enabled; falls back to no-op stubs otherwise.
- **Integration role:** Instrumentation and capture support for timing/perf diagnostics.
- **Risks:** Header-only implementation complexity; command execution (`trace-cmd`) paths may fail silently in constrained envs.
- **Study notes:** Supports context begin/end markers and hot-function call aggregation.

### FILE: `sources/gaming/gamescope/src/hdmi.h`
- **Purpose:** HDMI HDR metadata constants and compatibility struct definitions when DRM headers are unavailable.
- **Important symbols/config:** `HDMI_EOTF_*`, fallback `hdr_metadata_infoframe` / `hdr_output_metadata`.
- **Dependencies:** `drm_mode.h` if `HAVE_DRM`, otherwise local struct copies.
- **Integration role:** Normalizes HDR metadata type availability for build targets.
- **Risks:** Local fallback must stay layout-compatible with kernel/userspace expectations.
- **Study notes:** Comments document CTA encoding semantics for luminance/primaries.

### FILE: `sources/gaming/gamescope/src/ime.cpp`
- **Purpose:** Implements Gamescope IME protocol server, keymap synthesis, UTF-8 decoding, text/action injection, and pointer event passthrough.
- **Important symbols/config:** `create_ime_manager`, `type_text`, `perform_action`, `generate_keymap`, timers (`reset_ime_keyboard`, `release_key_if_needed`), action map.
- **Dependencies:** wlroots seat/keyboard APIs, xkbcommon, custom protocol `gamescope-input-method`.
- **Integration role:** Enables virtual keyboard/text input integration (including Steam keyboard behaviors) and IME-driven pointer events.
- **Risks:** Dynamic keymap switching is race-prone (mitigated with delayed reset timers); UTF-8 decoder is custom/minimal; keycode pool wrap logs and reuses.
- **Study notes:** Prefers existing virtual keyboard keymap path when possible before generating custom IME keymap.

### FILE: `sources/gaming/gamescope/src/ime.hpp`
- **Purpose:** IME public function declarations.
- **Important symbols/config:** `create_ime_manager`, `create_local_ime`, `destroy_ime`, `type_text`, `perform_action`.
- **Dependencies:** `wlserver.hpp`, generated protocol header.
- **Integration role:** Minimal API for subsystems needing local or protocol-backed IME access.
- **Risks:** Opaque struct lifecycle must follow create/destroy pairing.
- **Study notes:** Local IME creation allows internal callers without client protocol object.

### FILE: `sources/gaming/gamescope/src/layer_defines.h`
- **Purpose:** Shared flag bit definitions for Gamescope layer client behavior.
- **Important symbols/config:** `GamescopeLayerClient::Flag::{DisableHDR, ForceBypass, FrameLimiterAware, NoSuboptimal, ForceSwapchainExtent}`.
- **Dependencies:** `<cstdint>`, `<string_view>` (unused here).
- **Integration role:** Defines contract bits likely consumed by layer/client interop paths.
- **Risks:** Bit assignment changes are compatibility-sensitive.
- **Study notes:** Compact namespace-style constants rather than enum class.

### FILE: `sources/gaming/gamescope/src/log.cpp`
- **Purpose:** Logging implementation with priorities, colored prefixes, dynamic per-scope verbosity convars, and listener callbacks.
- **Important symbols/config:** `LogScope`, `GetLogPriorityText`, `LogConVar_t` (`log_<scope>`), `errorf_errno`.
- **Dependencies:** `convar` system, process name utility, std::format.
- **Integration role:** Cross-cutting diagnostics infrastructure.
- **Risks:** Logging from low-level paths may allocate (`vasprintf`, `std::string`), potential overhead under heavy debug output.
- **Study notes:** Listener map allows external sinks/telemetry hooks per log scope.

### FILE: `sources/gaming/gamescope/src/log.hpp`
- **Purpose:** Logging API declarations and priority enum.
- **Important symbols/config:** `LogPriority`, `LogScope` methods, `ATTRIB_PRINTF` annotations, `m_LoggingListeners`.
- **Dependencies:** STL functionals/strings/memory.
- **Integration role:** Header contract used project-wide.
- **Risks:** Public listener map exposes mutable shared state; caller synchronization not enforced.
- **Study notes:** `Enabled()` priority check is simple `<=` against max priority.

### FILE: `sources/gaming/gamescope/src/main.cpp`
- **Purpose:** Program entry point: parse CLI/options/env, choose/init backend, initialize Vulkan/wlserver/xwayland, launch compositor thread, handle signals/shutdown.
- **Important symbols/config:** huge `gamescope_options` table, `usage`, globals (`g_nNested*`, `g_bExposeWayland`, etc.), parsers (`parse_upscaler_*`, `parse_backend_name`), `UpdateCompatEnvVars`, `CheckWaylandPresentationTime`.
- **Dependencies:** backend implementations, wlserver, steamcompmgr, Vulkan setup, scripting, process capability utilities, optional PipeWire/OpenVR/SDL/DRM.
- **Integration role:** Top-level orchestration and runtime policy bootstrap.
- **Risks:** Many globals and compile-time feature branches; env-var side effects are broad; backend fallback logic can mask root init failures.
- **Study notes:** Auto backend selection prioritizes Wayland parent, then X11/SDL, then DRM; explicitly unsets parent `WAYLAND_DISPLAY` for child clients.

### FILE: `sources/gaming/gamescope/src/main.hpp`
- **Purpose:** Declares global runtime configuration variables and upscale enums/helpers shared across modules.
- **Important symbols/config:** `GamescopeUpscaleFilter`, `GamescopeUpscaleScaler`, `DoesHardwareSupportUpscaleFilter`, global externs for output/nested/input/backend prefs.
- **Dependencies:** `<atomic>`, `<getopt.h>`.
- **Integration role:** Shared global state header for compositor/backend/render subsystems.
- **Risks:** Global mutable state coupling complicates reasoning and testability.
- **Study notes:** Filter support helper currently treats only `LINEAR` as hardware-supported.

### FILE: `sources/gaming/gamescope/src/mangoapp.cpp`
- **Purpose:** Sends runtime performance/status telemetry to MangoApp via SysV message queue.
- **Important symbols/config:** `init_mangoapp`, `mangoapp_update`, `mangoapp_output_update`, `mangoapp_msg_v1` packed struct.
- **Dependencies:** SysV IPC (`ftok/msgget/msgsnd`), compositor globals (`focusWindow_pid`, `g_bFSRActive`, output dims/refresh, HDR flags).
- **Integration role:** External overlay integration channel for frame timing/metadata.
- **Risks:** IPC failures are not strongly handled; struct layout/versioning must remain append-only (comment warns).
- **Study notes:** `mangoapp_output_update` tracks base-plane commit ID deltas to derive visible frametime updates.

