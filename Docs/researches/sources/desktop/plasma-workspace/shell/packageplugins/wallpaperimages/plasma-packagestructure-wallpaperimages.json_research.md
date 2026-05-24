# Research: sources/desktop/plasma-workspace/shell/packageplugins/wallpaperimages/plasma-packagestructure-wallpaperimages.json

Source group: `group-013145-ce6dd42f6d86`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/shell/packageplugins/wallpaperimages/plasma-packagestructure-wallpaperimages.json`

**Purpose**
- Plugin metadata that registers a `KPackageStructure` named `Wallpaper/Images` for Plasma Shell.

**Important symbols/config**
- `KPackageStructure: "Wallpaper/Images"`: binds this JSON to the C++ package-structure plugin class.
- `X-KDE-ParentApp: "org.kde.plasmashell"`: scopes intended host app to Plasma Shell.

**Dependencies**
- KDE plugin loading via `K_PLUGIN_CLASS_WITH_JSON` in the paired C++ file.
- Plasma package system (`KPackage`) recognizing this structure id.

**Integration role**
- Acts as the declarative entry point so Plasma can discover and instantiate `WallpaperPackage`.

**Risks**
- If structure name mismatches expected identifiers, wallpaper packages won’t resolve correctly.
- Parent app scoping can prevent loading in other tools/tests if they rely on host checks.

**Study notes**
- Confirm where `"Wallpaper/Images"` is referenced in Plasma wallpaper selection/loading paths.
- Check whether additional metadata keys are supported for capability flags.

---

### `sources/desktop/plasma-workspace/shell/packageplugins/wallpaperimages/wallpaperpackage.cpp`

**Purpose**
- Implements a `KPackage::PackageStructure` for image-based wallpapers, supporting both full wallpaper packages and direct single-image paths.

**Important symbols/config**
- `WallpaperPackage : KPackage::PackageStructure`: core plugin class.
- `initPackage(...)`:
  - Defines directories: `images`, optional `images_dark`.
  - Allowed MIME types: avif/bmp/gif/heif/jpeg/jpg/png/svg/tiff/webp.
  - Marks `images` required, `images_dark` optional.
  - Adds `screenshot` file definition (`screenshot.png`).
  - `setAllowExternalPaths(true)` allows non-package filesystem paths.
- `pathChanged(...)`:
  - Uses static `guard` to avoid recursion/re-entrancy.
  - Detects whether path is directory (`full package`) vs file (`single image`).
  - Resets `preferred`/`preferredDark` definitions each change.
  - Full package: requires `images`, sets contents prefix to `contents/`.
  - Single file: sets `screenshot`, `preferred`, `preferredDark` to that filename, clears prefix paths, repoints package path to parent directory.
- `K_PLUGIN_CLASS_WITH_JSON(..., "plasma-packagestructure-wallpaperimages.json")`: runtime plugin registration.

**Dependencies**
- KDE Frameworks: `KPackage::PackageStructure`, plugin macros.
- Qt Core: `QDir`, `QFileInfo`, `QFile`, `QStringList`.
- Metadata behavior note in comment: accent override via `X-KDE-PlasmaImageWallpaper-AccentColor` (consumed elsewhere).

**Integration role**
- Normalizes wallpaper inputs so downstream wallpaper UI/renderer can treat package folders and raw image files through one package abstraction.
- Enables dark variant directory (`images_dark`) and “preferred” image selection mapping.

**Risks**
- `static bool guard` is function-wide and not thread-safe; concurrent calls could interfere.
- Rewriting path/definitions dynamically may be fragile if callers assume stable package schema.
- `setAllowExternalPaths(true)` broadens path surface; correctness/security depends on upstream path validation.
- Single-file mode sets `preferredDark` same as light image, so no true dark fallback unless packaged.

**Study notes**
- Verify call chain that triggers `pathChanged` and whether it can run cross-thread.
- Trace consumers of `preferred`/`preferredDark` to understand selection precedence.
- Check how `X-KDE-PlasmaImageWallpaper-AccentColor` is parsed and applied relative to image analysis-based accent extraction.

