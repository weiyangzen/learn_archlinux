# Research: sources/input/fcitx5/src/frontend/waylandim/waylandimserverbase.cpp

Source group: `group-022562-36bb8fb685c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/fcitx5/src/frontend/waylandim/CMakeLists.txt`
- **Purpose:** Build/install the `waylandim` frontend addon and generate Wayland protocol client code for text-input v1/v3.
- **Important symbols/config:** `WAYLAND_IM_PROTOCOL_SRCS`, `ecm_add_wayland_client_protocol(...)`, `add_fcitx5_addon(waylandim ...)`, `fcitx5_export_module(WaylandIM ...)`.
- **Dependencies:** Wayland client libs, XKB, multiple Fcitx Wayland modules (`Core`, `InputMethod`, `InputMethodV2`, Plasma/WLR protocol wrappers).
- **Integration role:** Defines the complete compilation unit list and exports `waylandim_public.h` API surface; installs addon metadata/config.
- **Risks:** Protocol XML path/version mismatches break codegen; link dependency drift can fail build on distros missing optional protocol packages.
- **Study notes:** This file is the fastest map of module boundaries (servers, monitors, virtual IC layer) and external protocol bindings.

## FILE: `sources/input/fcitx5/src/frontend/waylandim/appmonitor.cpp`
- **Purpose:** Implements monitor aggregation logic across multiple backend-specific app monitors.
- **Important symbols/config:** `AggregatedAppMonitor::isAvailable`, `activeMonitor`, `addSubMonitor`, `subMonitors_`, forwarded `appUpdated` signal.
- **Dependencies:** `AppMonitor` interface + `fcitx-utils` signal system.
- **Integration role:** Central selector that only forwards updates from currently active backend monitor.
- **Risks:** Active monitor priority is insertion-order; if two backends are available simultaneously, first one silently wins.
- **Study notes:** Monitor precedence behavior is controlled by creation order in `WaylandIMModule::appMonitor()`.

## FILE: `sources/input/fcitx5/src/frontend/waylandim/appmonitor.h`
- **Purpose:** Defines abstract app-state/focus monitor contract and aggregated implementation type.
- **Important symbols/config:** `class AppMonitor`, `Signal appUpdated(appState, focus)`, pure virtual `isAvailable()`, `AggregatedAppMonitor`.
- **Dependencies:** STL containers, `fcitx-utils/signals.h`.
- **Integration role:** Shared interface used by virtual input-context routing logic.
- **Risks:** No explicit thread-safety contract in interface; callers assume event-loop/thread affinity.
- **Study notes:** `appState` key/value schema is opaque here; concrete monitors define key identity strategy.

## FILE: `sources/input/fcitx5/src/frontend/waylandim/plasmaappmonitor.cpp`
- **Purpose:** Tracks KDE Plasma windows via `org_kde_plasma_window_management` and emits app-id/focus mapping.
- **Important symbols/config:** `PlasmaWindow`, `PlasmaAppMonitor::setup/remove/refresh`, `windowWithUuid`, `stateChanged`, `appIdChanged`.
- **Dependencies:** Fcitx Wayland display wrapper and generated Plasma protocol bindings.
- **Integration role:** One backend monitor feeding `AppMonitor` events for app-aware virtual IC selection.
- **Risks:** Focus selection picks first active inserted app key; duplicate/rapid state updates may cause transient focus ambiguity.
- **Study notes:** Uses protocol-provided UUID as stable key (better than transient object ID).

## FILE: `sources/input/fcitx5/src/frontend/waylandim/plasmaappmonitor.h`
- **Purpose:** Declares Plasma app monitor API and storage.
- **Important symbols/config:** `globalConn_`, `windowConn_`, `windows_` map keyed by `OrgKdePlasmaWindow*`.
- **Dependencies:** `fcitx-wayland/core/display.h`, monitor base class.
- **Integration role:** Header contract for KDE-specific monitor plugged into aggregator.
- **Risks:** Raw protocol pointer keys rely on strict lifecycle callbacks; stale-pointer risks if protocol behavior deviates.
- **Study notes:** `refresh()` is public and called by nested `PlasmaWindow` helper on updates.

