# Research: sources/desktop/plasma-workspace/wallpapers/image/imagepackage/metadata.json

Source group: `group-013171-fa531ca68399`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/wallpapers/image/imagepackage/metadata.json`

### Purpose
Defines plugin/package metadata for KDE Plasma’s built-in image wallpaper (`Id: org.kde.image`), including discovery info, UI strings, licensing, MIME handling, and shell integration hints.

### Important Symbols / Configuration
- `KPackageStructure: Plasma/Wallpaper` marks this as a wallpaper package type.
- `KPlugin.Id: org.kde.image` is the stable plugin identifier.
- `KPlugin.Name` / `Description` / `Icon` define user-visible plugin metadata.
- `KPlugin.Authors`, `License: GPLv2+`, `Website` provide attribution/legal/project metadata.
- `KPlugin.MimeTypes` lists accepted image types for plugin capability.
- Top-level `MimeType` is a semicolon list used for desktop/plugin MIME declaration.
- `X-Plasma-DropMimeTypes` defines MIME types accepted via drag-and-drop.
- `X-KDE-ParentApp: org.kde.plasmashell` scopes plugin usage to Plasma Shell.
- Large set of localized `Name[...]` and `Description[...]` keys supports i18n in plugin listings.

### Dependencies
- KDE Frameworks plugin discovery/loading (KPackage/KPlugin metadata conventions).
- Plasma Shell (`org.kde.plasmashell`) as runtime host.
- Image format support in the runtime stack for declared MIME types (JPEG/PNG/SVG/BMP/WebP/TIFF plus AVIF/GIF/HEIF in top-level/drop lists).

### Integration Role
Acts as the contract between the image wallpaper package and Plasma plugin infrastructure:
- Enables plugin registration/discovery.
- Controls how the wallpaper appears in configuration UIs.
- Declares which file types can be selected or dropped as wallpaper assets.

### Risks / Observations
- MIME declaration split is inconsistent:
  - `KPlugin.MimeTypes` omits `image/avif`, `image/gif`, `image/heif`.
  - Top-level `MimeType` and `X-Plasma-DropMimeTypes` include them.
  This can cause capability mismatches across consumers that read different fields.
- Very large translation surface increases maintenance cost and chance of stale/missing locale entries.

### Study Notes
- For behavior debugging, compare which Plasma/KPackage codepaths consume `KPlugin.MimeTypes` vs top-level `MimeType` vs `X-Plasma-DropMimeTypes`.
- Treat `org.kde.image` as the primary key when tracing runtime selection/loading.
- If adding/removing formats, update all MIME-related fields consistently to avoid divergent behavior.

