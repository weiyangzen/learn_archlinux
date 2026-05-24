# Research: sources/desktop/plasma-workspace/wallpapers/image/plugin/provider/wallpaperpreviewimageprovider.cpp

Source group: `group-013200-e1d27a59290e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/wallpapers/image/plugin/provider/providertype.h`
- **Purpose:** Defines a small QML-exposed enum namespace (`Provider::Type`) to classify wallpaper source types.
- **Important symbols/configuration:**
  - `Q_NAMESPACE` + `QML_ELEMENT`: exposes namespace metadata to Qt meta-object/QML.
  - `enum class Type { Unknown, Image, Package }`
  - `Q_ENUM_NS(Type)`: registers enum values for reflection/QML use.
- **Dependencies:** `qqmlintegration.h` for QML registration macros.
- **Integration role:** Shared type contract between C++ and QML for switching logic/UI by provider kind.
- **Risks:** Minimal; main risk is enum drift if QML logic assumes additional values not added here.
- **Study notes:** Find QML/C++ call sites that consume `Provider::Type` to verify `Unknown` fallback handling.

## `sources/desktop/plasma-workspace/wallpapers/image/plugin/provider/wallpaperpreviewimageprovider.cpp`
- **Purpose:** Implements async wallpaper preview generation for plain images and wallpaper packages, including composite rendering for multi-image packages (e.g., light/dark variants).
- **Important symbols/configuration:**
  - `extractImagesFromPackage(...)`: loads `Wallpaper/Images` package and collects `preferred` / `preferredDark` files after `WallpaperPackage::findPreferredImageInPackage(...)`.
  - `WallpaperPreviewImageResponse`: wraps `KIO::PreviewJob`, collects generated previews, and emits `finished()`.
  - `requestImageResponse(...)`: dispatches by id prefix:
    - `package/<path>` → package extraction + multi-part preview
    - `image/<path>` → single local file preview
    - otherwise `Q_UNREACHABLE()`.
  - Composite logic: slices image into slanted vertical regions using `QPainterPath` and overlays additional parts.
- **Dependencies:**
  - KDE: `KPackage::Package`, `KPackage::PackageLoader`, `KIO::PreviewJob`, `KFileItem`.
  - Qt: `QQuickAsyncImageProvider` flow, `QPainter`, `QPainterPath`, `QImage`, `QUrl`.
  - Internal: `"finder/packagefinder.h"` (`WallpaperPackage::findPreferredImageInPackage`).
- **Integration role:** Backend image provider used by QML image loading to render preview textures asynchronously.
- **Risks:**
  - No explicit guard for empty package extraction result; behavior relies on `KIO::filePreview` handling empty lists.
  - Duplicate URLs in `m_fileUrls` can break completion logic (`indexOf()` maps both to same index, `m_parts.size()` may never reach expected count).
  - First `failed` signal ends response immediately, so partial success paths are not used.
  - Hard `Q_UNREACHABLE()` for unknown ids makes caller contract strict.
- **Study notes:** Confirm where ids are constructed and whether duplicates/empty package results are possible; verify intended UX for mixed success/failure across multi-part previews.

## `sources/desktop/plasma-workspace/wallpapers/image/plugin/provider/wallpaperpreviewimageprovider.h`
- **Purpose:** Declares async preview response/provider classes used by Qt Quick image loading.
- **Important symbols/configuration:**
  - `WallpaperPreviewImageResponse : QQuickImageResponse`
    - Overrides `errorString()` and `textureFactory()`.
    - Slots: `onPreviewGenerated(...)`, `onPreviewFailed(...)`.
    - State: `m_previewJob`, final `m_preview`, requested source list `m_fileUrls`, part cache `m_parts`.
  - `WallpaperPreviewImageProvider : QQuickAsyncImageProvider`
    - Overrides `requestImageResponse(...)`.
- **Dependencies:** `KIO/PreviewJob`, `QQuickAsyncImageProvider`, Qt object model (`Q_OBJECT`, slots).
- **Integration role:** Public interface boundary that QML image engine calls; `.cpp` provides runtime behavior.
- **Risks:** Lifecycle correctness depends on async signal timing and ownership semantics of `QQuickImageResponse`; header itself is straightforward.
- **Study notes:** Cross-check with QML provider registration and URL scheme docs to ensure requested id format matches implementation assumptions.