## FILE: `sources/input/fcitx5/src/frontend/waylandim/virtualinputcontext.cpp`
- **Purpose:** Implements app-aware virtual input context delegation and focus orchestration.
- **Important symbols/config:** `VirtualInputContextGlue::delegatedInputContext`, wrapper methods (`focusInWrapper`, `updateSurroundingTextWrapper`), `VirtualInputContextManager::updateFocus/appUpdated`.
- **Dependencies:** `InputContext`, `InputContextManager`, `AppMonitor`, `findValue` utility.
- **Integration role:** Core mechanism that splits one Wayland IM connection into per-application virtual ICs based on monitor focus.
- **Risks:** `assert(!focus || appState.contains(*focus))` can abort in inconsistent monitor events; focus transitions may race with app-state pruning.
- **Study notes:** Key behavior: parent IC remains transport endpoint, while logical events are redirected to focused virtual IC.

## FILE: `sources/input/fcitx5/src/frontend/waylandim/virtualinputcontext.h`
- **Purpose:** Declares glue/virtual IC classes and manager that multiplexes IC behavior by app focus.
- **Important symbols/config:** `VirtualInputContextGlue` delegate pure-virtuals, `VirtualInputContext`, `VirtualInputContextManager`, `managed_`, `focus_`.
- **Dependencies:** Fcitx input-context/event/capability APIs.
- **Integration role:** Reusable abstraction consumed by both V1 and V2 Wayland IM input-context implementations.
- **Risks:** Delegation requires strict override correctness; wrong delegate implementation can desync commit/preedit/key forwarding.
- **Study notes:** `realFocus()` decouples compositor focus lifecycle from fcitx logical focus handling.

## FILE: `sources/input/fcitx5/src/frontend/waylandim/waylandim.conf.in.in`
- **Purpose:** Addon manifest template for runtime registration/config UI.
- **Important symbols/config:** `[Addon]` fields (`Library=libwaylandim`, `Category=Frontend`), dependency list on `core` and `wayland`.
- **Dependencies:** Substituted by CMake (`@PROJECT_VERSION@`, `@FCITX_ADDON_TYPE@`).
- **Integration role:** Enables addon discovery/loading and config exposure in Fcitx addon framework.
- **Risks:** Incorrect dependency/version metadata can prevent addon load.
- **Study notes:** Runtime behavior options are in `WaylandIMConfig`, not this template.

## FILE: `sources/input/fcitx5/src/frontend/waylandim/waylandim.cpp`
- **Purpose:** Implements addon module lifecycle, Wayland connection hooks, server creation, and app-monitor setup.
- **Important symbols/config:** `WaylandIMModule` ctor callbacks (`addConnectionCreatedCallback`, `addConnectionClosedCallback`), `getInputMethodV2`, `hasKeyboardGrab`, `appMonitor`.
- **Dependencies:** Wayland addon API, V1/V2 server classes, Plasma/WLR monitors, desktop-type detection.
- **Integration role:** Top-level orchestrator tying per-display servers, monitor aggregation, and exported addon functions.
- **Risks:** `getInputMethodV2` uses casts based on frontend naming assumptions; malformed/foreign IC types could cause UB.
- **Study notes:** Monitor priority is desktop-dependent: KDE prefers Plasma monitor first, others prefer WLR first.

## FILE: `sources/input/fcitx5/src/frontend/waylandim/waylandim.h`
- **Purpose:** Declares module class and frontend configuration options.
- **Important symbols/config:** `WaylandIMConfig` options:
  - `DetectApplication` (virtual IC/app monitor enable)
  - `PreferKeyEvent` (forward key vs commit text)
  - `PersistentVirtualKeyboard` (V2 lifecycle workaround)
  - `repeatHackDelay = 3000`
