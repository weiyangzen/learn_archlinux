# Research: sources/desktop/plasma-workspace/wallpapers/image/plugin/model/abstractimagelistmodel.cpp

Source group: `group-013199-b6d1be9c254d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/wallpapers/image/plugin/model/abstractimagelistmodel.cpp`
- **Purpose:** Implements shared base behavior for wallpaper list models: role naming, `count` plumbing, load/reload state setup, and async media metadata fetch.
- **Important symbols/config:** `roleNames()`, `load()`, `reload()`, `asyncGetMediaMetadata()`, compile-time gate `HAVE_KExiv2`.
- **Dependencies:** `QtConcurrent`, `MediaMetadata::read` (`../finder/mediametadatafinder.h`), `QPersistentModelIndex`, bindable property API.
- **Integration role:** Supplies common role contract and metadata caching used by both file-based and package-based models.
- **Risks:** Async metadata map `m_sizeJobsUrls` is keyed by path (single in-flight index per path); `const_cast` inside `const data()` path is intentional but fragile; no explicit cancellation if model content changes while jobs run.
- **Study notes:** Metadata updates emit `dataChanged` only for roles actually filled (`DisplayRole`, `AuthorRole`), reducing UI churn.

### FILE: `sources/desktop/plasma-workspace/wallpapers/image/plugin/model/abstractimagelistmodel.h`
- **Purpose:** Declares abstract base model API for wallpaper sources.
- **Important symbols/config:** `Q_PROPERTY(count)`, pure virtuals `indexOf`, `effectiveSource`, `addBackground`, `removeBackground`; `loaded(AbstractImageListModel*)` signal; bindable `m_usedInConfig`.
- **Dependencies:** `QAbstractListModel`, `QBindable`, `ImageRoles`.
- **Integration role:** Common interface consumed by `ImageProxyModel`; shared caches/state (`m_backgroundTitleCache`, `m_backgroundAuthorCache`, pending deletion/removable lists).
- **Risks:** Shared mutable caches/maps are used by async flows; callers must respect model lifetime and row/index validity assumptions.
- **Study notes:** `friend class ImageProxyModel` exists specifically for direct access to removable wallpaper tracking.

### FILE: `sources/desktop/plasma-workspace/wallpapers/image/plugin/model/imagelistmodel.cpp`
- **Purpose:** Concrete model for standalone image/video wallpaper files (non-KPackage entries).
- **Important symbols/config:** `m_data` storage; `data()` roles (`Display`, `Preview`, `Author`, `Source`, `Removable`, `PendingDeletion`, `Selectors`); async finder `ImageWallpaper::findAll`; suffix gate `isAcceptableSuffix`.
- **Dependencies:** `QtConcurrent`, finder utilities, `QStandardPaths`, filesystem APIs.
- **Integration role:** One half of the aggregated source set in `ImageProxyModel`; supports add/remove and pending-deletion toggling.
- **Risks:** `roleNames()` from base advertises `Qt::DecorationRole` and `ToggleRole`, but this `data()` switch does not handle them and ends with `Q_UNREACHABLE()` (potential hard failure if requested); synchronous file deletion in `removeBackground()` can block UI for slow IO.
- **Study notes:** In “used in config” mode inserts at top; slideshow mode appends to preserve random order behavior.

### FILE: `sources/desktop/plasma-workspace/wallpapers/image/plugin/model/imagelistmodel.h`
- **Purpose:** Declares file-backed wallpaper list model.
- **Important symbols/config:** Overrides for row/data/edit/load/index/effectiveSource and add/remove slots.
- **Dependencies:** Inherits `AbstractImageListModel`; internal data is `QStringList m_data`.
- **Integration role:** Injected into `ImageProxyModel` as the regular-image source table.
- **Risks:** None beyond implementation-level concerns.
- **Study notes:** Minimal surface; behavior is almost entirely in the `.cpp`.

