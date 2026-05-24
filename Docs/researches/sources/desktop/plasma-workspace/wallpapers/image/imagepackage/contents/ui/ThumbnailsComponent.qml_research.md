# Research: sources/desktop/plasma-workspace/wallpapers/image/imagepackage/contents/ui/ThumbnailsComponent.qml

Source group: `group-013173-b9f9f0e958dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `AddFileDialog.qml`
- **Purpose:** Runtime-created chooser dialog that switches between file-picking (`org.kde.image`) and folder-picking (`org.kde.slideshow`) flows, then commits additions into `imageWallpaper`.
- **Important symbols/config:** `Loader sourceComponent`, `onAccepted/onRejected`, `imageWallpaper.addUsersWallpaper()`, `imageWallpaper.addSlidePath()`, `imageWallpaper.lastFolder`, `root.wallpaperBrowseCompleted()`, `root.configurationChanged()`.
- **Dependencies:** `QtQuick.Dialogs` (`FileDialog`, `FolderDialog`), external context objects `configDialog`, `imageWallpaper`, `root`.
- **Integration role:** Called from config UI (`openChooserDialog`) as an ephemeral object; drives “Add…” action behavior and post-add refresh signaling.
- **Risks:** Type-branching via `instanceof` is brittle if dialog types change; `added |= ...` relies on JS coercion; immediate `dialogLoader.destroy()` can hide errors if async operations were introduced later.
- **Study notes:** Track the lifecycle pattern: `config.qml` creates this component, this component emits root signals, `ThumbnailsComponent` listens and repositions selection.

### `ImageStackView.qml`
- **Purpose:** Core wallpaper renderer stack that loads correct media component (static, animated, day/night), swaps items with transitions, and manages fallback behavior.
- **Important symbols/config:** `createBackgroundComponent()`, `loadImage()`, `pendingImage`, `doesSkipAnimation`, `replaceWhenLoaded()`, `mediaProxy.backgroundType/providerType`, `mediaProxy.useSingleImageDefaults()`, accent-color update on `StackView.onActivated`.
- **Dependencies:** `QQC2.StackView`, `Wallpaper.MediaProxy`, component files under `mediacomponent/*`, `Kirigami.Units`, `wallpaperInterface`.
- **Integration role:** Used by `main.qml` as the visual engine; reacts to config and source changes from backend and keeps transition/loading state consistent.
- **Risks:** Reentrancy/race around `pendingImage` during rapid source changes; fallback to defaults may mask root-cause config/backend issues; lifecycle hooks (`onDeactivated/onRemoved`) require careful memory management.
- **Study notes:** Bug references (`456189`, `454908`) explain why deferred replacement and explicit accent refresh exist; preserve these invariants when refactoring.

### `ThumbnailsComponent.qml`
- **Purpose:** Thumbnail browser for image/slideshow selection with toolbar actions (add/get-new/select-all/select-none) and sorted model proxy.
- **Important symbols/config:** `imageModel` switch, `KSortFilterProxyModel.indexOf/openContainingFolder`, `Connections` on `imageWallpaper.loading` and `root.wallpaperBrowseCompleted`, `wallpapersGrid.resetCurrentIndex()`, adaptive `implicitCellWidth/Height`.
- **Dependencies:** `KCM.GridView`, `Kirigami` actions/header/theme, `NewStuff.Action`, `KItemModels.KSortFilterProxyModel`, external `configDialog`, `imageWallpaper`, config props (`cfg_Image`, `cfg_Color`).
- **Integration role:** Loaded by `config.qml` `Loader`; bridges backend model state to interactive grid delegates (`WallpaperDelegate.qml`).
- **Risks:** Assumes model APIs (`indexOf`, `openContainingFolder`, selection methods) exist on both modes; async model population can cause index edge cases; screen-size-derived preview sizing may vary sharply on unusual aspect ratios.
- **Study notes:** Selection state refresh is intentionally tied to backend `loading` completion and post-browse signal to avoid stale currentIndex bugs.

### `WallpaperDelegate.qml`
- **Purpose:** Per-thumbnail tile handling preview rendering, slide checkbox behavior, and per-item actions (open folder, restore, remove).
- **Important symbols/config:** `key/selectors`, `model.pendingDeletion`, action list, remove flow with `root.configurationChanged()`, `previewImage` + optional `FastBlur`, slideshow `CheckBox`, `onClicked` dual behavior (single image select vs slideshow toggle).
- **Dependencies:** `KCM.GridDelegate`, `Kirigami.Action`, `Qt5Compat.GraphicalEffects.FastBlur`, parent-provided globals (`imageModel`, `wallpapersGrid`, `configDialog`, `root`, config vars).
- **Integration role:** Delegate used by `ThumbnailsComponent` grid to mutate model and config through user interactions.
- **Risks:** `scale: index, 1` workaround is non-obvious and fragile; `itemAtIndex(newIndex).clicked()` can fail if item not instantiated/reused yet; strong reliance on ambient IDs from outer component scope.
- **Study notes:** Pending-deletion is a soft-delete UX until `saveConfig()` commits model deletion in `config.qml`.

### `config.qml`
- **Purpose:** Full configuration UI/controller for both wallpaper modes; owns config bindings, backend instance, dialog launching, drag-drop, and dynamic loader of mode-specific thumbnail/slideshow panels.
- **Important symbols/config:** `cfg_*` mirror properties/defaults, `saveConfig()`, `openChooserDialog()`, `selectWallpaper()`, `selectDynamicMode()`, `PlasmaWallpaper.ImageBackend` (`renderingMode`, `targetSize`, `dynamicMode`), `Binding on cfg_Image` for slideshow dirty-state control, `thumbnailsLoader.loadWallpaper()`.
- **Dependencies:** QtQuick Controls/Layout, KDE modules (`KCM`, `Kirigami`, `KConfig`, `NewStuff`, `KQuickControls`), `AddFileDialog.qml`, `ThumbnailsComponent.qml`, `SlideshowComponent.qml`, `appearanceRoot` contract.
- **Integration role:** Main KCM/config-dialog entrypoint coordinating UI state and backend state; emits signals consumed by subcomponents (`wallpaperBrowseCompleted`, `configurationChanged`).
- **Risks:** Several `onCfg_*Changed` handlers guard with truthy checks (`if (cfg_SlideshowMode)`) that may skip valid zero/false values; temporary `PreviewImage="null"` sentinel is stringly-typed; dynamic `Qt.createComponent(...).createObject(...).destroy()` sequence is subtle and easy to misuse.
- **Study notes:** Understand dual-mode behavior first (`org.kde.image` vs `org.kde.slideshow`); many branches and bindings are mode-gated.

### `main.qml`
- **Purpose:** Runtime wallpaper item root for plasmashell: handles drag-and-drop ingestion, contextual slideshow actions, backend wiring, and display stack setup.
- **Important symbols/config:** `onOpenUrlRequested`, conditional `contextualActions`, quit/destruction `writeConfig()`, `ImageStackView` binding for `source`, nested `Wallpaper.ImageBackend` with `configMap` and slideshow params, `writeImageConfig()` C++ bridge hook.
- **Dependencies:** `WallpaperItem`, `PlasmaCore.Action`, `Wallpaper.ImageBackend`, `ImageStackView.qml`, global `root.configuration`.
- **Integration role:** Production runtime counterpart to `config.qml`; consumes persisted config and drives actual wallpaper rendering/rotation behavior.
- **Risks:** Multiple write points to config (`drop`, `aboutToQuit`, `onDestruction`) can create timing-sensitive persistence behavior; `PreviewImage` sentinel flow must stay consistent with config-side logic; plugin-name branching is pervasive and easy to regress.
- **Study notes:** Source selection precedence (`slideshow image` > `PreviewImage` > `Image`) is key to understanding preview-vs-committed behavior.

