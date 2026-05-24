# Research: sources/desktop/plasma-workspace/wallpapers/image/slideshowpackage/metadata.json

Source group: `group-013202-454fe157f927`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/wallpapers/image/slideshowpackage/metadata.json`

**Purpose**
- Declares KDE Plasma wallpaper plugin metadata for the slideshow wallpaper package (`KPackageStructure: Plasma/Wallpaper`).
- Provides plugin identity, UI-facing strings, licensing, and MIME capabilities used by Plasma for discovery and integration.

**Important Symbols / Configuration**
- `KPlugin.Id`: `org.kde.slideshow` (stable plugin identifier).
- `KPlugin.Name` / `KPlugin.Description`: localized display strings for many locales.
- `KPlugin.Icon`: `folder-image` (UI icon hint).
- `KPlugin.License`: `GPLv2+`.
- `X-KDE-ParentApp`: `org.kde.plasmashell` (host app binding).
- MIME declarations appear in three places:
  - `KPlugin.MimeTypes` (jpeg/png/svg/bmp/webp/tiff)
  - top-level `MimeType` string (adds `avif`, `gif`, `heif`)
  - `X-Plasma-DropMimeTypes` array (also includes `avif`, `gif`, `heif`)

**Dependencies**
- KDE Frameworks/Plasma plugin system (`KPackage`, `KPlugin` metadata conventions).
- Plasmashell runtime (`org.kde.plasmashell`) to load and host the wallpaper plugin.
- Image format support depends on runtime/image codec availability for listed MIME types.

**Integration Role**
- Acts as the package contract between slideshow wallpaper assets/code and Plasma shell.
- Drives plugin listing/selection UX (name/description/icon), drag-and-drop acceptance (`X-Plasma-DropMimeTypes`), and content-type handling for wallpaper sources.

**Risks / Observations**
- MIME inconsistency risk: `KPlugin.MimeTypes` omits `avif`, `gif`, `heif` while top-level/drop MIME lists include them. This can cause ambiguous behavior across consumers that read different keys.
- Large i18n surface increases maintenance burden and potential translation drift.
- Empty `Category`, `Keywords`, and top-level `Keywords` reduce discoverability/filtering quality in UIs that rely on these fields.

**Study Notes**
- Verify which metadata key Plasma codepaths prioritize for type filtering (`KPlugin.MimeTypes` vs `MimeType` vs `X-Plasma-DropMimeTypes`).
- Check whether adding missing formats to `KPlugin.MimeTypes` is expected in current Plasma versions.
- Cross-read sibling wallpaper package metadata for schema consistency patterns.

