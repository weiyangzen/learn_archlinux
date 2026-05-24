# Research: sources/gaming/gamescope/src/WaylandServer/GamescopeActionBinding.h

Source group: `group-017874-88bc8c1e94df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/gamescope/src/WaylandServer/GamescopeActionBinding.h`

- **Purpose**
  - Implements Wayland protocol objects for action bindings (`gamescope_action_binding` + manager), focused on keyboard-triggered hotkeys and trigger signaling back to clients.

- **Important symbols/configuration**
  - `NormalizeKeysymForHotkey`, `k_mapKeysymRemapping`: uppercases/remaps keysyms to reduce alias mismatches.
  - `Keybind_t`: stores normalized keysym set + debug name.
  - `CGamescopeActionBinding`: stores description, triggers, arm flags, executes trigger events.
  - `Execute()`: sends `gamescope_action_binding_send_triggered(...)` with sequence and split nanosecond timestamp.
  - Arm flags used: `GAMESCOPE_ACTION_BINDING_ARM_FLAG_NO_BLOCK`, `...ONE_SHOT`.
  - Static registry: `CGamescopeActionBinding::s_Bindings`.

- **Dependencies**
  - Wayland helpers (`WaylandProtocol.h`, `WaylandResource` macros).
  - Generated protocol header (`gamescope-action-binding-protocol.h`).
  - `xkbcommon`/wlroots keyboard types for keysym handling.
  - Logging (`log.hpp`), utility headers, optional arm state.

- **Integration role**
  - Exposes server-side binding objects created by `CGamescopeActionBindingManager`.
  - Runtime key-processing code elsewhere can iterate `GetBindings()` and compare pressed keysyms against `GetKeyboardTriggers()`, then call `Execute()`.

- **Risks**
  - `unordered_set` iteration makes debug trigger name ordering nondeterministic.
  - Alias normalization is explicitly incomplete (commented bug/TODO).
  - `bBlockInput` naming/logic may be confusing (`NO_BLOCK` flag currently drives returned bool directly).
  - Global `s_Bindings` is raw-pointer based and not synchronization-safe.
  - No explicit validation of malformed `wl_array` payload shape beyond byte-size division.

- **Study notes**
  - Trace where `Execute()` return value is consumed to confirm input-block semantics.
  - Confirm protocol guarantees for `add_keyboard_trigger` payload typing.
  - Check whether deterministic ordering of key chord names is desirable for logs/tests.

---

## FILE: `sources/gaming/gamescope/src/WaylandServer/LinuxDrmSyncobj.h`

- **Purpose**
  - Server-side implementation of `wp_linux_drm_syncobj_manager_v1`, timeline import, and per-surface explicit sync acquire/release points.

- **Important symbols/configuration**
  - `CLinuxDrmSyncobjTimeline`: wraps `std::shared_ptr<CTimeline>`.
  - `CLinuxDrmSyncobjSurface`: stores acquire/release timeline+point and links into `wlserver_wl_surface_info::pSyncobjSurface`.
  - `SetAcquirePoint` / `SetReleasePoint`: accept nullable timeline resource and 64-bit point split hi/lo.
  - `HasExplicitSync`, `ExtractAcquireTimelinePoint`, `ExtractReleaseTimelinePoint`: handoff APIs for compositor logic.
  - `CLinuxDrmSyncobjManager::GetSurface` enforces one syncobj-surface per wl_surface.
  - `ImportTimeline`: imports FD into `CTimeline`, validates with `IsValid()`.

- **Dependencies**
  - Wayland protocol/resource framework.
  - Legacy wlserver surface metadata (`WaylandServerLegacy.h`).
  - Timeline primitives (`Timeline.h` and point wrappers).
  - wlroots surface lookup (`wlr_surface_from_resource`).

- **Integration role**
  - Bridges protocol state into per-surface compositor metadata so frame submission/presentation logic can wait/signal syncobj timeline points.

- **Risks**
  - Relies on raw `wlserver_wl_surface_info*` lifecycle correctness; dangling pointer would be severe.
  - `FromWlResource<CLinuxDrmSyncobjTimeline>` assumes correct resource type (protocol should enforce, but cast is unchecked).
  - `CheckAllocation` on `std::shared_ptr` is mostly redundant in normal C++ allocation model (exceptions vs null).
  - Error path behavior for invalid imported FD depends on `CTimeline` ownership semantics.

- **Study notes**
  - Verify where `Extract*TimelinePoint` outputs are consumed in commit/submit pipeline.
  - Confirm destruction ordering between wl_surface teardown and `CLinuxDrmSyncobjSurface::Detach()`.

---

## FILE: `sources/gaming/gamescope/src/WaylandServer/Reshade.h`

- **Purpose**
  - Implements `gamescope_reshade` Wayland interface to set/enable/disable effects and update uniform variables.

- **Important symbols/configuration**
  - `CReshadeManager` methods map protocol requests to `reshade_effect_manager_*` APIs.
  - `SetEffect(...)` installs callback and forwards readiness via `gamescope_reshade_send_effect_ready`.
  - `SetUniformVariable(...)` copies wl_array bytes into heap buffer and passes pointer to effect manager.

- **Dependencies**
  - Wayland protocol/resource wrappers.
  - Generated reshade protocol header.
  - `reshade_effect_manager.hpp` backend.

- **Integration role**
  - Client-facing control plane for reshade effect lifecycle and parameter updates.