### FILE: `sources/desktop/plasma-workspace/wallpapers/image/plugin/model/imageproxymodel.cpp`
- **Purpose:** Aggregates `ImageListModel` + `PackageListModel`, manages persistence (`plasmarc`), and live filesystem tracking via `KDirWatch`.
- **Important symbols/config:** `indexOf()`, `loading()` bindable, `reload()`, `addBackground()`, `removeBackground()`, `commitAddition()`, `commitDeletion()`, `setupDirWatch()`, `slotDirWatchCreated/Deleted`.
- **Dependencies:** `QConcatenateTablesProxyModel`, `KConfigGroup/KSharedConfig`, `KDirWatch`, `KIO::highlightInFileManager`, suffix checker.
- **Integration role:** Primary model exposed upward (likely to QML/UI), unifying two source types and coordinating config + watch updates.
- **Risks:** `slotHandleLoaded()` disconnects `loaded` signals after first load; `reload()` resets `m_loaded` but does not reconnect, so loading-state updates may break on subsequent reloads; config cleanup normalizes `file://` prefixes ad hoc, implying mixed stored formats.
- **Study notes:** Smart path handling avoids removing direct watch entries when parent directories are already watched (`isChildItem` guard).

### FILE: `sources/desktop/plasma-workspace/wallpapers/image/plugin/model/imageproxymodel.h`
- **Purpose:** Declares aggregate proxy model API for wallpaper operations and state.
- **Important symbols/config:** `Q_PROPERTY(count)`, `loadingChanged`, invokables for reload/add/commit/open folder, bindables `m_loaded`, `m_loading`, `m_targetSize`.
- **Dependencies:** `QConcatenateTablesProxyModel`, `KDirWatch`, `ImageRoles`.
- **Integration role:** External-facing control point for wallpaper list mutation and commit workflow.
- **Risks:** Correctness of loading-state contract depends on signal lifecycle in implementation.
- **Study notes:** `removeBackground` is intentionally non-`Q_INVOKABLE`, suggesting internal use versus UI-triggered commit flow.

### FILE: `sources/desktop/plasma-workspace/wallpapers/image/plugin/model/imageroles.h`
- **Purpose:** Central role enum shared across all wallpaper models.
- **Important symbols/config:** `RoleType` starting at `Qt::UserRole`: `AuthorRole`, `PreviewRole`, `SourceRole`, `RemovableRole`, `PendingDeletionRole`, `ToggleRole`, `SelectorsRole`.
- **Dependencies:** Qt metaobject enum exposure (`Q_GADGET`, `Q_ENUM`).
- **Integration role:** Ensures consistent role IDs between source models and proxy model.
- **Risks:** If roleNames/data switches drift from this enum, runtime role queries can fail hard (`Q_UNREACHABLE` sites).
- **Study notes:** `ToggleRole` is documented for slideshow model, not implemented in these specific classes.

### FILE: `sources/desktop/plasma-workspace/wallpapers/image/plugin/model/packagelistmodel.cpp`
- **Purpose:** Concrete model for KPackage wallpaper directories.
- **Important symbols/config:** `QList<WallpaperPackage> m_packages`; `WallpaperPackage::findAll/from/findPreferredImageInPackage`; dark-mode selection via palette gray check and `preferredDark`.
- **Dependencies:** `KPackage`, `KAboutData` metadata authors, `QtConcurrent`, filesystem utilities.
- **Integration role:** Package-backed counterpart to `ImageListModel`, merged by `ImageProxyModel`.
- **Risks:** Same role-switch gap risk as image model (`DecorationRole`/`ToggleRole` absent with `Q_UNREACHABLE()` default); recursive directory removal on UI path may be expensive.
- **Study notes:** `indexOf()` normalizes trailing separator to match package paths consistently.

### FILE: `sources/desktop/plasma-workspace/wallpapers/image/plugin/model/packagelistmodel.h`
- **Purpose:** Declares KPackage-backed wallpaper model.
- **Important symbols/config:** Overrides for model operations and add/remove slots; stores `QList<WallpaperPackage>`.
- **Dependencies:** `AbstractImageListModel`, `finder/packagefinder.h` (for `WallpaperPackage` type).
- **Integration role:** Source model used by proxy for package wallpapers and selector metadata.
- **Risks:** Header couples model layer to finder/package representation type.
- **Study notes:** API mirrors `ImageListModel`, enabling uniform handling in proxy code.

