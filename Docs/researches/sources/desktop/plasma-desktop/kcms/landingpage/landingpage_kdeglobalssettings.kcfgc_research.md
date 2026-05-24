# Research: sources/desktop/plasma-desktop/kcms/landingpage/landingpage_kdeglobalssettings.kcfgc

Source group: `group-011889-999481eaaf01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/kcms/landingpage/CMakeLists.txt`
- **Purpose:** Build and package the `kcm_landingpage` KCM (Qt Quick-based Plasma System Settings module).
- **Important symbols/config:** `TRANSLATION_DOMAIN="kcm_landingpage"`, `kcmutils_add_qml_kcm(...)`, `qt6_add_shaders(...)` for `split.vert/frag`, `kcmutils_generate_module_data(...)`, `kconfig_add_kcfg_files(...)`.
- **Dependencies:** Qt (`Quick`, `DBus`), KF6 (`I18n`, `KCMUtilsQuick`, `ConfigGui`, `Package`, `Service`), Plasma Activities stats, workspace/look-and-feel libs, optional `X11::X11`.
- **Integration role:** Connects C++ sources + generated config bindings + precompiled shaders into one plugin; installs `.kcfg` schema for config tooling.
- **Risks:** Shader resource path/prefix mismatch would break runtime shader loading; conditional X11 linkage implies behavior variance across platforms.
- **Study notes:** Build file shows this KCM is both config-backed (`kdeglobals`) and rendering-customized (custom scenegraph shader path).

### FILE: `sources/desktop/plasma-desktop/kcms/landingpage/Messages.sh`
- **Purpose:** i18n extraction script for translations.
- **Important symbols/config:** Runs `$EXTRACTRC` on `.kcfg`; runs `$XGETTEXT` on `.cpp` and `.qml`; output pot file `kcm_landingpage.pot`.
- **Dependencies:** KDE translation tooling environment variables (`EXTRACTRC`, `XGETTEXT`, `podir`), shell `find`.
- **Integration role:** Feeds localization pipeline for UI strings and config labels.
- **Risks:** `find` expression is broad; if file layout changes, extraction may miss/add unintended files.
- **Study notes:** Inclusion of `.kcfg` confirms config-entry labels are translatable resources.

### FILE: `sources/desktop/plasma-desktop/kcms/landingpage/kcm_landingpage.json`
- **Purpose:** Plugin metadata for System Settings discovery and presentation.
- **Important symbols/config:** `KPlugin` block (Name/Description/Icon + translations), bug URL, parent category `rootcategory`, `X-KDE-Weight: 40`.
- **Dependencies:** KDE plugin metadata loader and System Settings category logic.
- **Integration role:** Declares identity (“Quick Settings”) and menu placement.
- **Risks:** Metadata drift (name/category/weight) changes discoverability/order without compile-time failure.
- **Study notes:** Large translation table indicates user-facing entry point intended for broad locale coverage.

### FILE: `sources/desktop/plasma-desktop/kcms/landingpage/landingpage.cpp`
- **Purpose:** Core KCM implementation and “most used KCMs” model behavior.
- **Important symbols/config:**  
  - `K_PLUGIN_FACTORY_WITH_JSON(...)` registers `KCMLandingPage` and `LandingPageData`.  
  - `MostUsedModel` (proxy filtering/sorting around `KActivities::Stats::ResultModel`).  
  - QML type registrations (`LandingPageGlobalsSettings`, `SplitItem`, `LookAndFeelModel`, `LookAndFeelMetaData`).
  - `save()` writes config, emits DBus `org.kde.KGlobalSettings.notifyChange`, optionally runs `plasma-apply-lookandfeel -a`.
- **Dependencies:** KActivities stats, KService/KAuthorized, DBus, KQuickManagedConfigModule, QProcess, generated settings/data classes.
- **Integration role:** Bridges backend config + activity usage stats + launch actions into QML KCM UI.
- **Risks:**  
  - `MostUsedModel` filtering uses mutable `ignoredKCMs`; ordering/filter correctness depends on row processing details.  
  - Detached process calls (`systemsettings`, `plasma-apply-lookandfeel`) have no synchronous error handling.  
  - DBus change signal uses numeric constants inline.
- **Study notes:** Fallback to desktop-file actions when usage history has <6 rows keeps UI populated even without stats history.

### FILE: `sources/desktop/plasma-desktop/kcms/landingpage/landingpage.h`
- **Purpose:** Public declarations for KCM and proxy model exposed to QML.
- **Important symbols/config:** `MostUsedModel` custom role `KcmPluginRole`; `KCMLandingPage` properties: `mostUsedModel`, `globalsSettings`, `defaultLookAndFeelPackage`; invokables `openKCM`, `kcmAction`; slot override `save()`.
- **Dependencies:** `KQuickManagedConfigModule`, Qt model/action classes, forward declarations for KActivities result model and generated settings/data.
- **Integration role:** Defines QML-accessible API surface for the landing page.
- **Risks:** API is strongly tied to generated settings class naming and KActivities model semantics.
- **Study notes:** `ignoredKCMs` being `mutable` signals filtering state mutation during const model operations.