- **Risks**
  - Ownership/lifetime of `data_copy` in `SetUniformVariable` is unclear; leak/UAF risk depends on backend contract.
  - No explicit size passed with `data_copy` here; correctness depends on backend inferring size via key or external state.
  - Callback captures `this`; async callback after resource destruction could be unsafe unless manager guards it.

- **Study notes**
  - Inspect `reshade_effect_manager_set_uniform_variable` signature/implementation for ownership and length handling.
  - Validate callback threading and resource lifetime guarantees.

---

## FILE: `sources/gaming/gamescope/src/WaylandServer/WaylandDecls.h`

- **Purpose**
  - Central forward declarations and protocol type aliases to reduce include coupling across Wayland server modules.

- **Important symbols/configuration**
  - Declares `CWaylandResource` and variadic `CWaylandProtocol`.
  - Aliases:
    - `CLinuxDrmSyncobj = CWaylandProtocol<CLinuxDrmSyncobjManager>`
    - `CReshade = CWaylandProtocol<CReshadeManager>`
    - `CGamescopeActionBindingProtocol = CWaylandProtocol<CGamescopeActionBindingManager>`

- **Dependencies**
  - Pure declaration header; no heavy runtime deps.

- **Integration role**
  - Lets other components reference protocol types without pulling full protocol/resource definitions.

- **Risks**
  - Alias list must stay synced with actual protocol manager classes; drift causes compile/link friction.

- **Study notes**
  - Good place to inventory all exported custom Wayland globals in gamescope.

---

## FILE: `sources/gaming/gamescope/src/WaylandServer/WaylandProtocol.h`

- **Purpose**
  - Generic protocol-global bootstrapper: creates Wayland globals for one or more manager resource types and binds clients to resource instances.

- **Important symbols/configuration**
  - `template <typename... Types> class CWaylandProtocol`.
  - Constructor fold expression `(CreateGlobal<Types>(), ...)`.
  - `CreateGlobal<T>()`: `wl_global_create(..., T::Interface, T::Version, this, bind_cb)`.
  - `Bind<T>()`: calls `CWaylandResource::Create<T>(...)`.
  - Stores created globals in `m_pGlobals`.

- **Dependencies**
  - Wayland server core global APIs.
  - `WaylandResource.h` factory path.

- **Integration role**
  - Shared infrastructure used by aliases in `WaylandDecls.h` to register protocol managers on a display.

- **Risks**
  - No explicit destructor cleanup for `wl_global*` list here (likely acceptable if display teardown owns it, but worth confirming).
  - Version passed to `Create<T>` comes from bind callback; behavior depends on Wayland’s negotiated version guarantees.

- **Study notes**
  - Confirm lifecycle expectations for `wl_global` ownership in project teardown paths.

---

## FILE: `sources/gaming/gamescope/src/WaylandServer/WaylandResource.h`

- **Purpose**
  - Base class + macros for implementing Wayland protocol resources with consistent creation, dispatch, and destruction wiring.

- **Important symbols/configuration**
  - Macros:
    - `WL_PROTO_DEFINE(type, version)` declares protocol constants/interface.
    - `WL_PROTO(type, method)` maps Wayland request to member function.
    - `WL_PROTO_DESTROY()` auto-destroys resource.
  - `CWaylandResource::Create<T>`:
    - creates `wl_resource`,
    - allocates `T`,
    - installs `T::Implementation`,
    - sets destroy callback to `delete` user data.
  - Helpers: `CheckAllocation`, `FromWlResource`, `ToUint64`.

- **Dependencies**
  - Wayland server core.
  - `NonCopyable` utility.

- **Integration role**
  - Core object model used by all custom Wayland resources in this directory.

- **Risks**
  - If `new T` fails in non-throwing mode, created `wl_resource` is not explicitly destroyed on early return.
  - Type casts from `wl_resource_get_user_data` are unchecked and trust protocol correctness.
  - Macro-based dispatch trades safety/readability for terseness.

- **Study notes**
  - Review build exception mode and allocation failure policy to judge `CheckAllocation` practicality.

---

## FILE: `sources/gaming/gamescope/src/WaylandServer/WaylandServerLegacy.h`

- **Purpose**
  - Legacy bridge header defining `wlserver_wl_surface_info` and related state shared between wlroots surfaces and gamescope subsystems.

- **Important symbols/configuration**
  - `wlserver_wl_surface_info` fields:
    - links to x11/xdg wrappers,
    - `pSyncobjSurface` hook for explicit sync protocol object,
    - wl_surface listeners (`commit`, `destroy`),
    - swapchain/presentation feedback state,
    - present timing/sequencing fields.
  - `wlserver_vk_swapchain_feedback`: Vulkan swapchain metadata plus optional HDR blob.
  - `get_wl_surface_info(wlr_surface*)` accessor declaration.

- **Dependencies**
  - wlroots compositor types.
  - Vulkan types.
  - Wayland protocol declarations for syncobj surface pointer type.

- **Integration role**
  - Shared per-surface state nexus used by compositor, presentation feedback, swapchain logic, and syncobj protocol layer.

- **Risks**
  - Heavy raw-pointer/lifecycle coupling across subsystems.
  - Listener-based lifetime paths can be fragile if detach/cleanup ordering diverges.
  - Header mixes many concerns (presentation, sync, swapchain), increasing accidental coupling.

- **Study notes**
  - Track who owns/initializes/cleans `wlserver_wl_surface_info` in implementation files to understand lifetime guarantees.

