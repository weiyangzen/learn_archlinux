# Research: sources/desktop/plasma-workspace/shell/currentcontainmentactionsmodel.cpp

Source group: `group-013134-e83e085bf518`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/shell/CMakeLists.txt`
- Purpose: Defines how `plasmashell` and `plasmashell_osd` are built, linked, packaged, and installed.
- Important symbols/configuration: `USE_SCRIPTING=1`; generated headers `config-ktexteditor.h`, `config-plasma.h`; optional `KF6::UserFeedbackCore`; optional `HAVE_X11`; Wayland protocol codegen (`kde-screen-edge-v1.xml`, `plasma-shell.xml`); version-gated `PRIVATE_CODE` for Qt >= 6.8.
- Dependencies: Heavy KDE Frameworks (`KF6::*`), Plasma libs, Qt Quick/DBus/Wayland, LayerShellQt, Wayland client, optional XCB.
- Integration role: Central shell build graph; wires DBus adaptor, QML modules, service/desktop artifacts, tests, and subdirs.
- Risks: Many feature gates (`HAVE_X11`, Qt version, project version) can cause platform/version divergence; missing protocol files or optional targets break build variants.
- Study notes: Trace target composition from `plasma_shell_SRCS`, then verify generated artifacts (`org.kde.plasmashell.desktop`, systemd unit, DBus XML).

## `sources/desktop/plasma-workspace/shell/Messages.sh`
- Purpose: Extracts translatable strings into `plasmashell.pot`.
- Important symbols/configuration: `$XGETTEXT *.cpp *.h qml/*.qml -o $podir/plasmashell.pot`.
- Dependencies: gettext tooling and build i18n environment vars.
- Integration role: Localization pipeline input generation.
- Risks: Only scans top-level `*.cpp/*.h` and `qml/*.qml`; deeper paths are not included here.
- Study notes: Confirm upstream i18n tooling also handles nested QML/C++ in other dirs.

## `sources/desktop/plasma-workspace/shell/alternativeshelper.cpp`
- Purpose: Runtime helper to replace an applet with an alternative plugin.
- Important symbols/configuration: `appletProvides()`, `currentPlugin()`, `loadAlternative(plugin)`; preserves global shortcut; copies config via `KConfigGroup::copyTo`.
- Dependencies: Plasma applet/containment APIs, PlasmaQuick applet item mapping, KConfig.
- Integration role: Supports “show alternatives / switch widget implementation” UX.
- Risks: Replacement depends on valid containment and QQuickItems; destroy old applet unconditionally after create attempt.
- Study notes: Follow coordinate mapping (`mapToItem`) and config reload trigger (`configScheme()->configChanged()`).

## `sources/desktop/plasma-workspace/shell/alternativeshelper.h`
- Purpose: QML-exposed interface for applet alternative switching.
- Important symbols/configuration: `QML_ELEMENT`, `QML_UNCREATABLE`, properties `appletProvides/currentPlugin/applet`, invokable `loadAlternative`.
- Dependencies: `Plasma::Applet`, `QQuickItem`, QObject/QML metaobject.
- Integration role: Bridge from QML config UI to C++ applet replacement logic.
- Risks: Holds raw const applet pointer; lifetime assumptions come from parent/object graph.
- Study notes: Check where this type is registered/used in QML menus.

## `sources/desktop/plasma-workspace/shell/autohidescreenedge.cpp`
- Purpose: Platform-specific auto-hide edge activation backend for panels (Wayland/X11).
- Important symbols/configuration: `WaylandScreenEdgeManagerV1`, `WaylandAutoHideScreenEdgeV1`, `X11AutoHideScreenEdge`, factory `AutoHideScreenEdge::create`; gated by `HAVE_X11`.
- Dependencies: Wayland generated protocol wrappers (`qwayland-kde-screen-edge-v1.h`), QtWayland private window interface, KWindowSystem, XCB/X11.
- Integration role: Enables reveal/hide behavior for autohide and dodge panels.
- Risks: Wayland creation delayed until exposed surface; protocol unsupported warning path; X11 property atom failure disables behavior.
- Study notes: Review lifecycle on `QEvent::Expose/Hide` and edge recreation when panel location changes.

## `sources/desktop/plasma-workspace/shell/autohidescreenedge.h`
- Purpose: Abstract interface for panel edge activation.
- Important symbols/configuration: pure virtual `activate()/deactivate()`, static `create(view)`, protected `QPointer<PanelView>`.
- Dependencies: `Plasma::Types::Location` via panel usage, QObject.
- Integration role: Decouples `PanelView` from platform-specific edge implementation.
- Risks: Nullified `QPointer` requires careful checks in impls.
- Study notes: Map callers in `PanelView::setAutoHideEnabled`.

## `sources/desktop/plasma-workspace/shell/config-ktexteditor.h.cmake`
- Purpose: Build-time feature define template.
- Important symbols/configuration: `#cmakedefine01 HAVE_KTEXTEDITOR`.
- Dependencies: CMake configure step.
- Integration role: Allows conditional compilation when KTextEditor is available.
- Risks: Feature mismatch if CMake detection and code guards diverge.
- Study notes: Search usages of `HAVE_KTEXTEDITOR` in shell sources.

## `sources/desktop/plasma-workspace/shell/config-plasma.h.cmake`
- Purpose: Build-time feature define template for shell platform/features.
- Important symbols/configuration: `HAVE_X11`, `USE_SCRIPTING`.
- Dependencies: CMake configure step.
- Integration role: Central preprocessor switches for X11 paths and scripting enablement.
- Risks: `USE_SCRIPTING` is force-set in CMakeLists, so this toggling is currently one-way here.
- Study notes: Validate all X11-specific includes are guarded by `HAVE_X11`.

## `sources/desktop/plasma-workspace/shell/containmentconfigview.cpp`
- Purpose: Desktop containment configuration window logic, including wallpaper/plugin/action models.
- Important symbols/configuration: `ContainmentConfigView`, inner `WallpaperConfigModel`, `setCurrentWallpaper`, `applyWallpaper`, DBus listeners for package and wallpaper changes.
- Dependencies: PlasmaQuick ConfigView/ConfigModel, KPackage, KConfigPropertyMap, PluginLoader, DBus.
- Integration role: Drives desktop settings UI (wallpaper, containment actions, containment plugin type).
- Risks: Uses dynamic QObject property for wallpaper config object; potential stale pointers when containment/wallpaper object changes.
- Study notes: Focus on `syncWallpaperObjects()` and independent config map path for non-active wallpaper plugin.

## `sources/desktop/plasma-workspace/shell/containmentconfigview.h`
- Purpose: API surface for containment configuration view exposed to QML.
- Important symbols/configuration: Q_PROPERTY set for action/wallpaper/plugin models and config maps; invokable `applyWallpaper`.
- Dependencies: PlasmaQuick, QQmlPropertyMap, QAbstractItemModel.
- Integration role: Declares UI-facing contract consumed by containment configuration QML.
- Risks: Multiple raw pointers for lazily created models/maps; lifetime tied to QObject parenting.
- Study notes: Cross-check notify signals and when they are emitted in `.cpp`.

## `sources/desktop/plasma-workspace/shell/currentcontainmentactionsmodel.cpp`
- Purpose: Editable model of active containment action plugins (mouse/wheel triggers).
- Important symbols/configuration: roles (`ActionRole`, `PluginNameRole`, `HasConfigurationInterfaceRole`), CRUD methods (`append/update/remove/save`), dialog-based plugin config UI.
- Dependencies: Plasma containment actions/plugin loader, KConfig groups, Qt item model/dialog widgets.
- Integration role: Backs UI for assigning/ configuring contextual mouse actions on containments.
- Risks: Manual plugin object ownership/deletion; temporary config restore path typo/comment suggests fragile setup.
- Study notes: Inspect `save()` semantics for removed triggers and plugin config persistence.

## `sources/desktop/plasma-workspace/shell/currentcontainmentactionsmodel.h`
- Purpose: Model declaration for active containment actions.
- Important symbols/configuration: invokables for trigger string conversion and model mutation; `configurationChanged` signal.
- Dependencies: `QStandardItemModel`, KConfig.
- Integration role: QML-callable model used by containment config UI.
- Risks: Maintains both `m_tempConfig` and `m_tempConfigParent`; ensure intended usage (currently temp parent is used).
- Study notes: Verify trigger uniqueness policy via `isTriggerUsed`.

## `sources/desktop/plasma-workspace/shell/desktopview.cpp`
- Purpose: Main desktop window/view behavior per screen, including edit mode entry, wallpaper accent color, KRunner typing, and config dialogs.
- Important symbols/configuration: `DesktopView`, `usedInAccentColor`, `setAccentColorFromWallpaper` DBus call, `handleKRunnerTextInput`, preview-banner feature gated by version macros.
- Dependencies: PlasmaQuick ContainmentView, LayerShellQt/X11 APIs, KActivities, KWaylandExtras, DBus, KIO/KMessageBox (preview banner branch).
- Integration role: Core desktop surface host and interaction mediator with corona, containments, and shell services.
- Risks: Complex focus/key paths, many platform/version branches, async activation-token flow for Wayland KRunner.
- Study notes: Trace `slotContainmentChanged()` action wiring and `showConfigurationInterface()` replacement logic for containment changes.

## `sources/desktop/plasma-workspace/shell/desktopview.h`
- Purpose: Public interface/properties for desktop view window.
- Important symbols/configuration: properties for candidate containments, accent-color use, strict available rect, preview banner, and screen tracking.
- Dependencies: PlasmaQuick, `PanelView` include, Qt futures.
- Integration role: Defines QML/API contract used by desktop view UI layer.
- Risks: Conditional properties under version macros alter ABI/API surface between builds.
- Study notes: Match each property to emitter paths in `.cpp` for update correctness.

## `sources/desktop/plasma-workspace/shell/futureutil.h`
- Purpose: Tiny helper to synchronously wait for `QFuture`.
- Important symbols/configuration: `awaitFuture` loops `processEvents()` until finished.
- Dependencies: `QFuture`, `QCoreApplication`.
- Integration role: Utility for legacy sync points where async result is needed inline.
- Risks: Event-loop pumping can re-enter logic and hide latency bugs.
- Study notes: Search call sites; consider timeout/cancellation behavior externally.

## `sources/desktop/plasma-workspace/shell/main.cpp`
- Purpose: Entry point for `plasmashell`.
- Important symbols/configuration: GLIBC `setupMalloc()`, Wayland env var toggles, CLI options (`--replace`, `--no-respawn`, `--shell-plugin`), optional user feedback CLI, GL init failure fallback to software renderer.
- Dependencies: QApplication/QtQuick, KDE core services (`KCrash`, `KDBusService`, `KSignalHandler`, i18n).
- Integration role: Bootstraps `ShellCorona`, singleton DBus service ownership, runtime policy and crash/restart behavior.
- Risks: Env var sequencing around Wayland reconnect is subtle; GL fallback rewrites global config; signal handling must avoid repeated invocations.
- Study notes: Read startup path around `corona.setShell()` validity and `glInitializationFailed` branch.

## `sources/desktop/plasma-workspace/shell/org.kde.plasmashell.desktop.cmake`
- Purpose: Desktop entry template for launching/autostarting plasmashell.
- Important symbols/configuration: `Exec`, `X-DBUS-ServiceName=org.kde.plasmashell`, autostart phase, `OnlyShowIn=KDE`, Wayland and restricted DBus interface declarations.
- Dependencies: CMake configure substitution and install locations.
- Integration role: Session startup metadata and capability declaration.
- Risks: Hardcoded interface lists require sync with compositor/service capabilities.
- Study notes: Compare installed desktop entry in appdir vs autostartdir from CMakeLists.

## `sources/desktop/plasma-workspace/shell/osd.cpp`
- Purpose: OSD service implementation for brightness/volume/layout/connectivity/etc feedback.
- Important symbols/configuration: DBus object `/org/kde/osdService`; `showProgress`, `showText`, `hide`; mobile suppression via `KRuntimePlatform`; brightness multi-display aggregation by priority.
- Dependencies: PlasmaQuick `SharedQmlEngine`, DBus, timers, i18n, shared config.
- Integration role: Central visual + signal emitter for transient system feedback.
- Risks: QML root object/property contract is stringly-typed; if OSD QML changes properties, runtime failure paths only log warnings.
- Study notes: Review `init()` and animation compatibility fallback (`animateOpacity` optional property).

## `sources/desktop/plasma-workspace/shell/osd.h`
- Purpose: Public DBus/QObject interface for OSD events.
- Important symbols/configuration: `Q_CLASSINFO("D-Bus Interface", "org.kde.osdService")`; slots for various system signals; emitted `osdProgress/osdText`.
- Dependencies: KConfigGroup/KSharedConfig, PlasmaQuick shared engine forward decls.
- Integration role: API boundary consumed by other components via DBus/object calls.
- Risks: Overloaded `volumeChanged` slots can be ambiguous in some signal connections.
- Study notes: Verify registered object path/interface alignment with callers.

## `sources/desktop/plasma-workspace/shell/osdwindow.cpp`
- Purpose: Specialized Plasma window role for OSD surface behavior.
- Important symbols/configuration: Wayland role `role_onscreendisplay`, no focus/input flags, X11 OSD type on all desktops when applicable.
- Dependencies: PlasmaShellWaylandIntegration, optional KX11/KWindowSystem.
- Integration role: Backend window semantics for OSD QML module.
- Risks: Uses `config-X11.h`; build/include consistency with other files using `config-plasma.h` should be checked.
- Study notes: Confirm where `OsdWindow` is instantiated in OSD QML module.

## `sources/desktop/plasma-workspace/shell/osdwindow.h`
- Purpose: QML-exposed `PlasmaWindow` subclass for OSD.
- Important symbols/configuration: `QML_ELEMENT`, constructor only.
- Dependencies: PlasmaQuick window base and QML registration.
- Integration role: Enables QML module to instantiate a correctly configured OSD host window.
- Risks: Minimal class; behavior entirely constructor-driven.
- Study notes: Pair with `osdwindow.cpp` role flags.

## `sources/desktop/plasma-workspace/shell/panelconfigview.cpp`
- Purpose: Panel configuration popup and ruler window behavior, including placement, focus heuristics, and actions.
- Important symbols/configuration: `PanelConfigView`, `PanelRulerView`, `syncGeometry/syncPanelLocation`, `addPanelSpacer`, `addPanelMarginsSeparator`, focus-preservation logic.
- Dependencies: PlasmaQuick popup/window classes, LayerShellQt, X11 window hints, ShellCorona scripting, shared QML engine.
- Integration role: Interactive panel edit UI host synchronized with panel window/screen state.
- Risks: Complex focus/visibility rules may regress close behavior; scripting strings for widget insertion are brittle.
- Study notes: Follow screen sync timer and `focusVisibilityCheck()` cases for popups/dialogs/desktop.

## `sources/desktop/plasma-workspace/shell/panelconfigview.h`
- Purpose: Declarations for panel config popup and ruler overlay.
- Important symbols/configuration: properties `panelRulerView`, `geometry`; invokable `screenFromWindow`; slots for add-widget/spacer/separator.
- Dependencies: PlasmaQuick popups/windows, PanelView.
- Integration role: Declares UI control surface consumed from panel configuration QML.
- Risks: Several raw/non-const pointers to containment/panel require valid external lifetimes.
- Study notes: Inspect `friend class PanelRulerView` interactions.

## `sources/desktop/plasma-workspace/shell/panelshadows.cpp`
- Purpose: Manages themed drop shadows for panel windows with per-border control.
- Important symbols/configuration: singleton `PanelShadows::self()`, tile setup from SVG elements (`shadow-*`), `KWindowShadow` creation/padding from hints.
- Dependencies: KSvg theme assets, KWindowShadow, KWindowSystem (DPR handling on X11).
- Integration role: Visual polish service used by panels during geometry/theme changes.
- Risks: Rebuild/destroy cycles on theme repaint; missing SVG elements disables shadows entirely.
- Study notes: Examine `hasShadows()` and `updateShadow()` padding math with `extraPadding`.

## `sources/desktop/plasma-workspace/shell/panelshadows_p.h`
- Purpose: Public interface for the shadow manager singleton.
- Important symbols/configuration: `addWindow/removeWindow/setEnabledBorders/extraPadding`.
- Dependencies: KSvg types, QWindow.
- Integration role: API used by `PanelView` to keep panel shadows consistent.
- Risks: Private header (`_p`) but broadly included; API churn risk.
- Study notes: Track call sites in `PanelView::updateShadows/updateEnabledBorders`.

## `sources/desktop/plasma-workspace/shell/panelview.cpp`
- Purpose: Core panel window implementation (geometry, visibility modes, autohide, edit/config, effects, event remapping, screen integration).
- Important symbols/configuration: properties persisted via `panelConfig`; modes `VisibilityMode/OpacityMode/LengthMode`; Wayland layer-shell anchoring/exclusive zone; X11 strut logic; NVIDIA+X11 workaround (`unsupportedConfiguration`).
- Dependencies: PlasmaQuick containment view, ShellCorona, LayerShellQt, KWindowEffects/System, X11/NETWM, theme/shadow helpers, AutoHideScreenEdge.
- Integration role: Primary runtime behavior for all shell panels.
- Risks: Very high complexity with many state machines (focus, drag, autohide, edit mode, screen changes); platform divergence between Wayland/X11; manual synthetic input forwarding can be fragile.
- Study notes: Read in passes: `restore()/config`, geometry (`preferredSize/geometryByDistance`), visibility/autohide, then event handling.

## `sources/desktop/plasma-workspace/shell/panelview.h`
- Purpose: PanelView API/properties/enums for QML and C++ integration.
- Important symbols/configuration: rich Q_PROPERTY set (alignment/size/modes/floating/config rect/unsupported config), enums for visibility/opacity/length.
- Dependencies: PlasmaQuick, KSvg, KWindowEffects, Panel config classes.
- Integration role: Contract for panel UI logic and persistence-driven behavior.
- Risks: Large property surface increases signal consistency burden.
- Study notes: Map each setter to persistence path (`config()` vs `configDefaults()` vs parent group).

## `sources/desktop/plasma-workspace/shell/plasma-plasmashell.service.in`
- Purpose: systemd user unit template for plasmashell session service.
- Important symbols/configuration: `ExecStart ... --no-respawn`, `Restart=on-failure`, `Type=dbus`, `BusName=org.kde.plasmashell`, start-limit controls.
- Dependencies: systemd user session, CMake path substitution.
- Integration role: Service-level startup/restart policy in Plasma session.
- Risks: `--no-respawn` delegates restart to systemd; mismatch with in-app crash flags must stay intentional.
- Study notes: Compare with `main.cpp` `KCrash::AutoRestart` behavior and service management expectations.

## `sources/desktop/plasma-workspace/shell/screenpool.cpp`
- Purpose: Maintains stable logical screen ordering, filters fake/redundant outputs, reacts to hotplug and geometry/order changes.
- Important symbols/configuration: `ScreenPool`, `OutputOrderWatcher`, `m_availableScreens/m_redundantScreens/m_fakeScreens`, invariant checks in debug builds.
- Dependencies: QGuiApplication screens API, KWindowSystem, optional X11 display naming heuristics.
- Integration role: Canonical screen identity/order source for shell layout and containment assignment.
- Risks: Hotplug race conditions handled via complex sequencing; heuristic redundancy detection may misclassify unusual multi-monitor layouts.
- Study notes: Follow `handleOutputOrderChanged()` and `outputRedundantTo()` criteria; debug operator gives full internal state.

## `sources/desktop/plasma-workspace/shell/screenpool.h`
- Purpose: Declaration of screen ordering/tracking service.
- Important symbols/configuration: signals `screenRemoved`, `screenOrderChanged`; APIs `idForName`, `screenForId`, `primaryScreen`, `noRealOutputsConnected`.
- Dependencies: QObject, QScreen forward declarations.
- Integration role: Upstream API consumed by corona/config UIs to map containments to active screens.
- Risks: Header declares unused/private methods (`insertScreenMapping`, `firstAvailableId`, `reconsiderOutputs`) not present in shown implementation slice, suggesting legacy leftovers.
- Study notes: Reconcile declaration/definition set during deeper maintenance pass.

## `sources/desktop/plasma-workspace/shell/shellcontainmentconfig.cpp`
- Purpose: Models and engine for containment management UI (screen list + per-screen containment list, move/remove actions, previews).
- Important symbols/configuration: `ScreenPoolModel`, `ShellContainmentModel`, `ShellContainmentConfig::init`; timed reloads (200ms); activity filtering; fallback preview extraction from appletsrc wallpaper config.
- Dependencies: ShellCorona, ScreenPool, Plasma containments, KActivities, QQmlApplicationEngine/KLocalizedContext.
- Integration role: Powers UI for arranging/moving/removing desktops/panels across screens/activities.
- Risks: Frequent full `beginResetModel/endResetModel`; reliance on side effects/signals from destroy actions; fallback preview path assumes certain config layout.
- Study notes: Examine `moveContainementToScreen()` semantics difference for panel vs desktop.

## `sources/desktop/plasma-workspace/shell/shellcontainmentconfig.h`
- Purpose: Declarations for containment management models and engine.
- Important symbols/configuration: role enums for both models, invokables `remove`, `moveContainementToScreen`, `findContainment`.
- Dependencies: Qt model classes, Plasma containment/types.
- Integration role: Defines data contract consumed by containment management QML.
- Risks: Typo in method name `moveContainementToScreen` is API-sticky.
- Study notes: Ensure roles used in QML match exactly (`edgePosition`, `panelCountAt*`, `isDestroyed`).

