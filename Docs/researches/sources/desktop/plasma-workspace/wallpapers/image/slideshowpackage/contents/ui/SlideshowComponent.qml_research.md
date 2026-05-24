# Research: sources/desktop/plasma-workspace/wallpapers/image/slideshowpackage/contents/ui/SlideshowComponent.qml

Source group: `group-013204-8c4f3172fd26`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/wallpapers/image/slideshowpackage/contents/ui/SlideshowComponent.qml`

**Purpose**
- Implements the slideshow-specific settings UI for the Plasma image wallpaper KCM.
- Lets users configure slideshow ordering, interval, and source folders, then loads thumbnail preview UI (`ThumbnailsComponent.qml`).

**Important symbols / configuration**
- `cfg_SlideInterval`, `cfg_SlideIntervalDefault`: core timing setting (seconds), split into `hoursIntervalValue`, `minutesIntervalValue`, `secondsIntervalValue` for 3 spin boxes.
- `cfg_SlideshowMode`, `cfg_SlideshowModeDefault`: selected ordering mode from `PlasmaWallpaper.SortingMode` enum.
- `cfg_SlideshowFoldersFirst`, `cfg_SlideshowFoldersFirstDefault`: folder grouping toggle.
- `configuration: wallpaper.configuration`: reads persisted wallpaper config (notably `configuration.SlideshowMode` in `setMethod()`).
- `imageWallpaper.slidePaths`: folder list model shown in `ListView`.
- `imageWallpaper.removeSlidePath(...)` and `root.openChooserDialog()`: folder management actions.
- `screenSize`: passed into `ThumbnailsComponent.qml` via `Loader.setSource(...)`.
- `KCM.SettingHighlighter`: marks controls differing from defaults.

**Dependencies**
- QML modules: `QtQuick`, `QtQuick.Controls` (`QQC2`), `QtQuick.Layouts`.
- KDE modules: `org.kde.kcmutils` (`KCM`), `org.kde.kirigami`, `org.kde.plasma.wallpapers.image` (`PlasmaWallpaper`).
- External context assumptions:
  - ancestor `appearanceRoot` with `parentLayout` (explicitly documented in file header comment),
  - `root`, `wallpaper`, and `imageWallpaper` objects/properties injected by surrounding package.

**Integration role**
- Acts as the left-side configuration/editor pane in slideshow wallpaper settings.
- Coordinates with thumbnail component (loaded on the right) through shared `screenSize` and likely shared wallpaper state.
- Bridges user input controls to config keys (`cfg_*`) expected by Plasma wallpaper configuration plumbing.

**Risks / edge cases**
- Interval bounds allow `minutesInterval.to` and `secondsInterval.to` up to `60` (not typical `59`), which may permit atypical values.
- `secondsInterval.from` enforces minimum `1` only when hour and minute are zero, preventing total interval `0`; behavior relies on computed properties staying in sync.
- `setMethod()` matches `configuration.SlideshowMode`; if config value is unknown, combo box remains default index.
- Path parsing in delegate (`replace/split`) is string-based and assumes slash-separated paths.
- File depends on injected globals (`root`, `imageWallpaper`, `wallpaper`, `appearanceRoot`); missing context will break runtime behavior.

**Study notes**
- Good example of QML config binding pattern where UI decomposes a single persisted scalar (`cfg_SlideInterval`) into multiple controls and recomposes on change.
- Shows KDE KCM UX conventions: `Kirigami.FormLayout`, inline headers/actions, placeholder messaging, and per-setting change highlighting.
- Useful file to trace alongside `ThumbnailsComponent.qml` and parent package root to understand full slideshow settings flow and object injection points.

