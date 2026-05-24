# Research: sources/desktop/plasma-desktop/kcms/mouse/kapplymousetheme.cpp

Source group: `group-011892-eeeb2d1cb7cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/desktop/plasma-desktop/kcms/mouse/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/kcms/mouse/CMakeLists.txt)
- **Purpose:** Build wiring for the mouse KCM plugin, optional X11 cursor helper binary, logging category install, and kcminit symlink install.
- **Important symbols/config:** `BUILD_KCM_MOUSE_X11`, `MISSING_DEPS`, `kcmutils_add_qml_kcm(kcm_mouse ...)`, conditional `kapplymousetheme`, post-build symlink `kcm_mouse_init.so`.
- **Dependencies:** KF6 (`I18n`, `KCMUtilsQuick`, `KIO*`, `WindowSystem`), Qt (`QuickWidgets`, `Gui`, `GuiPrivate`), optional X11/Xcursor/libinput-related checks.
- **Integration role:** Defines what gets compiled for X11 vs Wayland-capable builds and ensures `kcminit` loader entry is present for Plasma init.
- **Risks:** Relative symlink target can be fragile if install/plugin layout changes; X11 dependency gate is hard-fail; X11-only code paths can drift from non-X11 testing.
- **Study notes:** Compare with `backends/` CMake to see feature matrix and confirm `BUILD_KCM_MOUSE_KWIN_WAYLAND` propagation.

## FILE: [sources/desktop/plasma-desktop/kcms/mouse/Messages.sh](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/kcms/mouse/Messages.sh)
- **Purpose:** i18n extraction script for UI/XML resources and C++/QML strings.
- **Important symbols/config:** `$EXTRACTRC`, `$XGETTEXT`, output pot `kcmmouse.pot`.
- **Dependencies:** KDE translation tooling in build/l10n environment.
- **Integration role:** Feeds localization pipeline for this KCM domain.
- **Risks:** Backtick/`find` usage is shell-fragile with odd filenames; broad `find .` may pull unintended files.

## FILE: [sources/desktop/plasma-desktop/kcms/mouse/cursortheme.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/kcms/mouse/cursortheme.cpp)
- **Purpose:** Apply cursor theme and size to current X11 display/root window.
- **Important symbols/config:** `CursorTheme::applyCursorTheme`, `HAVE_XCURSOR`, `XcursorSetTheme`, `XcursorSetDefaultSize`, `XDefineCursor`.
- **Dependencies:** X11 display via `QX11Info`, optional Xcursor headers/libs.
- **Integration role:** Shared by KCM init path and standalone `kapplymousetheme`.
- **Risks:** Entire function is no-op when `HAVE_XCURSOR` is off; assumes valid X11 display/root and `"left_ptr"` availability.

## FILE: [sources/desktop/plasma-desktop/kcms/mouse/cursortheme.h](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/kcms/mouse/cursortheme.h)
- **Purpose:** Minimal API declaration for cursor theme application helper.
- **Important symbols/config:** `namespace CursorTheme`, `applyCursorTheme(const QString&, int)`.
- **Dependencies:** Qt `QString`.
- **Integration role:** Decouples cursor application logic from callers (`kcm.cpp`, `kapplymousetheme.cpp`).
- **Risks:** Single function API means caller-side validation responsibility stays external.

## FILE: [sources/desktop/plasma-desktop/kcms/mouse/inputbackend.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/kcms/mouse/inputbackend.cpp)
- **Purpose:** Runtime backend selection and QML type registration for platform-specific implementations.
- **Important symbols/config:** `InputBackend::create`, `BUILD_KCM_MOUSE_X11`, `BUILD_KCM_MOUSE_KWIN_WAYLAND`, `LIBINPUT_PROP_ACCEL` atom probe.
- **Dependencies:** `KWindowSystem`, X11/Xlib + libinput-properties (X11 path), backend classes in `backends/kwin_wl` and `backends/x11`.
- **Integration role:** Central factory used by KCM UI and module relevance logic.
- **Risks:** X11 path depends on a specific libinput atom probe; if probe fails, no fallback X11 backend is selected and module errors out.

## FILE: [sources/desktop/plasma-desktop/kcms/mouse/inputbackend.h](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/kcms/mouse/inputbackend.h)
- **Purpose:** Abstract backend contract exposed to QML and KCM logic.
- **Important symbols/config:** Q_PROPERTIES for `inputDevices`, `buttonMapping`, `buttonMappingCount`; virtual lifecycle methods `load/save/defaults/kcmInit`.
- **Dependencies:** `InputDevice`, Qt object/metaobject system, build-options header.
- **Integration role:** Stable interface bridging UI to backend-specific device/config handling.
- **Risks:** Default virtual stubs return inert values; missing overrides in concrete backends may fail silently.

## FILE: [sources/desktop/plasma-desktop/kcms/mouse/inputdevice.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/kcms/mouse/inputdevice.cpp)
- **Purpose:** Translation unit for moc generation of abstract `InputDevice`.
- **Important symbols/config:** Includes `moc_inputdevice.cpp`; no runtime logic.
- **Dependencies:** Qt moc build pipeline.
- **Integration role:** Ensures QObject/Q_PROPERTY metadata exists even with pure-virtual interface.
- **Risks:** None functional; mainly build-structure artifact.

## FILE: [sources/desktop/plasma-desktop/kcms/mouse/inputdevice.h](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/kcms/mouse/inputdevice.h)
- **Purpose:** Abstract per-device capability/state interface for mouse/pointer settings.
- **Important symbols/config:** Extensive Q_PROPERTY set (enable/handedness/middle-emulation/acceleration/scrolling); pure virtual getters/setters; change signals.
- **Dependencies:** Qt core/metaobject, backend implementations to fulfill contract.
- **Integration role:** Uniform device model consumed by QML regardless of X11/Wayland backend.
- **Risks:** Large interface surface raises implementation consistency risk across backends; `scrollFactor` noted as Wayland-unique but mandatory in interface.

## FILE: [sources/desktop/plasma-desktop/kcms/mouse/kapplymousetheme.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/kcms/mouse/kapplymousetheme.cpp)
- **Purpose:** Small X11-only executable to apply cursor theme at session startup.
- **Important symbols/config:** `main(argc==3)`, `KWindowSystem::isPlatformX11()`, `CursorTheme::applyCursorTheme(theme, size.toInt())`.
- **Dependencies:** Qt GUI app bootstrap, KWindowSystem, shared cursor helper.
- **Integration role:** Called by `startplasma-x11` per CMake comment; separate from KCM UI lifecycle.
- **Risks:** Minimal arg validation (`toInt()` unchecked), and duplicated “keep in sync with `kcm.cpp`” logic can diverge.

## FILE: [sources/desktop/plasma-desktop/kcms/mouse/kcm.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/kcms/mouse/kcm.cpp)
- **Purpose:** Main KCM plugin implementation: plugin factory, `kcminit`, backend hookup, load/save/defaults, and user-facing status messaging.
- **Important symbols/config:** `K_PLUGIN_FACTORY_WITH_JSON`, exported `kcminit()`, QML registrations for `Message`, `KCMMouse`, `InputBackend`, `InputDevice`; device hotplug slots.
- **Dependencies:** KF6 config/i18n/window system, backend factory, cursor helper, Qt QML stack.
- **Integration role:** Orchestrates backend state into System Settings UI and startup initialization behavior.
- **Risks:** Backend creation failure disables module; cursor application code duplicated with `kapplymousetheme`; save flow reloads immediately (can mask root cause with secondary load errors).

## FILE: [sources/desktop/plasma-desktop/kcms/mouse/kcm.h](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/kcms/mouse/kcm.h)
- **Purpose:** Public class/metadata definitions for KCM module and UI message model.
- **Important symbols/config:** `MessageType` enum namespace, `Message` Q_GADGET value type, `KCMMouse` properties (`saveLoadMessage`, `hotplugMessage`, `inputBackend`, `currentDeviceIndex`).
- **Dependencies:** `KQuickManagedConfigModule`, Qt metaobject system, `std::unique_ptr`.
- **Integration role:** Declares interface consumed by QML and System Settings KCM loader.
- **Risks:** State validity hinges on backend lifetime and signal discipline; no explicit copy/move policy for `Message` beyond equality.

## FILE: [sources/desktop/plasma-desktop/kcms/mouse/kcm_mouse.json](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/kcms/mouse/kcm_mouse.json)
- **Purpose:** Plugin metadata: identity, descriptions/translations, search keywords, category placement, and module behavior flags.
- **Important symbols/config:** `X-KDE-Init-Phase: 0`, `X-KDE-System-Settings-Parent-Category: pointing-devices`, `X-KDE-System-Settings-Uses-ModuleData: true`.
- **Dependencies:** KDE plugin metadata parser/System Settings catalog.
- **Integration role:** Controls discoverability, localization, and KCM placement in settings hierarchy.
- **Risks:** Very large keyword/localization surface is maintenance-heavy; metadata drift can break search relevance or categorization.

## FILE: [sources/desktop/plasma-desktop/kcms/mouse/mousemoduledata.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/kcms/mouse/mousemoduledata.cpp)
- **Purpose:** Module relevance gate: marks KCM relevant only when at least one pointer device exists.
- **Important symbols/config:** `MouseModuleData` ctor creates backend; `updateRelevance()` uses `deviceCount() > 0`; connected to `inputDevicesChanged`.
- **Dependencies:** `KCModuleData`, backend factory/signals.
- **Integration role:** Supports System Settings filtering/visibility decisions (`Uses-ModuleData` flag in JSON).
- **Risks:** If backend creation fails, relevance update path is skipped; behavior then depends on `KCModuleData` default relevance semantics (not shown here).

## FILE: [sources/desktop/plasma-desktop/kcms/mouse/mousemoduledata.h](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/kcms/mouse/mousemoduledata.h)
- **Purpose:** Declaration of module-data relevance helper class.
- **Important symbols/config:** `class MouseModuleData : public KCModuleData`, private `updateRelevance()`, `std::unique_ptr<InputBackend> m_backend`.
- **Dependencies:** `KCModuleData`, forward-declared `InputBackend`.
- **Integration role:** Ties runtime device availability to KCM visibility policy.
- **Risks:** Lifetime and nullability of `m_backend` must be respected by all future method additions.

