# Research: sources/desktop/plasma-workspace/wallpapers/image/imagepackage/contents/ui/mediacomponent/AnimatedImageComponent.qml

Source group: `group-013174-6895acaf64dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `AnimatedImageComponent.qml`
- **Purpose:** Animated wallpaper renderer built on `BaseMediaComponent`; supports optional blur background and auto-pausing when windows are maximized.
- **Important symbols/config:**
  - `desktopRect`: derives current window geometry.
  - `status` alias to `mainImage.status`.
  - `forceImageAnimation`: override to keep animation running.
  - `paused`: `true` when not forced, a maximized window exists, and desktop is not being shown.
- **Dependencies:**
  - `QtQuick` `AnimatedImage`.
  - `org.kde.plasma.wallpapers.image` (`MaximizedWindowMonitor`).
  - `org.kde.kwindowsystem` (`KWindowSystem.showingDesktop`).
- **Integration role:** One media backend for image wallpaper package; plugs into shared blur pipeline via `blurSource: blurLoader.item`.
- **Risks:**
  - Pause logic depends on compositor/window-state signals correctness.
  - `cache: false` may increase decode/load cost for large GIF/WebP animations.
- **Study notes:** Compare behavior with static/day-night components for consistent `fillMode`, `sourceSize`, and blur source handling.

### `BaseMediaComponent.qml`
- **Purpose:** Shared base container for wallpaper media components; centralizes background color, blur eligibility, and blur layer loading.
- **Important symbols/config:**
  - Required inputs: `source`, `sourceSize`.
  - `blurEnabled`: only true when `blur` is enabled and `fillMode` is `PreserveAspectFit` or `Pad`.
  - `blurSource`: item reference consumed by `BlurComponent.qml`.
  - `layer.enabled`: disabled while active/deactivating in `StackView`.
- **Dependencies:** `QtQuick`, `QtQuick.Controls` (`StackView` status checks).
- **Integration role:** Normalizes behavior for static/animated/day-night renderers and hosts shared blur loader.
- **Risks:**
  - Assumes parent context where `StackView.status` exists/behaves as expected.
  - Blur gating by fill mode may surprise callers expecting blur in crop modes.
- **Study notes:** Key abstraction boundary; most media-specific files only provide main visual item + blur source item.

### `BlurComponent.qml`
- **Purpose:** Isolated blur effect implementation loaded conditionally to prevent hard failure when effect module is unavailable.
- **Important symbols/config:** `FastBlur { source: backgroundColor.blurSource; radius: 32 }`.
- **Dependencies:** `Qt5Compat.GraphicalEffects`.
- **Integration role:** Loaded by `BaseMediaComponent` `Loader`; consumes `backgroundColor` id from base scope.
- **Risks:**
  - Explicit TODO indicates Qt6 migration debt (`Qt5Compat.GraphicalEffects` compatibility path).
  - Coupled to lexical id `backgroundColor`; reuse outside base context will break.
- **Study notes:** Loader indirection is a defensive compatibility strategy to avoid blank wallpapers.

### `DayNightComponent.qml`
- **Purpose:** Day/night wallpaper wrapper that renders blended snapshot states and persists dark/light scheduler state.
- **Important symbols/config:**
  - `status` alias to `dayNightView.status`.
  - `DayNightWallpaper.initialState` from `configuration.DarkLightScheduleState`.
  - `onStateChanged`: writes updated state back via `configuration.writeConfig()`.
- **Dependencies:** `QtQuick`, `org.kde.plasma.wallpapers.image` (`DayNightView`, `DayNightWallpaper`).
- **Integration role:** Specialized media component parallel to static/animated variants, with blur sourced from current snapshot bottom image.
- **Risks:**
  - Runtime dependency on external `configuration` object contract.
  - Frequent state persistence could cause extra config writes if state toggles often.
- **Study notes:** Bridges scheduling/state machine (`DayNightWallpaper`) to visual transition layer (`DayNightView`).

### `DayNightImage.qml`
- **Purpose:** Two-layer image compositor for day/night transitions; crossfades top image over bottom image using reusable transient image slots.
- **Important symbols/config:**
  - Inputs: `bottomUrl`, `topUrl`, `blendFactor`, `fillMode`.
  - Computed `status` merges child image statuses.
  - `sync()` chooses current/next slot and assigns sources.
  - `commit()` sets z-order and opacity (`nextItem.opacity = blendFactor`).
- **Dependencies:** `QtQuick`, `Wallpaper.TransientImage`.
- **Integration role:** Leaf visual primitive instantiated by `DayNightView`; supports incremental source/blend updates without recreating both images each tick.
- **Risks:**
  - State logic depends on source URL matching; unexpected empty/duplicate URLs could confuse current/next selection.
  - `Qt.callLater(sync)` batches updates but can mask ordering bugs if many rapid property changes occur.
- **Study notes:** Good example of minimizing allocations by reusing two persistent image items.

### `DayNightView.qml`
- **Purpose:** Transition controller using `StackView` to swap `DayNightImage` instances when snapshots are disjoint, otherwise update existing item in place.
- **Important symbols/config:**
  - `snapshot`, `fillMode`, `nextItem`, derived `status`.
  - `reset()`: create new `DayNightImage`.
  - `tryReset()`: choose full reset vs in-place update using `snapshot.disjoint`.
  - `commit()`: waits for load completion before `replace(...)`.
  - `replaceEnter/replaceExit` transitions tuned by `Kirigami.Units.veryLongDuration`.
- **Dependencies:** `QtQuick`, `QtQuick.Controls` (`StackView`), `org.kde.kirigami`.
- **Integration role:** Orchestrates smooth day/night visual updates and defers swap until assets are ready.
- **Risks:**
  - Signal connect/disconnect correctness is critical; leaks/double-calls possible if lifecycle edge cases occur.
  - `PauseAnimation` timing hack (`+500`) is heuristic and may still race on slow systems.
- **Study notes:** `snapshot.disjoint` is the key semantic flag controlling expensive full replacement vs lightweight property update.

### `StaticImageComponent.qml`
- **Purpose:** Non-animated wallpaper renderer with shared blur pipeline.
- **Important symbols/config:**
  - `status` alias to `mainImage.status`.
  - Main renderer: `Wallpaper.TransientImage` bound to `fillMode`/`source`.
  - Blur loader uses hidden `Image` sourced from `mainImage.source`.
- **Dependencies:** `QtQuick`, `org.kde.plasma.wallpapers.image` (`TransientImage`).
- **Integration role:** Baseline/simple media component; likely default path for regular image wallpapers.
- **Risks:**
  - `cache: false` in blur source image can increase repeated decode pressure.
  - Uses `mainImage.sourceSize` for blur source; correctness depends on `TransientImage` exposing expected size semantics.
- **Study notes:** Structure mirrors animated component closely, easing maintenance across media types.

