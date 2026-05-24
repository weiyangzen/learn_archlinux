# Research: sources/desktop/plasma-workspace/wallpapers/image/plugin/finder/mediametadatafinder.cpp

Source group: `group-013198-4090f5680cd9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/wallpapers/image/plugin/finder/findsymlinktarget.h`
- **Purpose:** Resolves symlink chains to a concrete `QFileInfo` target, with loop/abuse protection.
- **Important symbols/config:**
  - `findSymlinkTarget(const QFileInfo &info)`:
    - Returns input unchanged if not a symlink.
    - Follows `symLinkTarget()` up to 10 hops.
    - If still a symlink after 10 hops, returns original `info` (fallback safety).
- **Dependencies:** Qt `QFileInfo`.
- **Integration role:** Shared helper used by finders to normalize paths before dedupe/filtering and avoid repeated symlink traversal logic.
- **Risks:**
  - Hard cap `10` may fail to resolve deep but valid chains.
  - Returns original path on unresolved chain, so callers may still see symlink paths.
  - No explicit broken-link check inside loop (handled indirectly by caller checks).
- **Study notes:** This is a defensive utility against symlink cycles; behavior on overflow is “fail-safe, do not trust traversal result”.

### `sources/desktop/plasma-workspace/wallpapers/image/plugin/finder/imagefinder.cpp`
- **Purpose:** Recursively finds standalone wallpaper image files from search roots.
- **Important symbols/config:**
  - `ImageWallpaper::findAll(const QStringList &searchPaths)`.
  - Uses `QDir` filters: `AllDirs | Files | Readable | NoDotAndDotDot`.
  - Name filters come from `suffixes()` (glob patterns from `QImageReader` support).
  - `filterCondition` excludes:
    - basename `screenshot`
    - paths containing `contents/images/` or `contents/images_dark/` (package internals).
  - BFS-like traversal via `visitQueue`; dedupe via `removeDuplicates()`.
- **Dependencies:** Qt `QDir`, `QFileInfo`, `QImageReader` (indirect via suffix helpers), local `findsymlinktarget.h`, `suffixcheck.h`.
- **Integration role:** Supplies raw image candidates (non-package wallpapers) for the image wallpaper plugin.
- **Risks:**
  - `visitQueue.contains()` is linear; large trees can be costly.
  - Path substring filters are heuristic and may exclude legit files with matching segments.
  - Excludes symlinked files (`!isSymLink()`), potentially skipping intentional setups.
- **Study notes:** Traversal intentionally avoids package image dirs to prevent double-counting with package-based discovery.

### `sources/desktop/plasma-workspace/wallpapers/image/plugin/finder/imagefinder.h`
- **Purpose:** Declares static image discovery API.
- **Important symbols/config:**
  - `class ImageWallpaper`
  - `static QStringList findAll(const QStringList &searchPaths);`
- **Dependencies:** Qt `QString`/`QStringList` types.
- **Integration role:** Minimal interface boundary for standalone image scanning implementation.
- **Risks:** None in header itself; behavior complexity lives in `.cpp`.
- **Study notes:** Class is namespace-like (no state, static method only).

### `sources/desktop/plasma-workspace/wallpapers/image/plugin/finder/mediametadatafinder.cpp`
- **Purpose:** Extracts optional metadata (title/author) from image EXIF when KExiv2 is available.
- **Important symbols/config:**
  - Compile-time guard: `#if HAVE_KExiv2` from `config-KExiv2.h`.
  - `MediaMetadata::read(const QString &path)`.
  - Title fallback order: `Exif.Image.XPTitle` -> `Exif.Image.DocumentName`.
  - Author fallback order: `Exif.Image.Artist` -> `Exif.Image.XPAuthor` -> `Exif.Image.Copyright`.
  - Uses `QString::fromUtf8(...).chopped(min(size,1))` to trim trailing null byte.
- **Dependencies:** Optional `KExiv2`, Qt string/bytearray utilities.
- **Integration role:** Enriches wallpaper entries with human-readable attribution metadata.
- **Risks:**
  - If `HAVE_KExiv2` is false, always returns empty metadata.
  - UTF-8 decode assumption may not match all EXIF encodings.
  - `chopped(1)` pattern assumes null-termination quirks.
- **Study notes:** Good example of graceful optional feature: API remains stable, data may be empty.

### `sources/desktop/plasma-workspace/wallpapers/image/plugin/finder/mediametadatafinder.h`
- **Purpose:** Declares lightweight metadata container and read API.
- **Important symbols/config:**
  - `struct MediaMetadata { QString title; QString author; static MediaMetadata read(const QString &path); }`
- **Dependencies:** Qt `QString` (and `QSize` include appears unused here).
- **Integration role:** Data contract between metadata extraction and consumers/UI layers.
- **Risks:** Unused include (`QSize`) may be minor maintenance noise.
- **Study notes:** Plain-value struct keeps callsites simple; no error channel beyond empty fields.

