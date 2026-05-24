# Research: sources/desktop/qtbase/src/gui/platform/unix/qgenericunixeventdispatcher_p.h

Source group: `group-014386-86f95086714d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/gui/platform/unix/qdbuslistener.cpp`
- **Purpose:** Subscribes to DBus `SettingChanged` notifications and normalizes them into Qt-internal `(Provider, Setting, QVariant)` signals.
- **Important symbols/config:** `QDBusListener::init()`, `populateSignalMap()`, `loadJson()/saveJson()`, `onSettingChanged()`, env vars `QT_QPA_DBUS_SIGNALS` and `QT_QPA_DBUS_SIGNALS_SAVE`.
- **Dependencies:** `QDBusConnection` session bus, JSON APIs, `QDBusSettings::*` conversion helpers, `QMetaEnum` enum-string conversion.
- **Integration role:** Central adapter between raw desktop/portal DBus keys and higher-level theme components (`QGnomePortalInterface`, KDE theme listener).
- **Risks:** Silent non-reactivity if DBus unavailable; JSON schema/enum parse failures fall back to defaults; `Q_UNREACHABLE()` assumes known contrast/motion keys.
- **Study notes:** Mapping table is extensible via JSON override; conversion is done before emit so downstream code can treat values as typed Qt enums.

## `sources/desktop/qtbase/src/gui/platform/unix/qdbuslistener_p.h`
- **Purpose:** Private contract for DBus setting listener object and emitted normalized signal.
- **Important symbols/config:** `Provider`, `Setting` enums (`Q_ENUM`), `DBusKey`, `ChangeSignal`, `QFlatMap<DBusKey, ChangeSignal>`.
- **Dependencies:** `QObject` signal/slot system, `QDBusVariant`, Qt private `QFlatMap`.
- **Integration role:** Defines the typed interface consumed by GNOME/KDE theme internals.
- **Risks:** `DBusKey::operator<` compares `location + key` concatenation; ordering works but is non-obvious and could hide collision-style ordering edge cases.
- **Study notes:** Internal/private header warning is strong: ABI and fields are intentionally unstable across Qt versions.

## `sources/desktop/qtbase/src/gui/platform/unix/qdbussettings.cpp`
- **Purpose:** Converts raw portal/GNOME DBus values to Qt enums (`ColorScheme`, `ContrastPreference`, `MotionPreference`).
- **Important symbols/config:** `XdgSettings::convert*`, `GnomeSettings::convert*`, internal `ColorScheme` enum mapping.
- **Dependencies:** `QVariant`, Qt namespace enums.
- **Integration role:** Shared normalization layer used by DBus listener and portal query path.
- **Risks:** Type assumptions (uint/bool payloads); invalid variants default to `NoPreference`/`Unknown`.
- **Study notes:** Motion semantics differ between XDG (`1` = reduced) and GNOME key (`enable-animations`, `false` = reduced), handled explicitly.

## `sources/desktop/qtbase/src/gui/platform/unix/qdbussettings_p.h`
- **Purpose:** Declares DBus namespace/key constants and conversion function signatures for portal/GNOME settings.
- **Important symbols/config:** `XdgSettings::{AppearanceNamespace, ColorSchemeKey, ContrastKey, MotionKey}`, `GnomeSettings::{AllyNamespace, DesktopNamespace, ...}`.
- **Dependencies:** `QT_REQUIRE_CONFIG(dbus)`, Qt enum types.
- **Integration role:** Single source of truth for key strings shared across listener and portal-query components.
- **Risks:** String constant drift vs upstream portal schema would break mapping.
- **Study notes:** Encodes “preferred portal, GNOME fallback” strategy in API shape.

