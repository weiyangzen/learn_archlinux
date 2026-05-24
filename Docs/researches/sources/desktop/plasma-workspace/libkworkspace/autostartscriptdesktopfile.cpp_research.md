# Research: sources/desktop/plasma-workspace/libkworkspace/autostartscriptdesktopfile.cpp

Source group: `group-012654-c65d3d090971`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/libkworkspace/CMakeLists.txt`
- **Purpose:** Builds and installs `libkworkspace` (`kworkspace6`) and its exported CMake package metadata.
- **Important symbols/config:** `kworkspace_LIB_SRCS`; `TRANSLATION_DOMAIN=libkworkspace`; `HAVE_X11`; Qt DBus interface generation (`qt_add_dbus_interface`); Wayland protocol codegen (`qt6_generate_wayland_protocol_client_sources` with Qt 6.8 `PRIVATE_CODE` toggle).
- **Dependencies:** Qt Core/DBus/WaylandClient, KF6 CoreAddons/I18n/WindowSystem/ConfigCore/Service/Package, Plasma::Plasma, optional X11/XCB RANDR/Xau.
- **Integration role:** Central wiring point connecting hand-written sources, generated DBus stubs, generated Wayland client code, exported headers, and install/export targets (`PW::KWorkspace`).
- **Risks:** Build/runtime feature skew if `HAVE_X11` or protocol generation assumptions mismatch platform; DBus XML path changes break generated interfaces; ABI/export mistakes affect downstream consumers.
- **Study notes:** This file defines most module boundaries and external contracts (headers installed + CMake config).

## `sources/desktop/plasma-workspace/libkworkspace/LibKWorkspaceConfig.cmake.in`
- **Purpose:** Installed package config entry for consumers.
- **Important symbols/config:** `@PACKAGE_INIT@`, `find_dependency(Qt6Core "@QT_MIN_VERSION@")`, includes `LibKWorkspaceLibraryTargets.cmake`.
- **Dependencies:** CMake package config helpers + Qt6Core.
- **Integration role:** Enables `find_package(LibKWorkspace)` style consumption.
- **Risks:** Minimal dependency declaration here may rely on transitive target metadata; version drift can break downstream resolution.
- **Study notes:** Real linkage requirements are mostly in exported targets, not this small wrapper.

## `sources/desktop/plasma-workspace/libkworkspace/Messages.sh`
- **Purpose:** Extracts translatable strings from `.cpp` files to `libkworkspace.pot`.
- **Important symbols/config:** `$XGETTEXT *.cpp -o $podir/libkworkspace.pot`.
- **Dependencies:** gettext tooling in KDE translation pipeline.
- **Integration role:** i18n extraction hook used by localization workflow.
- **Risks:** Only scans `*.cpp` in this dir; strings in other file types/dirs are excluded unless handled elsewhere.
- **Study notes:** Keep in sync with source layout if files move.

## `sources/desktop/plasma-workspace/libkworkspace/autostartscriptdesktopfile.cpp`
- **Purpose:** Utility for creating and identifying KDE autostart-script `.desktop` entries.
- **Important symbols/config:** key `X-KDE-AutostartScript`; `autostartLocation()` points to `$XDG_CONFIG_HOME/autostart`; constructor writes desktop fields.
- **Dependencies:** `KDesktopFile`, `KConfigGroup`, `QStandardPaths`.
- **Integration role:** Encapsulates KDE-specific marker semantics for autostart script entries.
- **Risks:** No explicit validation of `execPath`/name/icon; assumes writable config location.
- **Study notes:** `isAutostartScript()` is pure marker check, not script safety check.

## `sources/desktop/plasma-workspace/libkworkspace/autostartscriptdesktopfile.h`
- **Purpose:** Public API declaration for autostart-script desktop file helper.
- **Important symbols/config:** exported class `AutostartScriptDesktopFile`; static `isAutostartScript`; static `autostartLocation`.
- **Dependencies:** `KDesktopFile`, Qt core types.
- **Integration role:** Consumer-facing wrapper around desktop-file conventions.
- **Risks:** Inherits full `KDesktopFile` behavior, so callers may assume stronger invariants than provided.
- **Study notes:** API surface is intentionally small and convention-driven.

## `sources/desktop/plasma-workspace/libkworkspace/config-libkworkspace.h.cmake`
- **Purpose:** Generated compile-time feature flag header.
- **Important symbols/config:** `HAVE_X11`.
- **Dependencies:** CMake configure step.
- **Integration role:** Gates X11-specific code paths at compile time.
- **Risks:** Misdetected X11 availability leads to compile/link/runtime mismatch.
- **Study notes:** Used heavily in files with dual Wayland/X11 logic.

## `sources/desktop/plasma-workspace/libkworkspace/defaultservice.cpp`
- **Purpose:** Resolve default browser service with modern then legacy fallback.
- **Important symbols/config:** `DefaultService::browser()`, `legacyBrowserExec()`, legacy config key `General/BrowserApplication`.
- **Dependencies:** `KApplicationTrader`, `KService`, `KSharedConfig`.
- **Integration role:** Compatibility bridge from MIME/scheme preference to old KDE config.
- **Risks:** Legacy value parsing (`!` prefix stripping) may still return non-service exec; fallback may be invalid.
- **Study notes:** Priority order: `x-scheme-handler/http` → `text/html` → legacy storage id.

## `sources/desktop/plasma-workspace/libkworkspace/defaultservice.h`
- **Purpose:** Exposes default browser lookup API.
- **Important symbols/config:** namespace `DefaultService`; exported `browser()` and `legacyBrowserExec()`.
- **Dependencies:** `KService`.
- **Integration role:** Shared helper for components needing browser resolution.
- **Risks:** `browser()` may return invalid pointer; callers must check.
- **Study notes:** Header documents legacy method as fallback-only.

## `sources/desktop/plasma-workspace/libkworkspace/defaultwallpaper.cpp`
- **Purpose:** Resolve default wallpaper package from Look-and-Feel/theme fallbacks.
- **Important symbols/config:** `LookAndFeelPackage` from `kdeglobals` `[KDE]`; reads LNF `defaults` `[Wallpaper]/Image`; fallback to Plasma theme default then `wallpapers/Next`.
- **Dependencies:** `KPackage::PackageLoader`, `KSharedConfig`, `Plasma::Theme`, `QStandardPaths`.
- **Integration role:** Central default wallpaper selection strategy.
- **Risks:** Missing/invalid package paths can cascade; final fallback assumes `Next` exists.
- **Study notes:** Robust layered fallback pattern; good target when debugging “no default wallpaper” issues.

## `sources/desktop/plasma-workspace/libkworkspace/defaultwallpaper.h`
- **Purpose:** Public API declaration for default wallpaper package lookup.
- **Important symbols/config:** `DefaultWallpaper::defaultWallpaperPackage()`.
- **Dependencies:** `KPackage::Package`.
- **Integration role:** Used by UI/session setup code needing initial wallpaper asset.
- **Risks:** Returned package validity still needs consumer checks in edge cases.
- **Study notes:** API returns package object, not concrete image path.

## `sources/desktop/plasma-workspace/libkworkspace/kdisplaymanager.cpp`
- **Purpose:** Cross-display-manager/session-control backend for shutdown, session switching, VT handling, and local session enumeration.
- **Important symbols/config:** DM mode detection (`NewKDM`, `OldKDM`, `NewGDM`, `OldGDM`, `LightDM`, `NoDM`); DBus wrappers for systemd/ConsoleKit/DMs; `SessEnt`; protocol commands via socket for legacy KDM/GDM.
- **Dependencies:** Qt DBus, systemd-login1 DBus, ConsoleKit DBus, X11/Xauth (optional), POSIX sockets/files, `KUser`, i18n.
- **Integration role:** Legacy-compatible low-level control layer used by workspace/session UX to perform system/session transitions.
- **Risks:** Complex multi-backend branching; many environment-variable heuristics; legacy protocols; possible stale assumptions (systemd properties like `CanMultiSession` already handled with fallback).
- **Study notes:** Key hotspots are `getCurrentSeat`, `localSessions`, `switchVT`, and shutdown mapping logic to systemd semantics.

## `sources/desktop/plasma-workspace/libkworkspace/kdisplaymanager.h`
- **Purpose:** Public interface for display/session manager interactions.
- **Important symbols/config:** `SessEnt`, `SessList`, `KDisplayManager` methods (`canShutdown`, `shutdown`, `localSessions`, `switchVT`, etc.).
- **Dependencies:** `kworkspace.h` enums for shutdown types/modes.
- **Integration role:** API contract for callers needing DM/session operations.
- **Risks:** API exposes operations with backend-dependent behavior and partial availability.
- **Study notes:** `sess2Str/sess2Str2` provides consistent user-facing formatting.

## `sources/desktop/plasma-workspace/libkworkspace/kworkspace.cpp`
- **Purpose:** Currently empty translation unit.
- **Important symbols/config:** None in this file.
- **Dependencies:** None directly.
- **Integration role:** Placeholder; may exist for build/layout/ABI continuity.
- **Risks:** If expected symbols (e.g., from `kworkspace.h`) are implemented elsewhere, absence here can confuse code readers.
- **Study notes:** Check other modules for `KWorkSpace::isShuttingDown` / `propagateSessionManager` implementations.

## `sources/desktop/plasma-workspace/libkworkspace/kworkspace.h`
- **Purpose:** Core namespace enums and declarations for shutdown/session-manager helpers.
- **Important symbols/config:** `ShutdownConfirm`, `ShutdownType`, `ShutdownMode`; exported `isShuttingDown()`, `propagateSessionManager()`.
- **Dependencies:** Export macros only.
- **Integration role:** Shared semantic types used by session/display management APIs.
- **Risks:** Legacy enum members (`ShutdownTypeLogout`) retained for compatibility; behavior may be partially deprecated.
- **Study notes:** Good canonical source for shutdown mode/type meaning across module.

## `sources/desktop/plasma-workspace/libkworkspace/login1_manager_interface.cpp`
- **Purpose:** Overrides generated DBus proxy behavior to transparently target login1 or ConsoleKit manager.
- **Important symbols/config:** cached `LogindProvider` mode detection; `LogindSessionBackend::exists()`; constructor rewrites service/path/interface at runtime.
- **Dependencies:** Qt DBus connection interface, `sessionmanagementbackend.h`.
- **Integration role:** Compatibility shim so higher-level backend can treat logind/CK2 uniformly.
- **Risks:** Static mode cache may miss service changes during process lifetime.
- **Study notes:** Header remains generated API; cpp swaps endpoint only.

## `sources/desktop/plasma-workspace/libkworkspace/login1_manager_interface.h`
- **Purpose:** Generated proxy class for `org.freedesktop.login1.Manager` API.
- **Important symbols/config:** extensive properties, methods (`CanPowerOff`, `PowerOff`, `Suspend*`, `List*`, etc.), signals (`PrepareForSleep`, etc.).
- **Dependencies:** Qt DBus + custom types from `loginddbustypes.h`.
- **Integration role:** Typed async DBus binding consumed by session backend.
- **Risks:** Generated surface is large; only subset is actively used, so drift with backend expectations is possible.
- **Study notes:** `staticInterfaceName()` stays login1 literal even when cpp redirects to ConsoleKit.

## `sources/desktop/plasma-workspace/libkworkspace/loginddbustypes.h`
- **Purpose:** DBus marshalling types for login/session/user/inhibitor structures.
- **Important symbols/config:** `SessionInfo`, `UserInfo`, `NamedSeatPath`, `NamedUserPath`, `Inhibitor` + QList typedefs and stream operators.
- **Dependencies:** Qt DBus argument/object path types.
- **Integration role:** Enables strongly typed `QDBusPendingReply<T>` in generated proxy methods.
- **Risks:** Marshalling order must exactly match DBus signatures; subtle breakage if upstream signature changes.
- **Study notes:** Pure data-transport header; no runtime logic.

## `sources/desktop/plasma-workspace/libkworkspace/outputorderwatcher.cpp`
- **Purpose:** Tracks monitor/output ordering across Wayland and X11, with fallback ordering when protocol data unavailable.
- **Important symbols/config:** `OutputOrderWatcher::instance`; X11 backend using XRandR `_KDE_SCREEN_INDEX`; Wayland backend using `kde_output_order_v1`; fallback sort prioritizing primary screen then name.
- **Dependencies:** Qt GUI/event filter/timer, KWindowSystem platform checks, QtWayland client extension, optional X11/XCB RANDR.
- **Integration role:** Supplies ordered output list for components depending on stable screen ordering.
- **Risks:** Race/timing complexity between backend events and `QScreen` creation/removal; fallback may differ from intended compositor order.
- **Study notes:** `useFallback()` is critical resilience path; watch handling of disconnected last screen edge case.

## `sources/desktop/plasma-workspace/libkworkspace/outputorderwatcher.h`
- **Purpose:** Public watcher API for output-order changes.
- **Important symbols/config:** factory `instance()`, `outputOrder()`, signal `outputOrderChanged`, virtual `refresh()`, fallback hook.
- **Dependencies:** QObject/Qt signals.
- **Integration role:** Backend-agnostic contract consumed by UI/layout subsystems.
- **Risks:** Comment notes temporary dead entries after screen removal; consumers must tolerate transient inconsistency.
- **Study notes:** Header documents backend guarantees and caveats clearly.

## `sources/desktop/plasma-workspace/libkworkspace/sessionmanagement.cpp`
- **Purpose:** Public high-level session action API with authorization checks, prompt routing, and backend delegation.
- **Important symbols/config:** `SessionManagement` methods (`requestShutdown/Reboot/Logout`, suspend family, lock, switchUser, saveSession); `ConfirmationMode`; GUI test env var `PLASMA_SESSION_GUI_TEST`; `lockQuitUntilFinished` DBus delivery guard.
- **Dependencies:** `SessionBackend`, generated DBus interfaces (`LogoutPrompt`, `Shutdown`, `ScreenSaver`), KAuthorized, KConfigWatcher.
- **Integration role:** User-facing façade mediating policy/UI prompts and low-level backend actions.
- **Risks:** Async DBus sequencing in `switchUser` (lock then greeter) can fail partially; behavior depends on env/config and service availability.
- **Study notes:** Separation of “request*” (prompt-or-action) vs backend direct operations is intentional architecture.

## `sources/desktop/plasma-workspace/libkworkspace/sessionmanagement.h`
- **Purpose:** Exported QObject API for session capabilities and actions.
- **Important symbols/config:** properties for capabilities/state; enums `State` and `ConfirmationMode`; action slots and change signals.
- **Dependencies:** QObject/metaobject system.
- **Integration role:** Primary interface for QML/Qt clients observing session capability state and triggering actions.
- **Risks:** Property availability depends on backend readiness; consumers should react to `stateChanged`.
- **Study notes:** Contains reserved `void *d` for ABI growth planning.

## `sources/desktop/plasma-workspace/libkworkspace/sessionmanagementbackend.cpp`
- **Purpose:** Implements backend selection and concrete backends (`LogindSessionBackend`, `Dummy`, `Test`).
- **Important symbols/config:** singleton `SessionBackend::self()` with mutex; backend choice based on `PLASMA_SESSION_GUI_TEST` and login1/CK availability; logind capability probing via async `Can*` calls.
- **Dependencies:** Qt DBus async calls/watchers, `login1_manager_interface`, `KConfigWatcher`.
- **Integration role:** System-action execution layer beneath `SessionManagement`.
- **Risks:** Pending-job bookkeeping bug risk (`m_pendingJobs` initialized to 5 but 6 probes scheduled); capability flags are coarse mapping of logind response strings.
- **Study notes:** Direct actions (`PowerOff`, `Suspend`, etc.) are synchronous waits to avoid caller exit race.

## `sources/desktop/plasma-workspace/libkworkspace/sessionmanagementbackend.h`
- **Purpose:** Declares internal-ish backend abstraction and concrete backend classes.
- **Important symbols/config:** abstract `SessionBackend` contract; `LogindSessionBackend`, `DummySessionBackend`, `TestSessionBackend`.
- **Dependencies:** `sessionmanagement.h`, `KConfigWatcher`, QObject.
- **Integration role:** Encapsulates privileged/system-level operations and capability introspection.
- **Risks:** Header comments indicate semi-internal use; external use may rely on unstable behavior despite exported symbols.
- **Study notes:** Clean separation of capability queries and action methods makes backend substitution straightforward.