### `sources/desktop/plasma-workspace/wallpapers/image/plugin/finder/packagefinder.cpp`
- **Purpose:** Discovers KPackage-based wallpapers and selects preferred resolution variants.
- **Important symbols/config:**
  - `WallpaperPackage` ctor/accessors for `KPackage::Package` + `selectors`.
  - `distance(size, desired)`: scoring function; penalizes aspect ratio mismatch heavily and upscaling extra.
  - `resSize(QStringView)`: parses `WIDTHxHEIGHT` from filename base.
  - `isDayNightSupported(light,dark)`: disables day-night selector for animated images.
  - `from(filePath/package)`: validates package + metadata, checks `images` and optional `images_dark`, sets selectors:
    - `"dark-light"` when dark set exists
    - `"day-night"` when both first images are non-animated
  - `findAll(paths)`: recursive directory walk, package detection by `metadata.desktop|metadata.json`, symlink normalization.
  - `findPreferredImageInPackage(package,targetSize)`: sets `preferred` and optional `preferredDark` file definitions.
- **Dependencies:** Qt (`QDir`, `QFileInfo`, `QImageReader`, `QSize`), `KPackage::PackageLoader`, local suffix/symlink helpers, STL `<limits>`, `std::optional`.
- **Integration role:** Core package pipeline for wallpaper discovery, mode capability signaling, and resolution-specific asset selection.
- **Risks:**
  - Uses `imageFiles.first()` / `darkImageFiles.first()` for animation check; first entry may not represent full set behavior.
  - Folder dedupe via `QStringList::contains` is linear.
  - Metadata-file presence is used as package precheck; nonstandard layouts may be skipped.
  - Preferred image selection depends on filename encoding of resolution (`WxH`), not actual image dimensions.
- **Study notes:** Combines discovery + policy: selection heuristics are filename-driven and optimized for Plasma wallpaper package conventions.

### `sources/desktop/plasma-workspace/wallpapers/image/plugin/finder/packagefinder.h`
- **Purpose:** Public API for KPackage wallpaper abstraction and discovery utilities.
- **Important symbols/config:**
  - `class WallpaperPackage` with:
    - `from(...)`, `findAll(...)`, `findPreferredImageInPackage(...)`
    - selector semantics documented (`dark-light`, `day-night`)
    - note about crossfade control via metadata key `X-KDE-CrossFade: false`.
- **Dependencies:** `QSize`, `KPackage::Package`, `std::optional`/`QList`/`QStringList` via transitive includes.
- **Integration role:** Entry point for package-aware wallpaper handling in plugin code.
- **Risks:** Header comments describe runtime behavior contracts; drift risk if implementation changes without doc updates.
- **Study notes:** Selector model is central for UI/runtime mode toggles tied to theme/time.

### `sources/desktop/plasma-workspace/wallpapers/image/plugin/finder/suffixcheck.cpp`
- **Purpose:** Builds and caches the set of acceptable image filename patterns based on Qt-supported MIME types.
- **Important symbols/config:**
  - Global statics: `s_suffixes`, `s_onceFlag` (`constinit` + `std::once_flag`).
  - `fillSuffixes()`:
    - Reads `QImageReader::supportedMimeTypes()`.
    - Resolves MIME via `QMimeDatabase`.
    - Collects `globPatterns()` into `QSet`.
  - `suffixes()`: one-time init, returns cached glob patterns.
  - `isAcceptableSuffix(QString &&suffix)`: checks for `"*.<suffix>"` in cached glob list.
- **Dependencies:** Qt `QImageReader`, `QMimeDatabase`, `QSet`; C++ `<mutex>`.
- **Integration role:** Shared format gate for both raw image finder and package finder.
- **Risks:**
  - Name `suffixes()` is misleading (returns glob patterns, not plain suffixes).
  - `QStringList::contains` is linear; acceptable for small lists but still repeated.
  - MIME glob patterns may include nontrivial forms beyond `*.<ext>`.
- **Study notes:** Thread-safe lazy initialization avoids repeated MIME database scans.

### `sources/desktop/plasma-workspace/wallpapers/image/plugin/finder/suffixcheck.h`
- **Purpose:** Declares globally shared image-format filter API.
- **Important symbols/config:**
  - `const QStringList &suffixes();`
  - `bool isAcceptableSuffix(QString &&suffix);`
- **Dependencies:** Qt `QStringList`.
- **Integration role:** Small utility contract consumed by finder implementations.
- **Risks:** Rvalue-reference signature for `suffix` is unusual for a simple check API; may reduce ergonomic clarity.
- **Study notes:** Comment explicitly clarifies intent: “supported by `QImageReader`”.

