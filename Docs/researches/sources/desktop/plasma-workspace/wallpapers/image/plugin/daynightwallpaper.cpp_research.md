# Research: sources/desktop/plasma-workspace/wallpapers/image/plugin/daynightwallpaper.cpp

Source group: `group-013175-c08ed209fa7f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/wallpapers/image/plugin/CMakeLists.txt`
- **Purpose:** Defines build graph for the image wallpaper QML plugin and its static core library.
- **Important symbols/config:**
  - `image_SRCS` aggregates backend, models, providers, utilities, and transient rendering sources.
  - `ecm_qt_declare_logging_category(... CATEGORY_NAME kde.wallpapers.image ...)` sets runtime logging category.
  - Optional `HAVE_KExiv2` gate links `KExiv2Qt6` and generates config header.
  - QML module: `URI "org.kde.plasma.wallpapers.image" VERSION 2.0`.
- **Dependencies:** Qt (`Concurrent/Core/Quick/Qml/Svg`), Plasma, KF6 (`GlobalAccel`, `I18n`, `KIO`, `Package`, etc.), taskmanager/workspace libs, `KNightTime`.
- **Integration role:** Produces `plasma_wallpaper_image` QML module + static lib; wires plugin entrypoint (`imageplugin.cpp`) to reusable backend/model code.
- **Risks:** Feature matrix varies by build-time deps (`KExiv2`); missing deps can silently reduce functionality.
- **Study notes:** Start here to understand feature boundaries and optional capabilities.

## `sources/desktop/plasma-workspace/wallpapers/image/plugin/config-KExiv2.h.in`
- **Purpose:** Template header exposing `HAVE_KExiv2` as `0/1`.
- **Important symbols/config:** `#cmakedefine01 HAVE_KExiv2`.
- **Dependencies:** CMake `configure_file`.
- **Integration role:** Compile-time feature flag for metadata-related code paths.
- **Risks:** Misconfigured detection can cause dead code paths or missing metadata support.
- **Study notes:** Check generated header in build dir when debugging feature availability.

## `sources/desktop/plasma-workspace/wallpapers/image/plugin/daynightwallpaper.cpp`
- **Purpose:** Implements day/night dynamic wallpaper state machine and timed snapshot updates.
- **Important symbols/config:**
  - `DayNightPhase` conversion from `KDarkLightTransition`.
  - `DayNightWallpaper::load()` reads package metadata (`X-KDE-CrossFade`) and builds day/night `image://package/get` URLs.
  - `schedule()` tracks previous/next solar transitions and arms timers.
  - `update()` computes `bottom/top/blendFactor/disjoint` snapshot.
- **Dependencies:** `KDarkLightScheduleProvider`, `KSystemClockSkewNotifier`, `KPluginMetaData`, Qt timers/date/time.
- **Integration role:** Exposes a QML-facing object that decides which assets to display and whether transition animation should be continuous.
- **Risks:** Timer precision and system clock skew can create transition discontinuities; logic mitigates via `disjoint` thresholds and skew notifier.
- **Study notes:** The `disjoint` heuristic is key for visual smoothness after sleep/resume or delayed timer wakeups.

## `sources/desktop/plasma-workspace/wallpapers/image/plugin/daynightwallpaper.h`
- **Purpose:** Declares QML-exposed day/night domain types (`DayNightPhase`, `DayNightSnapshot`, `DayNightWallpaper`).
- **Important symbols/config:**
  - `DayNightSnapshot` is a `Q_GADGET` + `QML_VALUE_TYPE`.
  - `DayNightWallpaper` properties: `source`, `snapshot`, `initialState`, `state`.
  - Implements `QQmlParserStatus` lifecycle (`classBegin/componentComplete`).
- **Dependencies:** Qt QML integration types; KDarkLight/KSystemClock APIs.
- **Integration role:** Contract consumed by QML rendering layer; encapsulates transition schedule and output snapshot semantics.
- **Risks:** Lifecycle order matters (`componentComplete` before loading/scheduling); misuse could produce empty state.
- **Study notes:** Inline accessors and defaulted comparison simplify change detection and property notifications.

## `sources/desktop/plasma-workspace/wallpapers/image/plugin/imagebackend.cpp`
- **Purpose:** Core wallpaper backend for single-image and slideshow modes, including timing, persistence, and model orchestration.
- **Important symbols/config:**
  - Rendering mode switch: `SingleImage` vs `SlideShow`.
  - `startSlideshow()/backgroundsFound()/nextSlide()` drive slide progression.
  - Global action `Slideshow Wallpaper Next Image` via `KGlobalAccel`.
  - `makeWallpaperUrl()` appends fragments for dynamic selectors (`day-night`, `dark`, `light`).
  - Persist current slide through `configMap["Image"]`.
