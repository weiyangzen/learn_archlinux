# Research: sources/desktop/plasma-workspace/applets/mediacontroller/ExpandedRepresentation.qml

Source group: `group-012454-6e63017976b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/applets/mediacontroller/AlbumArtStackView.qml`
- **Purpose:** Reusable album-art view with transition logic, fallback UI, and loading/placeholder states for both compact and expanded media controller UIs.
- **Important symbols/configuration:** `loadAlbumArt()`, `pendingImage`, `hasImage`, `animating`, internal `StackView` (`replaceEnter`, `replaceExit`, `popExit`), `geometryChangeTimer`, `inCompactRepresentation` (crop vs fit mode), `Loader.active` condition for busy/fallback/placeholder components.
- **Dependencies:** QtQuick/Controls, `Kirigami.Units` timing/sizing, `PlasmaExtras.PlaceholderMessage`, `PC3.BusyIndicator`, `Mpris.PlaybackStatus`, parent `root` properties (`albumArt`, `track`, `expanded`, `iconName`).
- **Integration role:** Central visual primitive consumed by both compact and expanded representations; also exposes `albumArt` alias for shader-based blurred background in expanded mode.
- **Risks:** Several race/lifecycle workarounds indicate fragile timing paths (`pendingImage` deleteLater race, hidden loader engine-null crash guard, StackView transitions when invisible). Frequent size-based reloads may be expensive on rapid geometry changes.
- **Study notes:** Good example of defensive QML around async image loading and StackView lifecycle; review linked bug comments (`QTBUG-140018`, `QTBUG-119904`) before refactors.

## `sources/desktop/plasma-workspace/applets/mediacontroller/CMakeLists.txt`
- **Purpose:** Builds the `org.kde.plasma.mediacontroller` plasmoid with QML and C++ sources.
- **Important symbols/configuration:** `if (Qt6_VERSION VERSION_LESS "6.9.2") set(QML_ARGS NO_CACHEGEN)` workaround; `plasma_add_applet(... GENERATE_APPLET_CLASS ...)`.
- **Dependencies:** KDE Plasma CMake tooling/macros; Qt6 version check.
- **Integration role:** Declares packaging/build composition and conditionally disables qmlcachegen for affected Qt versions.
- **Risks:** Version-gated workaround can become stale; if Qt behavior changes, cachegen toggle may hide build/runtime regressions.
- **Study notes:** Keep this in sync with upstream Qt bug status to remove workaround when safe.

## `sources/desktop/plasma-workspace/applets/mediacontroller/CompactRepresentation.qml`
- **Purpose:** Compact plasmoid UI (tray/panel/desktop/icon-only) showing icon or album art + track metadata.
- **Important symbols/configuration:** `LayoutType` enum and `layoutForm` computation, dynamic `Layout.*` sizing, `MouseArea` input mappings (middle click play/pause, back/forward prev/next, wheel volume), `sourceComponent: icon vs playerRow`.
- **Dependencies:** `Plasmoid.formFactor/location`, `mpris2Model.currentPlayer.changeVolume`, `root` actions/state, `AlbumArtStackView`.
- **Integration role:** Primary collapsed representation, optimized for varied host geometries and interaction patterns.
- **Risks:** Layout heuristics depend on parent sizing/object type (`item instanceof GridLayout`, `parent.objectName`), which can be brittle across host/container changes. Wheel accumulation logic assumes standard 120-step deltas.
- **Study notes:** The visibility thresholds for labels are tuned for CJK and vertical modes; changes here should be tested across panel orientations and DPI.

## `sources/desktop/plasma-workspace/applets/mediacontroller/ExpandedRepresentation.qml`
- **Purpose:** Full popup UI with album art, blurred background, seek/time controls, playback controls, player switcher, touch/keyboard shortcuts, and playback-rate menu.
- **Important symbols/configuration:** `position/length/canSeek/rate` bindings, `disablePositionUpdate` guard, `queuedPositionUpdate` timer, `seekSlider` + tooltip logic, `MultiPointTouchArea` (horizontal seek, vertical volume), `playerSelector` tab header, shuffle/repeat/playback actions.
- **Dependencies:** QtQuick Layouts, GraphicalEffects (`HueSaturation`, `FastBlur`), KDE Plasma/Kirigami components, `KCoreAddons.Format`, MPRIS model/player API.
- **Integration role:** Main interactive control surface when plasmoid is expanded; orchestrates model updates and user input across mouse/touch/keyboard.
- **Risks:** High complexity and many async/event paths (timers, key handling, touch gestures, slider updates) increase regression risk. Potential logic issue: `speeds.filter(...)` result is not reassigned, so playback-rate menu may not actually honor min/max bounds.
- **Study notes:** Good candidate for focused behavioral tests around seeking/rate menu/player switching; software-rendering branch and shader branch should both be validated.

