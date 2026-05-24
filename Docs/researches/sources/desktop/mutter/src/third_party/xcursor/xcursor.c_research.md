# Research: sources/desktop/mutter/src/third_party/xcursor/xcursor.c

Source group: `group-011712-6f9c09185b3b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/src/third_party/xcursor/xcursor.c`

**Purpose**
- Provides a local, slightly modified Xcursor loader for Wayland-only builds.
- Resolves cursor files from icon themes (`theme/cursors/<name>`), handles theme inheritance, parses Xcursor binary format, and returns decoded `XcursorImages`.

**Important symbols / configuration**
- Search path config:
- `XCURSORPATH` default: `~/.local/share/icons:~/.icons:/usr/share/icons:/usr/share/pixmaps:${ICONDIR}`
- Runtime override: `XCURSOR_PATH` env var via `XcursorLibraryPath()`
- Theme handling:
- `XcursorScanTheme()` scans theme dirs and fallback chain from `index.theme` `Inherits=...`
- `MAX_INHERITS_DEPTH` limits recursion to 32
- Special theme: `XCURSOR_CORE_THEME` (`"core"`) returns sentinel `XCURSOR_SCAN_CORE`
- Xcursor file format constants:
- `XCURSOR_MAGIC` (`"Xcur"`), `XCURSOR_FILE_VERSION`, `XCURSOR_IMAGE_TYPE`, `XCURSOR_IMAGE_MAX_SIZE`
- Core parsing pipeline:
- `_XcursorReadFileHeader()` -> `_XcursorFindBestSize()` / `_XcursorFindImageToc()` -> `_XcursorReadImage()`
- Public entrypoint:
- `xcursor_library_load_images(file, theme, size)` with fallback to `"default"` theme

**Dependencies**
- C stdlib/stdio/string APIs, `dirent.h` include (not directly used in shown code), `glib.h` for `gsize`/`gboolean`.
- Depends on definitions from local `xcursor.h`.

**Integration role**
- Acts as compatibility cursor-loading backend when building without full X11 Xcursor runtime.
- Exposes allocation/destruction and theme-based loading APIs used by higher-level cursor setup logic in Mutter.

**Risks / edge cases**
- Integer allocation risk in `xcursor_image_create`: `width * height * sizeof(XcursorPixel)` uses `int` math before `malloc`; very large dimensions could overflow on some platforms despite max-size guard.
- Hotspot validation uses `>` rather than `>=`; allows `xhot == width` / `yhot == height`, which is outside valid pixel index range.
- `XcursorScanTheme` loop prevention only checks direct equality against original theme; complex cyclic inheritance chains may still rely on depth limit rather than explicit visited-set detection.
- Uses fixed 8192-byte line buffer for `index.theme`; very long lines get truncated.

**Study notes**
- The code is intentionally layered: path/theme resolution is separate from binary decoding.
- The binary parser is little-endian by construction (`_XcursorReadUInt`).
- Size matching is nearest-neighbor by absolute distance (`dist` macro), then loads all frames at that matched nominal size.

---

### `sources/desktop/mutter/src/third_party/xcursor/xcursor.h`

**Purpose**
- Header-level abstraction for cursor image types and loader APIs.
- Switches between system Xcursor types (`HAVE_XWAYLAND`) and local fallback structs when Xwayland/X11 headers are unavailable.

**Important symbols / configuration**
- `#ifdef HAVE_XWAYLAND`:
- Includes `<X11/Xcursor/Xcursor.h>`
- `#else`:
- Defines local `XcursorPixel`, `XcursorImage`, `XcursorImages`
- Declares public API:
- `xcursor_image_create`
- `xcursor_images_create`
- `xcursor_images_destroy`
- `xcursor_library_load_images`

**Dependencies**
- Compile-time dependency on `HAVE_XWAYLAND` build flag.
- Local consumers depend on stable struct layout/API compatibility with expected Xcursor semantics.

**Integration role**
- Provides a single include for cursor-loading code paths regardless of whether Mutter is built with Xwayland support.
- Enables the `.c` fallback implementation to compile and link in non-X11 paths.

**Risks / edge cases**
- ABI/type mismatch risk if callers assume system-Xcursor-only details not mirrored in fallback structs.
- Conditional include path means behavior and ownership semantics may differ subtly across build configurations.

**Study notes**
- This header is the compatibility seam: same function names, dual type source.
- Useful to audit all call sites for assumptions about `XcursorImage` hotspot bounds and frame timing behavior across both branches.

