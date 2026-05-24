# Research: sources/desktop/plasma-workspace/wallpapers/image/plugin/utils/maximizedwindowmonitor.cpp

Source group: `group-013201-d136c0df13f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/wallpapers/image/plugin/utils/backgroundtype.h`
- **Purpose**: Defines wallpaper content classification for the image wallpaper plugin and exposes it to QML.
- **Important symbols/config**: `BackgroundType::Type` enum (`Unknown`, `Image`, `AnimatedImage`, `VectorImage`, `DayNight`), `Q_NAMESPACE`, `QML_ELEMENT`, `Q_ENUM_NS(Type)`.
- **Dependencies**: Qt meta-object/QML registration (`QObject`, `qqmlintegration.h`).
- **Integration role**: Used by runtime logic (notably `MediaProxy`) and QML to branch loading/rendering behavior by background kind.
- **Risks**: Enum changes can silently break QML bindings/switches; the `VectorImage` special-case comment indicates tight coupling to image provider behavior.
- **Study notes**: Track all `switch` statements on `BackgroundType::Type` when adding new variants.

### `sources/desktop/plasma-workspace/wallpapers/image/plugin/utils/dynamicmode.h`
- **Purpose**: Defines dynamic wallpaper mode policy states and exports them to QML.
- **Important symbols/config**: `DynamicMode::Mode` (`Automatic=0`, `DayNight`, `AlwaysDark`, `AlwaysLight`), `Q_NAMESPACE`, `QML_ELEMENT`, `Q_ENUM_NS(Mode)`.
- **Dependencies**: Qt/QML enum registration (`QObject`, `qqmlregistration.h`).
- **Integration role**: Likely UI/config-facing mode selector consumed by wallpaper logic; explicit numeric base (`unsigned int`) supports stable serialization/interchange.
- **Risks**: Persisted numeric values depend on enum ordering; reordering can cause mode migration issues.
- **Study notes**: Verify where mode is read/written in config and how `Automatic` resolves at runtime.

### `sources/desktop/plasma-workspace/wallpapers/image/plugin/utils/maximizedwindowmonitor.cpp`
- **Purpose**: Implements a task-model filter that reports only maximized/fullscreen windows in current activity/desktop/region scope.
- **Important symbols/config**: In ctor sets `SortActivity`, disables grouping, binds to `ActivityInfo::currentActivityChanged`, enables filters (`setFilterMinimized(true)`, `setFilterByActivity(true)`, `setFilterByCurrentVirtualDesktop(true)`, region `Intersect`).
- **Dependencies**: `TaskManager::TasksModel`, `TaskManager::AbstractTasksModel` roles (`IsMaximized`, `IsFullScreen`), `ActivityInfo`.
- **Integration role**: Backend signal/model for animated wallpaper behavior (e.g., pause/reduce motion when windows are maximized/fullscreen).
- **Risks**: Behavior depends on source model role correctness and filter semantics inherited from `TasksModel`; region filtering can produce unexpected inclusions/exclusions in multi-screen layouts.
- **Study notes**: Check consumers for whether they only test model emptiness vs. inspecting row data.

### `sources/desktop/plasma-workspace/wallpapers/image/plugin/utils/maximizedwindowmonitor.h`
- **Purpose**: Declares QML-exposed monitor model for maximized/fullscreen-window detection.
- **Important symbols/config**: `class MaximizedWindowMonitor : public TaskManager::TasksModel`, `QML_ELEMENT`, override `filterAcceptsRow`.
- **Dependencies**: `tasksmodel.h`, `QObject`, `std::shared_ptr<TaskManager::ActivityInfo>`.
- **Integration role**: Plug-in utility object instantiated from QML/C++ to track current workspace window state.
- **Risks**: Subclassing proxy/model filter logic means upstream API/role changes can alter results without compile errors.
- **Study notes**: Confirm thread affinity and lifetime assumptions for `m_activityInfo` and signal connections.

### `sources/desktop/plasma-workspace/wallpapers/image/plugin/utils/mediaproxy.cpp`
- **Purpose**: Core resolver that converts configured wallpaper source (file/package/default) into an effective image URL and metadata/state for frontend consumption.
- **Important symbols/config**:
  - Lifecycle gating: `QQmlParserStatus` (`componentComplete`) sets `m_ready` before processing.
  - Source handling: `setSource`, default fallback `useSingleImageDefaults`, `KDirWatch` reloads.
  - Type inference: `determineProviderType` (`Image`/`Package`/`Unknown`), `determineBackgroundType` (mime + animation capability + `#day-night` fragment).
  - Theme adaptation: `slotPlasmaThemeChanged`, dark/light selection in `findPreferredImageInPackage`.
  - Package rendering paths:
    - raster/animated: direct file URL with timestamp query to force reload.
    - vector: `image://package/get?...` provider URL with size and dark-mode query args.
  - Accent extraction: metadata key `X-KDE-PlasmaImageWallpaper-AccentColor` with string/object (Dark/Light) parsing.
- **Dependencies**: Qt GUI/core (`QScreen`, `QMimeDatabase`, `QImageReader`, `QUrlQuery`, `QPalette`), KDE libs (`KPackage`, `KDirWatch`, `KIO::OpenUrlJob`, `Plasma::Theme`), local helpers (`DefaultWallpaper`, package finder, provider/background enums).
- **Integration role**: Central adapter between persisted wallpaper config and QML image presentation; emits state-change signals (`modelImageChanged`, `actualSizeChanged`, `colorSchemeChanged`, `customColorChanged`, etc.).
- **Risks**:
  - `actualSizeChanged` vs `modelImageChanged` split requires frontend to handle both correctly.
  - Timestamp query reload hack may cause unnecessary reload churn.
  - MIME/animation detection relies on suffix + plugin support; edge formats may misclassify.
  - Theme and file-watch updates can race with source changes if consumers assume strict ordering.
- **Study notes**: Map each emitted signal to frontend handlers; verify day/night fragment semantics and default-wallpaper fallback path for invalid packages.

### `sources/desktop/plasma-workspace/wallpapers/image/plugin/utils/mediaproxy.h`
- **Purpose**: Public/QML-facing contract for `MediaProxy`, including properties, signals, and invokable actions.
- **Important symbols/config**:
  - QML properties: `source`, `modelImage`, `providerType`, `backgroundType`, `targetSize`, `customColor`.
  - Invokables: `openModelImage()`, `useSingleImageDefaults()`.
  - Signals include semantic reload channels: `actualSizeChanged`, `colorSchemeChanged`, `sourceFileUpdated`.
  - Internal helpers: `isDarkColorScheme`, `getAccentColorFromMetaData`, `processSource`, `updateModelImage`.
- **Dependencies**: `QQmlParserStatus`, `KDirWatch`, local `providertype.h` and `backgroundtype.h`, forward-declared `KPackage::Package`.
- **Integration role**: Defines the dataflow contract used by QML frontend and tests (`friend class ImageFrontendTest`) for wallpaper resolution behavior.
- **Risks**:
  - Multiple closely related signals increase risk of missed UI refresh paths.
  - `source` accepts broad input forms; invalid/unsupported paths can leave `Provider::Unknown` state that callers must handle.
- **Study notes**: Build a property/signal state machine during source/theme/size transitions to validate frontend expectations.

