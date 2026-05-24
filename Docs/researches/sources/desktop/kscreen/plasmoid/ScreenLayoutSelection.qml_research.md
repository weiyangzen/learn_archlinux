# Research: sources/desktop/kscreen/plasmoid/ScreenLayoutSelection.qml

Source group: `group-010821-a65cdfa7e6e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kscreen/plasmoid/CMakeLists.txt`
- **Purpose:** Builds and registers Plasma applet `org.kde.kscreen` with mixed QML/C++ sources.
- **Important symbols/config:** `TRANSLATION_DOMAIN="plasma_applet_org.kde.kscreen"` for i18n catalog mapping; `plasma_add_applet(...)` defines package target and bundled QML files.
- **Dependencies:** `Qt::Qml`, `KF6::I18n`, `Plasma::Plasma`, `KF6::Screen`, internal `kscreen_common`.
- **Integration role:** Wiring point that turns UI + backend into a loadable plasmoid plugin.
- **Risks:** Missing/misaligned link deps can break runtime QML type resolution or KScreen action support; translation domain mismatch would silently reduce localization quality.
- **Study notes:** Verify `kscreen_common` provides `common/osdaction.h` symbols consumed by backend.

## `sources/desktop/kscreen/plasmoid/InhibitionHint.qml`
- **Purpose:** Reusable compact row displaying an inhibition icon + explanatory text.
- **Important symbols/config:** `iconSource` and `text` aliases expose internals; `maximumLineCount: 4`; `visible: valid` on icon (depends on icon validity semantics).
- **Dependencies:** QtQuick Layouts, Kirigami units/theme, Plasma Components label.
- **Integration role:** Consumed by presentation-mode UI to show which app is inhibiting power management.
- **Risks:** `valid` is implicitly relied on from `Kirigami.Icon`; if behavior changes, icon visibility may regress.
- **Study notes:** Pattern mirrors battery applet styling with slightly larger spacing/icons.

## `sources/desktop/kscreen/plasmoid/Messages.sh`
- **Purpose:** Extracts translatable strings from `.qml` and `.cpp` into `plasma_applet_org.kde.kscreen.pot`.
- **Important symbols/config:** `$XGETTEXT`, `$podir`, `find . -name \*.qml -o -name \*.cpp`.
- **Dependencies:** gettext tooling and KDE translation pipeline environment variables.
- **Integration role:** i18n catalog generation hook for translators/CI packaging.
- **Risks:** Operator precedence in `find` expression may include unintended paths in larger trees; assumes POSIX shell + env vars are set.
- **Study notes:** Keep domain/file name aligned with CMake translation domain to avoid split catalogs.

## `sources/desktop/kscreen/plasmoid/PresentationModeItem.qml`
- **Purpose:** UI control for toggling presentation mode and surfacing current inhibitions.
- **Important symbols/config:**  
  - `property alias checked` (external state binding).  
  - `onToggled` calls PowerDevil service ops: `beginSuppressingScreenPowerManagement` / `stopSuppressingScreenPowerManagement`.  
  - Switch temporarily `enabled = false` until job `finished`.
  - Inhibition summary uses plural-aware `i18ncp` and contextual `i18nc`.
- **Dependencies:** `pmSource` context object (unqualified, expected from parent QML), Kirigami/Plasma components/extras.
- **Integration role:** Bridges user action to powermanagement DataEngine operations; displays reason/app metadata.
- **Risks:** No explicit failure-path handling (re-enables on finish but no error UI); relies on `pmSource` shape and inhibition object keys (`Icon`, `Name`, `Reason`).
- **Study notes:** Good example of async service-call UI lock; check for race when toggled rapidly or source restarts.

## `sources/desktop/kscreen/plasmoid/ScreenLayoutSelection.qml`
- **Purpose:** Presents available display layout presets as icon-only buttons.
- **Important symbols/config:**  
  - `screenLayouts` model contract documented inline (`iconName`, `label`, `action`).  
  - State disables selector and shows explanatory label when `connectedOutputCount < 2`.  
  - `onClicked: Plasmoid.applyLayoutPreset(modelData.action)`.
- **Dependencies:** Plasmoid API extensions (`connectedOutputCount`, `applyLayoutPreset` from C++ backend), Kirigami/Plasma controls.
- **Integration role:** Frontend for KScreen OSD action presets exposed via backend `availableActions`.
- **Risks:** `buttonSize` divides by repeater count; assumes non-empty model. Model schema mismatch would fail at runtime due to `required property modelData`.
- **Study notes:** Accessibility covered via `Accessible.name` + tooltip even in icon-only mode.

