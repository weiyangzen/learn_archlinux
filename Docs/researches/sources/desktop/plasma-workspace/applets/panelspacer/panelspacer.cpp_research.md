# Research: sources/desktop/plasma-workspace/applets/panelspacer/panelspacer.cpp

Source group: `group-012459-b7cf5ce182c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/applets/panelspacer/CMakeLists.txt`
- **Purpose**: Declares and builds the `org.kde.plasma.panelspacer` Plasma applet plugin.
- **Important symbols/config**: `plasma_add_applet(...)` binds QML (`main.qml`), C++ backend (`panelspacer.cpp`), and KConfig schema resource (`main.xml`) into one applet target.
- **Dependencies**: Qt (`Gui`, `Core`, `Qml`, `Quick`), Plasma libs (`Plasma`, `PlasmaQuick`), and `KF6::I18n`.
- **Integration role**: Build-time wiring that produces the plugin identified by `org.kde.plasma.panelspacer`.
- **Risks**: If target ID or source/resource list drifts from metadata/runtime expectations, plugin load or config behavior breaks.
- **Study notes**: This file is the authoritative source of module composition and link surface.

### `sources/desktop/plasma-workspace/applets/panelspacer/Messages.sh`
- **Purpose**: Extracts translatable strings into a POT file for this applet.
- **Important symbols/config**: `XGETTEXT` over `*.js`, `*.qml`, `*.cpp`; output `plasma_applet_org.kde.plasma.panelspacer.pot`.
- **Dependencies**: KDE i18n extraction environment (`$XGETTEXT`, `$podir`, shell, `find`).
- **Integration role**: Localization pipeline hook.
- **Risks**: Uses backticks and broad `find`; unusual filenames/paths could affect extraction reliability.
- **Study notes**: Confirms translation coverage spans UI and backend files.

### `sources/desktop/plasma-workspace/applets/panelspacer/main.qml`
- **Purpose**: Main UI/behavior for spacer sizing in panel layouts.
- **Important symbols/config**:
  - `horizontal`: orientation derived from `Plasmoid.formFactor`.
  - Layout bindings:
    - `fillWidth`/`fillHeight` tied to `configuration.expanding`.
    - `preferredWidth`/`preferredHeight` switch between `optimalSize` and `configuration.length`.
    - `minimumWidth`/`minimumHeight` enlarged in panel edit mode.
  - `panelLayout`: climbs parent chain to locate enclosing `GridLayout`.
  - `optimalSize`: computes dynamic size for expanding spacers by scanning visible panel children, splitting occupied space between expanding spacer segments.
  - `Component.onCompleted`: removes internal `"configure"` action.
  - Visual hint `Rectangle`: highlight in edit mode with opacity animation.
- **Dependencies**: `QtQuick`, `QtQuick.Layouts`, `org.kde.plasma.core`, `org.kde.plasma.plasmoid`, `org.kde.kirigami`.
- **Integration role**: Runtime placement logic that makes spacer behave like fixed or elastic gap in Plasma panels.
- **Risks**:
  - `optimalSize` assumes this spacer is present/visible in `panelLayout.children`; otherwise `thisSpacerIndex`/`expandingSpacers` edge cases could produce invalid math.
  - Relies on child order and `Layout.*` hints from sibling items; nonstandard siblings may skew results.
  - Tight coupling to panel internals (`containment.corona?.editMode`, `GridLayout` structure).
- **Study notes**: This is the core algorithmic file; understanding spacer behavior starts here.

### `sources/desktop/plasma-workspace/applets/panelspacer/main.xml`
- **Purpose**: KConfig schema for applet settings.
- **Important symbols/config**:
  - `General/expanding` (`bool`, default `true`): use all available panel space.
  - `General/length` (`Int`, default `-1`): fixed pixel length when non-expanding; negative means invalid/ignore.
- **Dependencies**: KDE KConfigXT schema system.
- **Integration role**: Provides typed config keys consumed by QML (`Plasmoid.configuration.*`).
- **Risks**: Sentinel `-1` requires consumers to consistently treat negative length as invalid.
- **Study notes**: Documents intended semantics more explicitly than code comments elsewhere.

### `sources/desktop/plasma-workspace/applets/panelspacer/metadata.json`
- **Purpose**: Plugin metadata and localization bundle for discovery/registration.
- **Important symbols/config**:
  - `KPlugin` identity and UX fields: `Name`, `Description`, `Icon`, `License`, `Website`, `BugReportUrl`, author list.
  - `EnabledByDefault: true`.
  - `NoDisplay: true`.
  - `X-Plasma-API-Minimum-Version: "6.0"`.
- **Dependencies**: KDE plugin loader and Plasma metadata conventions.
- **Integration role**: Connects plugin class JSON registration to Plasma runtime catalog and compatibility gating.
- **Risks**:
  - Metadata/class ID mismatch would break load.
  - `NoDisplay: true` may intentionally hide from standard listing; behavior depends on host UI expectations.
- **Study notes**: Large localization surface indicates user-visible strings are heavily translated via metadata.

### `sources/desktop/plasma-workspace/applets/panelspacer/panelspacer.cpp`
- **Purpose**: Minimal C++ applet backend and plugin entrypoint.
- **Important symbols/config**:
  - `PanelSpacer` ctor forwards to `Plasma::Applet`.
  - `containmentGraphicObject()` returns `AppletQuickItem` for containment, null-guarded.
  - `K_PLUGIN_CLASS_WITH_JSON(PanelSpacer, "metadata.json")` registers plugin class with metadata.
- **Dependencies**: Plasma Applet/Containment/Corona APIs, PlasmaQuick item bridge, Qt object system.
- **Integration role**: Exposes containment item into QML (`containmentItem` property from header) and anchors plugin registration.
- **Risks**:
  - Includes `QDebug` and `QProcess` but does not use them (maintenance noise).
  - Dual moc includes (`panelspacer.moc` and `moc_panelspacer.cpp`) are unusual and depend on build setup correctness.
- **Study notes**: Backend is intentionally thin; most behavior is QML-driven.

### `sources/desktop/plasma-workspace/applets/panelspacer/panelspacer.h`
- **Purpose**: Declares applet class and QML-exposed property.
- **Important symbols/config**:
  - `class PanelSpacer : public Plasma::Applet`.
  - `Q_PROPERTY(PlasmaQuick::AppletQuickItem *containmentItem READ containmentGraphicObject CONSTANT)`.
  - `containmentGraphicObject()` getter used by QML.
- **Dependencies**: `Plasma/Applet`, `PlasmaQuick/AppletQuickItem`, Qt meta-object system (`Q_OBJECT`).
- **Integration role**: Public interface between C++ plugin and QML runtime.
- **Risks**: Property is `CONSTANT`; if containment changes dynamically, consumers must assume pointer stability for object lifetime.
- **Study notes**: The single exposed property explains why C++ exists despite mostly QML logic.