- **Dependencies:** Qt GUI/model/timer/path APIs, KConfig/KGlobalAccel/KI18n, internal `ImageProxyModel`, `SlideModel`, `SlideFilterModel`.
- **Integration role:** Main bridge between UI/config QML and underlying image discovery/sort/filter/playback behavior.
- **Risks:**
  - Complex state coupling (`m_ready`, `m_usedInConfig`, mode flags) can hide transitions.
  - Timer synchronization logic depends on epoch alignment and delay correctness.
  - Potential edge behavior if models mutate during slideshow.
- **Study notes:** `nextSlide()` contains core correctness logic (random reshuffle, duplicate-avoidance, synchronized interval timing).

## `sources/desktop/plasma-workspace/wallpapers/image/plugin/imagebackend.h`
- **Purpose:** Public API surface of the wallpaper backend for QML.
- **Important symbols/config:**
  - Rich `Q_PROPERTY` set for mode, paths, timing, pause, loading, models, last folder, current image.
  - `Q_OBJECT_BINDABLE_PROPERTY` usage for reactive internals.
  - `Q_INVOKABLE` operations: add/remove slide path, filters, user wallpaper import, URL adaptation.
- **Dependencies:** Qt QML/model abstractions; `sortingmode.h`; `dynamicmode.h`.
- **Integration role:** Stable-ish façade used by config dialogs and runtime wallpaper front-end.
- **Risks:** Header warns API is unstable; external plugin reuse discouraged.
- **Study notes:** Track which properties are plain members vs bindable properties to understand notification behavior.

## `sources/desktop/plasma-workspace/wallpapers/image/plugin/imageplugin.cpp`
- **Purpose:** QML extension plugin initialization.
- **Important symbols/config:**
  - Registers image provider `"wallpaper-preview"`.
  - Registers `KFileItem` and `MediaMetadata` metatypes.
- **Dependencies:** `QQmlEngine`, preview provider, metadata finder types.
- **Integration role:** Entry hook that enables preview image loading and metatype usage in QML engine context.
- **Risks:** Missing metatype registration can break queued signal/variant use for preview.
- **Study notes:** Minimal but essential runtime bootstrap.

## `sources/desktop/plasma-workspace/wallpapers/image/plugin/imageplugin.h`
- **Purpose:** Declares `QQmlExtensionPlugin` subclass.
- **Important symbols/config:** `Q_PLUGIN_METADATA(IID "org.qt-project.Qt.QQmlExtensionInterface")`.
- **Dependencies:** Qt QML plugin framework.
- **Integration role:** Plugin binary entrypoint for module loading.
- **Risks:** Mostly structural; mismatch between metadata and build/module wiring would prevent load.
- **Study notes:** Pair with CMake `ecm_add_qml_module` for full load path.

## `sources/desktop/plasma-workspace/wallpapers/image/plugin/slidefiltermodel.cpp`
- **Purpose:** Sorting/filtering proxy for slideshow items, including random order management.
- **Important symbols/config:**
  - `filterAcceptsRow()` honors `ToggleRole` unless in config mode.
  - `lessThan()` supports random/alphabetical/reversed/mtime sorting, optional folder-first grouping.
  - Maintains `m_randomOrder` and updates it on source inserts/removals.
  - `swapFirstWithRandom()` avoids repeated first image after wrap.
- **Dependencies:** `QSortFilterProxyModel`, file/time APIs, `ImageRoles`, `SlideModel`.
- **Integration role:** Feeds `ImageBackend` with view order and effective enabled set.
- **Risks:**
  - Random ordering relies on index bookkeeping; row churn bugs could desync order.
  - Uses both `std::mt19937` and legacy `srand(time(nullptr))` (the latter appears unnecessary).
- **Study notes:** Verify behavior around dynamic model changes (insert/remove/reset) when debugging slideshow randomness.

## `sources/desktop/plasma-workspace/wallpapers/image/plugin/slidefiltermodel.h`
- **Purpose:** Declares slideshow proxy model API and bindable sorting/filter controls.
- **Important symbols/config:**
  - Methods: `invalidate`, `invalidateFilter`, `swapFirstWithRandom`, `indexOf`, bulk select/deselect.
  - Bindables for mode/folder-first/config/target size.