## `sources/desktop/qtbase/src/gui/platform/unix/qdesktopunixservices.cpp`
- **Purpose:** Unix desktop services backend for opening URLs/documents, portal calls, color picker, portal registration, and app badge updates.
- **Important symbols/config:** `detectDesktopEnvironment()`, `detectWebBrowser()`, `launch()`, portal helpers (`xdgDesktopPortalOpen*`), `runWithXdgActivationToken()`, `setApplicationBadge()`, env gates `QT_NO_XDG_DESKTOP_PORTAL`, `SNAP`, `/.flatpak-info`.
- **Dependencies:** `QProcess`/`system()`, DBus (`OpenURI`, `Email`, `Screenshot`, host portal registry), Wayland native interfaces, `QStandardPaths`.
- **Integration role:** Implements `QPlatformServices` behavior used by `QGuiApplication` for external actions and optional platform capabilities.
- **Risks:** External command execution path (`critical` security tag), launcher detection can fail, async DBus watchers/lifetimes must remain valid, sandbox-vs-nonsandbox split can change behavior.
- **Study notes:** On Wayland it opportunistically uses XDG activation tokens; in sandboxed environments it prioritizes portal APIs and only falls back when necessary.

## `sources/desktop/qtbase/src/gui/platform/unix/qdesktopunixservices_p.h`
- **Purpose:** Private class declaration for Unix platform services.
- **Important symbols/config:** Overrides `openUrl/openDocument/colorPicker/hasCapability`, stores launchers, DBus watcher pointers, `m_hasScreenshotPortalWithColorPicking`.
- **Dependencies:** `QPlatformServices`, optional DBus types.
- **Integration role:** Header backing platform plugin implementations/subclasses (e.g., platform-specific `portalWindowIdentifier` override).
- **Risks:** Capability depends on async probe timing; callers may see `false` early during startup.
- **Study notes:** Virtual hooks for DBus menu registration are no-op here and intended for backend-specific overrides.

## `sources/desktop/qtbase/src/gui/platform/unix/qeventdispatcher_glib.cpp`
- **Purpose:** GLib-backed QPA event dispatcher extension that pushes `QWindowSystemInterface` events through a custom `GSource`.
- **Important symbols/config:** `GUserEventSource`, `userEventSourcePrepare/Check/Dispatch`, `QPAEventDispatcherGlib::processEvents`.
- **Dependencies:** GLib main loop, `QEventDispatcherGlib`, `QWindowSystemInterface`.
- **Integration role:** Ensures Qt window-system events are dispatched inside GLib event-loop integration mode.
- **Risks:** Wake-up signaling correctness (`wakeUpCalled`) is critical; wrong source lifecycle can leak/crash.
- **Study notes:** Dispatch path always returns `true`, keeping source alive for recurring integration.

## `sources/desktop/qtbase/src/gui/platform/unix/qeventdispatcher_glib_p.h`
- **Purpose:** Private declarations for GLib QPA dispatcher and private state holder.
- **Important symbols/config:** `QPAEventDispatcherGlib`, `m_flags`, `QPAEventDispatcherGlibPrivate::userEventSource`.
- **Dependencies:** Qt Core GLib dispatcher private APIs.
- **Integration role:** Type boundary used by factory (`createUnixEventDispatcher`) when GLib is available.
- **Risks:** Private API coupling to Qt internals/GLib ABI.
- **Study notes:** `m_flags` is mutable state used by dispatch callback for window-system event filtering.

## `sources/desktop/qtbase/src/gui/platform/unix/qgenericunixeventdispatcher.cpp`
- **Purpose:** Chooses Unix event dispatcher implementation at runtime.
- **Important symbols/config:** `QtGenericUnixDispatcher::createUnixEventDispatcher()`, env var `QT_NO_GLIB`.
- **Dependencies:** `QEventDispatcherGlib::versionSupported()`, `QUnixEventDispatcherQPA`.
- **Integration role:** Entry-point factory used by higher layers to obtain proper Unix dispatcher.
- **Risks:** Behavior variability by environment/build flags can affect event-loop semantics.
- **Study notes:** Falls back cleanly to pure Unix dispatcher when GLib disabled/unavailable.

## `sources/desktop/qtbase/src/gui/platform/unix/qgenericunixeventdispatcher_p.h`
- **Purpose:** Private declaration for Unix dispatcher factory.
- **Important symbols/config:** exported function `createUnixEventDispatcher`.
- **Dependencies:** `QAbstractEventDispatcher`.
- **Integration role:** Lightweight header reused by platform integration code.
- **Risks:** Minimal; mostly linkage/API placement.
- **Study notes:** Also provides `using` alias for simpler call sites.