## `sources/desktop/kscreen/plasmoid/kscreenapplet.cpp`
- **Purpose:** C++ backend applet class: loads display config, tracks connected outputs, exposes layout actions, applies presets.
- **Important symbols/config:**  
  - `K_PLUGIN_CLASS_WITH_JSON(KScreenApplet, "metadata.json")` plugin entry.  
  - `init()` starts `KScreen::GetConfigOperation(NoEDID)` then registers monitor.  
  - `checkOutputs()` counts `output->isConnected()` and emits `connectedOutputCountChanged`.  
  - `applyLayoutPreset(...)` delegates to `KScreen::OsdAction::applyAction`.  
  - `availableActions()` filters out `NoAction` and returns `QVariant` list for QML.
- **Dependencies:** KScreen config/monitor APIs, Plasma applet base, Qt meta/QML plumbing.
- **Integration role:** Data/control bridge from QML UI to system display configuration actions.
- **Risks:** Assumes config retrieval succeeds and cast is valid; no explicit null/error branch for failed operation. `reserve(actions.size() - 1)` is mildly brittle if API ever returns empty list.
- **Study notes:** Uses monitor-driven reactive updates rather than polling; key property for conditional UI in QML.

## `sources/desktop/kscreen/plasmoid/kscreenapplet.h`
- **Purpose:** Declares plasmoid backend API exposed to QML.
- **Important symbols/config:**  
  - `Q_PROPERTY connectedOutputCount` (NOTIFY).  
  - `Q_PROPERTY availableActions` (CONSTANT, static getter).  
  - `Q_INVOKABLE applyLayoutPreset(Action)`.  
  - `OsdActionForeign` with `QML_EXTENDED_NAMESPACE(KScreen::OsdAction)` exposes enum namespace in QML as uncreatable type.
- **Dependencies:** Plasma applet base, KScreen types, shared `common/osdaction.h`, QQmlEngine macros.
- **Integration role:** Defines the contract consumed by `main.qml` and `ScreenLayoutSelection.qml`.
- **Risks:** QML-facing API shape is tight-coupled to KScreen enum/types; upstream enum changes can break QML bindings.
- **Study notes:** `availableActions` as `QVariant` is a pragmatic interoperability workaround.

## `sources/desktop/kscreen/plasmoid/main.qml`
- **Purpose:** Root plasmoid UI composition and runtime behavior.
- **Important symbols/config:**  
  - Status/icon/tooltip tied to `presentationModeEnabled`.  
  - KCM launch action gated by authorization: `KAuthorized.authorizeControlModule("kcm_kscreen")`.  
  - `P5Support.DataSource` (`powermanagement`) tracks `PowerDevil` and `Inhibitions`, rebuilding connections on source add/remove.  
  - `inhibitions` computed property filters self-inhibition keys (`plasmashell`, `plasmoidviewer`).  
  - Full representation includes `ScreenLayoutSelection` + `PresentationModeItem`; binds screen layouts to `Plasmoid.availableActions`.
- **Dependencies:** Plasma Plasmoid API, Plasma5Support DataEngine layer, KCMUtils launcher, Kirigami layouting.
- **Integration role:** Orchestrates backend-exposed display actions and powermanagement state into one quick-control surface.
- **Risks:** Relies on legacy P5Support DataSource APIs; engine/source schema changes may break inhibition parsing.
- **Study notes:** Internal action hookup (`configure`) provides context-menu integration with System Settings.

## `sources/desktop/kscreen/plasmoid/metadata.json`
- **Purpose:** Plugin/package metadata for discovery, UI naming, translations, category, and compatibility.
- **Important symbols/config:**  
  - `KPackageStructure: Plasma/Applet`.  
  - `KPlugin` block: ID-facing name/description/icon/license/authors/translations.  
  - `X-Plasma-API-Minimum-Version: 6.0`.  
  - `X-Plasma-NotificationAreaCategory: Hardware`.
- **Dependencies:** Plasma plugin loader/metadata schema; ties to `K_PLUGIN_CLASS_WITH_JSON`.
- **Integration role:** Enables applet registration, localization, and shell presentation metadata.
- **Risks:** Metadata drift (ID/name/icon/category/version) can affect discoverability or compatibility checks.
- **Study notes:** Extensive localized fields suggest mature translation coverage; functional behavior is not defined here, only packaging/identity.