- **Dependencies:** Qt proxy model + property binding APIs; `sortingmode.h`.
- **Integration role:** QML-callable control surface over sorting and selection views.
- **Risks:** Exposes mutable operations that assume valid source model and row mapping.
- **Study notes:** `indexOf` and folder operations rely on source model being `SlideModel`-compatible.

## `sources/desktop/plasma-workspace/wallpapers/image/plugin/slidemodel.cpp`
- **Purpose:** Aggregates multiple directory-backed image models into one slideshow model.
- **Important symbols/config:**
  - Inherits `QConcatenateTablesProxyModel`.
  - `addDirs/removeDir/setSlidePaths` manage per-directory `ImageProxyModel` instances.
  - `ToggleRole` state stored in `m_checkedTable`.
  - Emits `done()` when all child models finish loading.
- **Dependencies:** Qt proxy model stack; internal `ImageProxyModel` and image roles.
- **Integration role:** Source model layer below `SlideFilterModel`, used by backend for slideshow content.
- **Risks:**
  - Manual lifetime/loading coordination across child models is error-prone.
  - Deletion/reset logic must stay consistent to avoid stale model pointers.
- **Study notes:** Loading semantics (`m_loaded` vs `m_models.size()`) drive backend readiness.

## `sources/desktop/plasma-workspace/wallpapers/image/plugin/slidemodel.h`
- **Purpose:** Declares concatenated slideshow model and directory management API.
- **Important symbols/config:** `done()` signal, `loading()` bindable, role overrides, directory mutation methods.
- **Dependencies:** Qt concatenate proxy model + bindable properties.
- **Integration role:** Intermediate composition model enabling multi-folder slideshow input.
- **Risks:** API assumes directory paths normalized with trailing separators.
- **Study notes:** Friend test indicates behavior has dedicated unit coverage focus (`SlideModelTest`).

## `sources/desktop/plasma-workspace/wallpapers/image/plugin/sortingmode.h`
- **Purpose:** Defines QML-exposed enum namespace for slideshow ordering.
- **Important symbols/config:** `SortingMode::Mode` (`Random`, `Alphabetical`, reversed, modified-time variants), `QML_ELEMENT`.
- **Dependencies:** Qt metaobject + QML integration.
- **Integration role:** Shared type used by backend/proxy sorting properties.
- **Risks:** Enum expansion requires synchronized handling in `SlideFilterModel::lessThan`.
- **Study notes:** Simple type file; central for user-facing sorting options.

## `sources/desktop/plasma-workspace/wallpapers/image/plugin/transientimage.cpp`
- **Purpose:** Implements memory-lean QQuick image item that uploads image to texture then discards CPU-side copy.
- **Important symbols/config:**
  - Async loader pipeline: `TransientImageReader` + `QtConcurrent::run(loadImage)`.
  - Supports local files and `image://package` sources (including dark-mode package variant).
  - Custom scenegraph node (`TransientImageNode`) and texture provider for rendering.
  - Fill modes map to geometry/source-rect calculations (`Pad`, crop, fit, tile, stretch).
  - Resource cleanup via `QQuickWindow::scheduleRenderJob`.
- **Dependencies:** Qt Quick scenegraph APIs, `QImageReader`, `QSvgRenderer`, `KPackage::PackageLoader`, package finder helper.
- **Integration role:** Rendering primitive likely used by wallpaper QML for large/transient assets with lower memory pressure.
- **Risks:**
  - On graphics reset, image may briefly disappear (documented tradeoff).
  - Async apply path depends on option equality and reader replacement; race avoidance is subtle.
  - Visibility/expose gating can delay load status transitions.
- **Study notes:** `preferredSourceSize` and fill-mode math are key for performance/quality balance.

## `sources/desktop/plasma-workspace/wallpapers/image/plugin/transientimage.h`
- **Purpose:** Declares transient image rendering subsystem (item, reader, node, texture provider, cleanup job).
- **Important symbols/config:**
  - `TransientImage` QML element with `status`, `source`, `fillMode`.
  - `TransientImageOptions` value type with equality and source-size selection.
  - Explicit cleanup/job classes separate render-thread resource release concerns.
- **Dependencies:** Qt Quick item/texture/provider/job primitives.
- **Integration role:** Public QML-facing interface for lightweight image display in this plugin.
- **Risks:** Multi-owner/shared texture/provider lifecycle requires careful render-thread-safe cleanup.
- **Study notes:** Header comments clearly state design intent: lower memory at potential short visibility gaps after reset.