## `sources/desktop/qtbase/src/gui/platform/unix/qgenericunixtheme.cpp`
- **Purpose:** Baseline Unix theme implementation and theme-selection logic for desktop environments.
- **Important symbols/config:** `themeNames()`, `createUnixTheme()`, `themeHint()`, icon/cursor helpers, DBus menu/tray availability checks.
- **Dependencies:** `QPlatformTheme`, desktop environment from `QPlatformServices`, optional DBus/menu/tray/mimetype subsystems.
- **Integration role:** Default theme and dispatcher to specialized themes (`kde`, `gnome`, `gtk3` fallback chain).
- **Risks:** Desktop name parsing heuristics; static caching (DBus global menu availability, cursor env values) may not reflect runtime changes.
- **Study notes:** Theme order matters: for GTK-like desktops it prefers `gtk3`, then GNOME fallback, then generic.

## `sources/desktop/qtbase/src/gui/platform/unix/qgenericunixtheme_p.h`
- **Purpose:** Private declarations for generic Unix theme and private font state.
- **Important symbols/config:** `QGenericUnixThemePrivate::{systemFont,fixedFont}`, static defaults `Sans Serif`/`monospace`, helper APIs.
- **Dependencies:** `QPlatformTheme` private/public APIs.
- **Integration role:** Base class for GNOME/KDE theme subclasses.
- **Risks:** Internal API; font defaults may not match all locales/platform preferences.
- **Study notes:** Exposes protected static helpers used heavily by derived themes.

## `sources/desktop/qtbase/src/gui/platform/unix/qgnomeportalinterface.cpp`
- **Purpose:** GNOME portal settings client that caches and emits color-scheme/contrast/motion/theme changes.
- **Important symbols/config:** `querySettings()` (`ReadAll` call), `dbusSettingChanged()`, `update*()` cache+signal methods, `QDBusListener` subscription.
- **Dependencies:** DBus portal settings interface, `QDBusSettings` converters.
- **Integration role:** Runtime preference source for `QGnomeTheme` (reactive updates + initial async read).
- **Risks:** Async reply parsing of nested DBus map structures; ignores non-GNOME/GTK providers; stale state if portal unavailable.
- **Study notes:** Supports both XDG and GNOME fallback keys for contrast/motion.

## `sources/desktop/qtbase/src/gui/platform/unix/qgnomeportalinterface_p.h`
- **Purpose:** Private API for GNOME portal bridge object.
- **Important symbols/config:** getters with fallback values, signals for theme-related changes, cached optionals, DBus endpoint constants.
- **Dependencies:** `QDBusListener`, DBus-required build config.
- **Integration role:** Injected into GNOME theme private data as settings backend.
- **Risks:** `m_version` present but unused in this unit; potential future compatibility logic gap.
- **Study notes:** Uses `std::optional` caches to distinguish “unknown/not loaded” from concrete values.

## `sources/desktop/qtbase/src/gui/platform/unix/qgnometheme.cpp`
- **Purpose:** GNOME-specific `QPlatformTheme` implementation with portal-driven dynamic theme preferences.
- **Important symbols/config:** `QGnomeThemePrivate::colorScheme()`, `requestColorScheme()`, portal signal hookups (`updateColorScheme/HighContrast/ReducedMotion`), `themeHint()`.
- **Dependencies:** `QGnomePortalInterface`, `QWindowSystemInterface::handleThemeChange()`, optional DBus menu/tray.
- **Integration role:** Supplies GNOME defaults and runtime adaptation (color scheme, contrast, motion).
- **Risks:** Theme-name substring heuristic (`dark`/`light`) may misclassify edge names; font parsing relies on `gtkFontName()` format.
- **Study notes:** Requested color scheme overrides portal-driven one until reset to `Unknown`.