### FILE: `sources/desktop/plasma-desktop/kcms/landingpage/landingpage_kdeglobalssettings.kcfg`
- **Purpose:** Declarative schema of `kdeglobals` keys used by this KCM.
- **Important symbols/config:** Groups `General` and `KDE`; entries include `ColorScheme`, `SingleClick`, `AutomaticLookAndFeel`, `LookAndFeelPackage`, default light/dark packages, `AnimationDurationFactor`.
- **Dependencies:** KConfigXT (`kcfg`) code generation and runtime config storage in `kdeglobals`.
- **Integration role:** Source of truth for generated settings bindings consumed by `KCMLandingPage`.
- **Risks:** Defaults encode specific package IDs (`org.kde.breeze*`); missing packages could produce degraded UX.
- **Study notes:** Presence of automatic + explicit look-and-feel keys explains `save()` conditional apply logic.

### FILE: `sources/desktop/plasma-desktop/kcms/landingpage/landingpage_kdeglobalssettings.kcfgc`
- **Purpose:** KConfigXT code-generation control file for settings wrapper class.
- **Important symbols/config:** `ClassName=LandingPageGlobalsSettings`, `Mutators=true`, `DefaultValueGetters=true`, `GenerateProperties=true`, `ParentInConstructor=true`, selective `Notifiers=...`.
- **Dependencies:** `kconfig_add_kcfg_files(...)` in CMake.
- **Integration role:** Produces strongly-typed QObject settings class used in C++/QML.
- **Risks:** Notifier list is partial by design; consumers expecting notify signals for other keys may miss updates.
- **Study notes:** Generated properties + parented constructor optimize QML integration and lifetime management.

### FILE: `sources/desktop/plasma-desktop/kcms/landingpage/lookandfeelmetadata.cpp`
- **Purpose:** Lightweight QObject exposing metadata for one Look-and-Feel package.
- **Important symbols/config:** `setPackage()` loads `Plasma/LookAndFeel` package, sets path, then updates `name` and `preview` from package metadata/files.
- **Dependencies:** `KPackage::PackageLoader`.
- **Integration role:** Per-item metadata adapter for QML bindings.
- **Risks:** No explicit invalid-package guard; unknown package IDs may yield empty metadata/preview silently.
- **Study notes:** Property updates are signal-driven and minimal; class is intentionally view-model-like.

### FILE: `sources/desktop/plasma-desktop/kcms/landingpage/lookandfeelmetadata.h`
- **Purpose:** Interface for `LookAndFeelMetaData` QObject.
- **Important symbols/config:** Q_PROPERTIES `packageId`, `name`, `preview`; notify signals for each.
- **Dependencies:** Qt QObject/property system.
- **Integration role:** Enables declarative QML consumption of package metadata.
- **Risks:** Write-access only on package id; dependent fields are read-only derived state.
- **Study notes:** Clear separation between public setter (`setPackage`) and private derived setters (`setName`, `setPreview`).

### FILE: `sources/desktop/plasma-desktop/kcms/landingpage/lookandfeelmodel.cpp`
- **Purpose:** QAbstractListModel enumerating available Look-and-Feel packages, optionally filtered by color-scheme variant.
- **Important symbols/config:** `Role::{PackageId,Name,Preview}`, `QQmlParserStatus` lifecycle (`componentComplete -> reload()`), `setVariant()` triggers reload, `indexOf(packageId)`.
- **Dependencies:** `KPackage::PackageLoader`, `KPluginMetaData`, `KLookAndFeel::colorSchemeVariant`.
- **Integration role:** Supplies list data to QML selectors for Look-and-Feel choices.
- **Risks:** Reload is full reset (`beginResetModel`), so frequent variant changes may cause view churn.
- **Study notes:** Filters out packages with known non-matching variant but keeps `Unknown`, allowing broader compatibility.

### FILE: `sources/desktop/plasma-desktop/kcms/landingpage/lookandfeelmodel.h`
- **Purpose:** Declaration of model and row payload structure for Look-and-Feel list.
- **Important symbols/config:** `LookAndFeelData` struct (`id`, `name`, `preview`), `variant` property, invokable `indexOf`.
- **Dependencies:** Qt model APIs, QQml parser status interface, `klookandfeel.h` enum.
- **Integration role:** QML-facing typed model contract.
- **Risks:** `m_variant` default initialization relies on enum default semantics (not explicit in header).
- **Study notes:** Dual inheritance (`QAbstractListModel` + `QQmlParserStatus`) is key to delayed initialization in QML context.