- **Dependencies:** Fcitx config/addon core, Wayland public APIs, app monitor types.
- **Integration role:** Central state holder for per-display servers, app monitors, callbacks, and user-config behavior.
- **Risks:** Some options marked “Need restart”; runtime changes may not fully apply without reconnect/reinit.
- **Study notes:** This is the control-plane surface for many protocol-path decisions later in server code.

## FILE: `sources/input/fcitx5/src/frontend/waylandim/waylandim_public.h`
- **Purpose:** Exposes cross-addon callable API declarations.
- **Important symbols/config:** `FCITX_ADDON_DECLARE_FUNCTION` for `getInputMethodV2` and `hasKeyboardGrab`.
- **Dependencies:** Fcitx addon function macro system, `ZwpInputMethodV2` forward decl.
- **Integration role:** Allows other modules/components to query Wayland IM state/functionality.
- **Risks:** API is narrow but strongly type-coupled to Wayland frontend internals.
- **Study notes:** Export side is implemented in `waylandim.h` via `FCITX_ADDON_EXPORT_FUNCTION`.

## FILE: `sources/input/fcitx5/src/frontend/waylandim/waylandimserver.cpp`
- **Purpose:** Implements text-input-unstable-v1 based IM server and its input context behavior.
- **Important symbols/config:** `WaylandIMServer`, `WaylandIMInputContextV1`, `baseFlags`, key callbacks (`keymapCallback/keyCallback/modifiersCallback`), preedit/surrounding/deletion handlers, repeat timer logic.
- **Dependencies:** Wayland v1 input-method protocol wrappers, xkbcommon, fcitx key/event/input APIs, virtual IC manager.
- **Integration role:** Protocol endpoint translating compositor key/text-input events into Fcitx IC events and sending commit/preedit/actions back.
- **Risks:** Bitmask setup uses `1 << xkb_keymap_mod_get_index(...)` (invalid indices can be problematic); manual repeat timing hacks may misbehave under lag.
- **Study notes:** Good reference for mapping v1 content hints/purposes into `CapabilityFlags`.

## FILE: `sources/input/fcitx5/src/frontend/waylandim/waylandimserver.h`
- **Purpose:** Declares V1 server/input-context classes and callback surface.
- **Important symbols/config:** `WaylandIMServer::stateMask_`, `globalIc_`; `WaylandIMInputContextV1` delegate overrides and protocol handlers.
- **Dependencies:** Wayland v1 protocol wrappers, Fcitx eventloop/input APIs, shared base server class.
- **Integration role:** Header-level contract consumed by module orchestrator and implementation file.
- **Risks:** Mixed raw pointers and owning smart pointers require strict lifecycle ordering.
- **Study notes:** `forwardKeyDelegate` path distinguishes codeful raw keys vs symbolic fallback behavior.

## FILE: `sources/input/fcitx5/src/frontend/waylandim/waylandimserverbase.cpp`
- **Purpose:** Implements shared helper logic used by V1 and V2 servers.
- **Important symbols/config:** `mayCommitAsText`, `repeatInfo`, `repeatRate`, `repeatDelay`.
- **Dependencies:** Wayland seat/global lookup, `IWaylandModule::repeatInfo`, key/unicode utilities.
- **Integration role:** Consolidates policy knobs (`PreferKeyEvent`) and repeat fallback defaults (25 Hz / 600 ms).
- **Risks:** Text-commit conversion intentionally excludes control chars only; behavior may differ from app expectations for edge symbols.
- **Study notes:** This file captures cross-protocol behavior invariants and defaults.