## `sources/desktop/qtbase/src/gui/platform/unix/qgnometheme_p.h`
- **Purpose:** Private declarations for GNOME theme and mutable private state.
- **Important symbols/config:** override surface (`themeHint`, `fileIcon`, `font`, color-scheme methods), `QGnomeThemePrivate` fields (`m_requestedColorScheme`, `m_gnomePortal`, `m_themeName`).
- **Dependencies:** Generic Unix theme base, optional DBus portal interface.
- **Integration role:** Contract for GNOME-specific behavior layered atop generic Unix theme.
- **Risks:** Raw pointer font ownership in private dtor must stay consistent.
- **Study notes:** Explicitly virtualizes portal-reactive update hooks for subclass customization.

## `sources/desktop/qtbase/src/gui/platform/unix/qkdetheme.cpp`
- **Purpose:** KDE/Plasma `QPlatformTheme` implementation reading `kdeglobals`, building palette/fonts/hints, and reacting to DBus setting change signals.
- **Important symbols/config:** `QKdeThemePrivate::refresh()`, `readKdeSetting()`, `readKdeSystemPalette()`, `updateColorScheme()`, `createKdeTheme()` env/path resolution.
- **Dependencies:** `QSettings`, `QStandardPaths`, DBus listener, Qt palette/font/theme APIs.
- **Integration role:** Primary KDE integration provider (styles, icon themes, click behavior, timings, palette, color scheme).
- **Risks:** Many heuristics/defaults when config missing; palette-based color-scheme inference can be wrong; frequent refresh on DBus changes can be expensive.
- **Study notes:** Supports both legacy KDE4 directory discovery and Plasma5+ XDG config paths.

## `sources/desktop/qtbase/src/gui/platform/unix/qkdetheme_p.h`
- **Purpose:** Private KDE theme class declaration.
- **Important symbols/config:** overrides for hints/palette/colorScheme/requestColorScheme/font, static `createKdeTheme()`.
- **Dependencies:** Generic Unix theme base.
- **Integration role:** Public private-header surface that platform integration uses to instantiate KDE theme.
- **Risks:** Private API stability caveat; behavior heavily delegated to `.cpp` private struct.
- **Study notes:** Keeps interface compact while implementation complexity sits in local private class.

## `sources/desktop/qtbase/src/gui/platform/unix/qtx11extras.cpp`
- **Purpose:** X11 utility facade (`QX11Info`) for DPI, root window, timestamps, startup ID, display/connection access, compositing status, and buffered native-event peeking.
- **Important symbols/config:** many `nativeResourceFor*`/`nativeResourceFunctionFor*` lookups; `findScreenForVirtualDesktop()`.
- **Dependencies:** QPA native interface contracts, XCB/X11 types, `QScreen`.
- **Integration role:** Compatibility bridge for X11-specific consumers without hard-linking to backend internals.
- **Risks:** Stringly-typed resource/function names; null checks mitigate but runtime feature gaps only surface as warnings.
- **Study notes:** `peekEventQueue` supports long-running operations by inspecting buffered XCB events without returning to main loop.

## `sources/desktop/qtbase/src/gui/platform/unix/qtx11extras_p.h`
- **Purpose:** Private declaration of `QX11Info` static API and peeker callback/options.
- **Important symbols/config:** `PeekOption`, `PeekerCallback`, X11/XCB accessors.
- **Dependencies:** `xcb/xcb.h`, forward `Display`.
- **Integration role:** Header-level contract for X11 helper consumers in Qt internals.
- **Risks:** X11-only semantics can be misused on non-`xcb` platforms (guarded by runtime checks).
- **Study notes:** Constructor is private to enforce static-API usage pattern.

## `sources/desktop/qtbase/src/gui/platform/unix/qunixeventdispatcher.cpp`
- **Purpose:** Non-GLib Unix dispatcher wrapper that additionally flushes Qt window-system events each cycle.
- **Important symbols/config:** `QUnixEventDispatcherQPA::processEvents()`.
- **Dependencies:** `QEventDispatcherUNIX`, `QWindowSystemInterface`.
- **Integration role:** Fallback/default event dispatcher when GLib path is not selected.
- **Risks:** If `sendWindowSystemEvents` is heavy, adds work to each processing pass.
- **Study notes:** Returns OR of base processing and window-system dispatch, preserving “did work” semantics.