## `sources/desktop/plasma-workspace/applets/mediacontroller/Messages.sh`
- **Purpose:** Extract translatable strings into POT for this applet.
- **Important symbols/configuration:** `$XGETTEXT` over `*.js`, `*.qml`, `*.cpp`; output `plasma_applet_org.kde.plasma.mediacontroller.pot`.
- **Dependencies:** KDE i18n tooling environment (`XGETTEXT`, `podir`).
- **Integration role:** Localization pipeline hook used during translation updates.
- **Risks:** Simple `find` expression can miss files if extensions/layout change; relies on environment variables being set by build tooling.
- **Study notes:** Keep script aligned with any language/source additions.

## `sources/desktop/plasma-workspace/applets/mediacontroller/globalconfig.cpp`
- **Purpose:** C++ bridge object exposing global volume step config to QML.
- **Important symbols/configuration:** `KConfigWatcher` on config `plasmaparc`, reads `General/VolumeStep` default `5`, emits `volumeStepChanged`.
- **Dependencies:** `KConfigWatcher`, `KSharedConfig`, QObject signal/slot.
- **Integration role:** Feeds `main.qml`’s `volumePercentStep`, used for compact-view wheel volume changes.
- **Risks:** No explicit clamping/validation of `VolumeStep`; abnormal config values propagate directly to UI behavior.
- **Study notes:** Lightweight and reactive; if step constraints are desired, add bounds checking here for single-point enforcement.

## `sources/desktop/plasma-workspace/applets/mediacontroller/globalconfig.h`
- **Purpose:** Header for QML-exposed `GlobalConfig` class.
- **Important symbols/configuration:** `QML_ELEMENT`, `Q_PROPERTY(int volumeStep READ volumeStep NOTIFY volumeStepChanged)`, private slot `configChanged()`.
- **Dependencies:** Qt meta-object system, Qt QML registration, KDE config classes.
- **Integration role:** Declares API consumed in QML (`GlobalConfig { id: config }`).
- **Risks:** `m_volumeStep` relies on constructor calling `configChanged()` before use; safe in current flow but worth keeping in mind if ctor logic changes.
- **Study notes:** Clean single-property bridge pattern for exposing runtime config to QML.

## `sources/desktop/plasma-workspace/applets/mediacontroller/main.qml`
- **Purpose:** Root plasmoid object wiring MPRIS model state to compact/expanded UIs, tooltips, actions, and control methods.
- **Important symbols/configuration:** Model-derived readonly properties (`track`, `artist`, control capabilities, playback state/rates), `Plasmoid.icon/status`, delayed passive-status timer, contextual actions list, player control wrapper methods (`previous()`, `next()`, etc.), `GlobalConfig`, `Mpris.Mpris2Model`.
- **Dependencies:** Plasma Plasmoid API, `org.kde.plasma.private.mpris`, `GlobalConfig` QML type from C++ plugin.
- **Integration role:** Central state/command hub for the applet; all subviews reference `root` properties and methods.
- **Risks:** Many direct calls assume `mpris2Model.currentPlayer` exists; capability/visibility guards reduce risk but null-race paths should remain monitored. Tooltip text depends on playback status semantics from MPRIS enums.
- **Study notes:** This is the contract surface for representation QML files; refactors should preserve property names and behavior to avoid broad breakage.

## `sources/desktop/plasma-workspace/applets/mediacontroller/metadata.json`
- **Purpose:** KPackage/Plasma plugin metadata, localization strings, and activation capabilities.
- **Important symbols/configuration:** Plugin ID/name/category/icon, `EnabledByDefault`, form factors, `X-Plasma-API-Minimum-Version: 6.0`, `X-Plasma-DBusActivationService: org.mpris.MediaPlayer2.*`, provided capability `org.kde.plasma.multimediacontrols`.
- **Dependencies:** Plasma packaging/metadata schema and localization infrastructure.
- **Integration role:** Governs discovery, display metadata, compatibility gating, and DBus-driven activation behavior.
- **Risks:** Metadata drift (API minimum, service patterns, localized fields) can affect load/activation or UX discoverability.
- **Study notes:** Large translation payload is expected; functional fields to audit during upgrades are API version, activation service, and provides/category keys.