### FILE: `sources/desktop/plasma-desktop/kcms/landingpage/split.frag`
- **Purpose:** Fragment shader blending two textures across a tilted dividing line.
- **Important symbols/config:** Uniform buffer includes `qt_Matrix`, `qt_Opacity`, `tilt`; samplers `uSource1`/`uSource2`; antialiased blending via derivatives `dFdx/dFdy`.
- **Dependencies:** Qt Quick scenegraph shader pipeline and matching vertex/uniform layout.
- **Integration role:** GPU path for split-preview visual in custom `SplitNode`.
- **Risks:** `df` near zero can create extreme blending behavior; relies on derivative support and correct binding layout.
- **Study notes:** Uses smooth transition (`clamp(0.5 + f/df)`) rather than hard edge for better visual quality.

### FILE: `sources/desktop/plasma-desktop/kcms/landingpage/split.vert`
- **Purpose:** Vertex shader passing through geometry and texture coordinates.
- **Important symbols/config:** Inputs `aVertex`, `aTexCoord`; uniform matrix/opactity/tilt block (layout-compatible with fragment); outputs `vTexCoord`.
- **Dependencies:** Qt-generated geometry attributes and uniform packing conventions.
- **Integration role:** Companion shader for `SplitMaterial`.
- **Risks:** Uniform block must stay byte-layout-compatible with C++ `updateUniformData` offsets.
- **Study notes:** `tilt` unused in vertex stage but retained for shared block layout consistency.

### FILE: `sources/desktop/plasma-desktop/kcms/landingpage/splititem.cpp`
- **Purpose:** QQuickItem wrapper that renders a split composition of two source items.
- **Important symbols/config:** Properties `firstItem`, `secondItem`, `shutter`; `updatePaintNode` chooses `SplitNode` (GPU) vs `SoftwareSplitNode` based on renderer API.
- **Dependencies:** Qt Quick scenegraph, texture providers, custom node classes.
- **Integration role:** QML component (`SplitView`) used for visual comparisons/previews.
- **Risks:** Requires both source items to be texture providers; otherwise renders nothing. Software path ignores `shutter` (fixed 50/50 split behavior).
- **Study notes:** Runtime renderer switch preserves compatibility with software backend.

### FILE: `sources/desktop/plasma-desktop/kcms/landingpage/splititem.h`
- **Purpose:** Declaration of custom QQuickItem split renderer interface.
- **Important symbols/config:** Q_PROPERTIES `first`, `second`, `shutter`; `updatePaintNode` override; source items stored as `QPointer`.
- **Dependencies:** Qt Quick item/scenegraph API.
- **Integration role:** Stable QML-facing contract for split effect.
- **Risks:** `QPointer` protects from dangling QObject pointers, but callers still need to provide valid texture-providing items.
- **Study notes:** Property naming (`first`, `second`) maps directly to QML ergonomic usage.

### FILE: `sources/desktop/plasma-desktop/kcms/landingpage/splitnode.cpp`
- **Purpose:** Scenegraph implementation of split rendering for both GPU and software backends.
- **Important symbols/config:**  
  - `SplitMaterial` with textures + `tilt`; custom `compare`.  
  - `SplitShader` loads precompiled `.qsb` and writes uniforms at fixed offsets (matrix@0, opacity@64, tilt@72).  
  - `SplitNode::preprocess()` updates textures/tilt and node presence.  
  - `SoftwareSplitNode::preprocess()` builds two `QSGImageNode`s for left/right halves.
- **Dependencies:** QSG material/shader APIs, dynamic textures, QQuickWindow image node factory.
- **Integration role:** Rendering engine behind `SplitItem`.
- **Risks:**  
  - Uniform byte offsets are fragile if shader block layout changes.  
  - Software path hardcodes center split, diverging from tilted GPU behavior.  
  - Texture/provider lifetime and direct-connection signals require careful threading assumptions.
- **Study notes:** `UsePreprocess` is central: per-frame texture refresh and split parameter updates happen before render.

### FILE: `sources/desktop/plasma-desktop/kcms/landingpage/splitnode.h`
- **Purpose:** Declarations for custom material/shader/node classes implementing split render.
- **Important symbols/config:** `SplitMaterial`, `SplitShader`, `SplitNode`, `SoftwareSplitNode`; setter APIs for providers/rect/shutter/window; internal node pointers.
- **Dependencies:** Qt Scene Graph types (`QSGMaterial`, `QSGNode`, `QSGTextureProvider`, `QSGImageNode`, `QQuickWindow`).
- **Integration role:** Defines render backend interfaces consumed by `SplitItem`.
- **Risks:** Multiple inheritance from `QObject` + `QSGNode` means lifecycle/signal wiring must remain consistent with scenegraph ownership rules.
- **Study notes:** Header cleanly separates GPU and software implementations, matching runtime branch in `SplitItem`.