## `sources/desktop/qtbase/src/gui/platform/unix/qunixeventdispatcher_qpa_p.h`
- **Purpose:** Private declaration of Unix QPA dispatcher class.
- **Important symbols/config:** override of `processEvents`.
- **Dependencies:** Qt Core Unix dispatcher private API.
- **Integration role:** Header used by dispatcher factory and platform internals.
- **Risks:** Minimal; private ABI exposure.
- **Study notes:** Simple adapter class with no extra state.

## `sources/desktop/qtbase/src/gui/platform/unix/qunixnativeinterface.cpp`
- **Purpose:** Registers Unix-platform native interfaces (GLX/EGL/X11/Wayland/evdev/etc.) and factory helpers for adopting native GL contexts.
- **Important symbols/config:** `QT_DEFINE_NATIVE_INTERFACE`, `QT_DEFINE_PRIVATE_NATIVE_INTERFACE`, `QGLXContext::fromNative`, `QEGLContext::fromNative`.
- **Dependencies:** Build-config feature flags (`xcb`, `egl`, `wayland`, etc.), platform integration call helpers.
- **Integration role:** Glue layer exposing backend-native handles/functions through Qt’s typed native-interface system.
- **Risks:** Compile-time feature fragmentation; wrong native handle pairing (e.g., EGL display/context mismatch) is caller risk.
- **Study notes:** Mostly registration/bridge code; logic-heavy parts are native context adoption entry points.

## `sources/desktop/qtbase/src/gui/platform/unix/qxkbcommon.cpp`
- **Purpose:** Key translation engine between xkbcommon keysyms/state and Qt key/modifier abstractions, including shortcut-resolution helpers.
- **Important symbols/config:** massive `KeyTbl`, `keysymToQtKey*`, `toKeysym()`, `possibleKeyCombinations()`, `lookupLatinKeysym()`, `verifyHasLatinLayout()`.
- **Dependencies:** xkbcommon, Qt key event APIs, platform input context reflection (`setXkbContext`).
- **Integration role:** Core keyboard mapping logic for Unix backends; critical for text input, shortcuts, and international layout behavior.
- **Risks:** Complex modifier/layout handling can create subtle shortcut mismatches; relies on keyboard layout quality from environment.
- **Study notes:** Includes explicit non-Latin layout fallback logic to keep Ctrl+Latin shortcuts functional where possible.

## `sources/desktop/qtbase/src/gui/platform/unix/qxkbcommon_3rdparty.cpp`
- **Purpose:** Carries adapted third-party keysym case-conversion logic from xkbcommon/Xlib lineage, with Qt Unicode case conversion substitutions.
- **Important symbols/config:** `QXkbCommon::xkbcommon_XConvertCase()`, helper `qt_UCSConvertCase()`.
- **Dependencies:** `QChar` case conversion, keysym constants.
- **Integration role:** Backend utility used by key mapping routines for stable upper/lower conversions.
- **Risks:** Legacy keysym switch-table maintenance burden; deviations from upstream behavior are intentional but must be tracked.
- **Study notes:** Explicitly documents local modifications and namespace-renaming to avoid symbol confusion with Xlib.

## `sources/desktop/qtbase/src/gui/platform/unix/qxkbcommon_p.h`
- **Purpose:** Private declaration of `QXkbCommon` utility APIs and xkb RAII wrappers.
- **Important symbols/config:** conversion methods, modifier/shortcut helpers, layout checks, `ScopedXKB*` unique_ptr typedefs.
- **Dependencies:** xkbcommon headers, Qt keymapper/input-context APIs.
- **Integration role:** Shared internal interface for Unix keyboard handling implementations.
- **Risks:** Private API; behavior contracts are implicit and tightly coupled to `.cpp` algorithms.
- **Study notes:** RAII deleters are important for leak-safe handling of xkb state/keymap/context objects.