## FILE: `sources/input/fcitx5/src/frontend/waylandim/waylandimserverbase.h`
- **Purpose:** Defines shared server state and generic commit-string splitting helper.
- **Important symbols/config:** `safeStringLimit = 4000`, `commitStringWrapper`, `commitStringWrapperImpl` UTF-8 safe chunking, shared xkb state fields.
- **Dependencies:** utf8 helpers, xkbcommon, Wayland display wrapper.
- **Integration role:** Prevents Wayland message-size violations and avoids duplicated logic in protocol versions.
- **Risks:** Chunking aborts entirely on invalid UTF-8 in long string path; could drop commits instead of partial fallback.
- **Study notes:** The 4000-byte cap is a practical guard below 4096 message limit.

## FILE: `sources/input/fcitx5/src/frontend/waylandim/waylandimserverv2.cpp`
- **Purpose:** Implements text-input-unstable-v3/input-method-v2 + virtual-keyboard-v1 server flow.
- **Important symbols/config:** `WaylandIMServerV2`, `WaylandIMInputContextV2`, seat-based `icMap_`, pending activate/deactivate applied on `done`, `vkReady_`, `pressedVKKey_`, content-type mapping, preedit commit model.
- **Dependencies:** input-method-manager-v2, virtual-keyboard-manager-v1, wl_seat globals, xkbcommon, shared base helpers.
- **Integration role:** Modern Wayland path supporting per-seat IM contexts and explicit virtual keyboard forwarding.
- **Risks:** Activation/deactivation deferred to `done` requires protocol-order correctness; stale pressed-key tracking could leave synthetic key state if cleanup paths fail.
- **Study notes:** Keymap dedup (`keymapData_`) avoids redundant vk keymap pushes; persistent-VK option changes object lifecycle.

## FILE: `sources/input/fcitx5/src/frontend/waylandim/waylandimserverv2.h`
- **Purpose:** Declares V2 server/input-context types and state.
- **Important symbols/config:** `init_`, `inputMethodManagerV2_`, `virtualKeyboardManagerV1_`, `keymapData_`, `icMap_`; in IC: `pendingActivate_`, `pendingDeactivate_`, `vkReady_`, `pressedVKKey_`.
- **Dependencies:** V2 protocol wrapper headers and Fcitx core APIs.
- **Integration role:** Type contract for modern Wayland backend with seat-scoped IC handling.
- **Risks:** `icMap_` stores raw IC pointers; destructor must reliably own/delete contexts to avoid leaks/dangles.
- **Study notes:** `xkbState()` exposure supports symbolic-to-keycode fallback in forwarding path.

## FILE: `sources/input/fcitx5/src/frontend/waylandim/wlrappmonitor.cpp`
- **Purpose:** Tracks application toplevels/focus via wlroots foreign-toplevel protocol.
- **Important symbols/config:** `WlrWindow`, `WlrAppMonitor::setup/remove/refresh`, key generation via `wl_proxy_get_id`, state parsing from `wl_array`.
- **Dependencies:** wlroots foreign-toplevel protocol wrappers and Fcitx signal/display wrappers.
- **Integration role:** Non-KDE (and optionally KDE fallback) app monitor backend for virtual IC focus routing.
- **Risks:** Uses protocol object ID as key (session-local, not persistent); focus result depends on update ordering and `done` semantics.
- **Study notes:** Active state is staged (`pendingActive_`) then committed on `done`, aligning with wlroots batched updates.

## FILE: `sources/input/fcitx5/src/frontend/waylandim/wlrappmonitor.h`
- **Purpose:** Declares WLR app monitor type.
- **Important symbols/config:** `globalConn_`, `toplevelConn_`, `windows_`; `appState_` member exists but is not used in shown implementation.
- **Dependencies:** `fcitx-wayland/core/display.h`, app monitor interface.
- **Integration role:** Header interface for wlroots monitor backend.
- **Risks:** Unused `appState_` may indicate dead state or incomplete refactor.
- **Study notes:** Compare with Plasma monitor: same outward contract, different keying/protocol event model.

