# Research: sources/graphics/wlroots/xcursor/wlr_xcursor.c

Source group: `group-022324-29032a495135`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/wlroots/xcursor/meson.build`

**Purpose**
- Wires xcursor support into wlroots build and config-time constants.

**Important Symbols / Configuration**
- `icon_directory` option is read into `icondir`.
- Fallback when empty: `prefix/datadir/icons`.
- `internal_config.set_quoted('ICONDIR', icondir)` exports `ICONDIR` into generated `config.h`.
- Adds compilation units to `wlr_files`: `wlr_xcursor.c`, `xcursor.c`.

**Dependencies**
- Meson options: `icon_directory`, `prefix`, `datadir`.
- `config.h` consumers (notably `xcursor.c`) depend on generated `ICONDIR`.

**Integration Role**
- Connects build-time install path policy with runtime cursor search defaults in xcursor loader code.

**Risks**
- Misconfigured `icon_directory` can silently shift cursor lookup behavior.
- If `config.h` generation is inconsistent, runtime falls back to hardcoded default `ICONDIR`.

**Study Notes**
- Confirm where `icon_directory` is declared in top-level Meson options for packaging behavior.


## FILE: `sources/graphics/wlroots/xcursor/wlr_xcursor.c`

**Purpose**
- wlroots-facing cursor theme loader and runtime API: wraps low-level xcursor parsing into `wlr_xcursor_theme`, image buffers, frame selection, and name fallbacks.

**Important Symbols / Configuration**
- Lifecycle:
  - `wlr_xcursor_theme_load()`, `wlr_xcursor_theme_destroy()`
  - `xcursor_destroy()`, `xcursor_image_create()`
- Theme population:
  - `xcursor_load_theme(..., load_callback, theme)` (from `xcursor.c`)
  - `load_default_theme()` fallback using embedded `cursor_data` + `cursor_metadata`.
- Lookup:
  - `wlr_xcursor_theme_get_cursor()` with CSS-like to legacy X cursor aliases (`default -> left_ptr`, `text -> xterm`, resize mappings, etc.).
- Animation:
  - `wlr_xcursor_frame()` via `xcursor_frame_and_duration()`.
- Buffer bridge:
  - `wlr_xcursor_image_get_buffer()` returns `struct wlr_buffer` backed by `readonly_data_buffer_create(DRM_FORMAT_ARGB8888, ...)`.
- Resize helper:
  - `wlr_xcursor_get_resize_name(enum wlr_edges)`.

**Dependencies**
- Internal parser API: `xcursor/xcursor.h` (`xcursor_load_theme`, `xcursor_images`).
- wlroots buffer internals: `"types/wlr_buffer.h"` and readonly data-buffer helpers.
- DRM pixel format: `DRM_FORMAT_ARGB8888`.
- Embedded fallback asset: `"xcursor/cursor_data.h"`.
- Logging: `wlr_log`.

**Integration Role**
- Acts as adapter from parsed theme files (or built-in fallback data) into compositor-consumable cursor objects and immutable GPU-uploadable buffers.

**Risks**
- Partial-load behavior: if one image in a multi-frame cursor fails, cursor may still load with fewer frames.
- Zero-delay frame caveat is explicitly known and unfixed (can pin display until wrap).
- Duplicate cursor names from inherited themes are filtered by first-seen rule in callback path.
- Fallback theme creation can stop early on allocation failure, yielding incomplete cursor set without hard failure.

**Study Notes**
- Track ownership rules carefully: each `wlr_xcursor_image` owns raw pixel copy + readonly buffer handle.
- Validate expected alias mapping coverage against higher-level protocol cursor names in caller code.


## FILE: `sources/graphics/wlroots/xcursor/xcursor.c`

**Purpose**
- Low-level xcursor file and theme-library implementation (largely from libXcursor): parses `.cursor` binary format, resolves theme paths/inheritance, and loads all cursor files via callback.

**Important Symbols / Configuration**
- File format constants/structs:
  - `XCURSOR_MAGIC`, `XCURSOR_FILE_VERSION`, `XCURSOR_IMAGE_TYPE`, `XCURSOR_IMAGE_MAX_SIZE`.
  - `xcursor_file_header`, `xcursor_chunk_header`, TOC logic.
- Parsing/load pipeline:
  - `xcursor_read_file_header()`
  - `xcursor_file_best_size()` selects nearest available size
  - `xcursor_read_image()` + `xcursor_xc_file_load_images()`
- Theme path resolution:
  - `ICONDIR` from `config.h` (or fallback macro).
  - `XCURSORPATH`, `XDG_DATA_HOME_FALLBACK`, `CURSORDIR`.
  - `xcursor_library_path()` honors `XCURSOR_PATH`, otherwise constructs from XDG + defaults.
- Theme inheritance:
  - Reads `index.theme` key `Inherits=...` via `xcursor_theme_inherits()`.
  - Recursive load guarded by `xcursor_nodelist` to avoid cycles.
- Public entry:
  - `xcursor_load_theme()` (callback-based enumeration of loaded cursor names/images).

**Dependencies**
- Standard C/POSIX fs/io (`fopen`, `fread`, `fseek`, `opendir`, `readdir`, `getline`).
- Build-time `config.h` for `ICONDIR`.
- Consumer callback contract (`struct xcursor_images *`, caller destroys via `xcursor_images_destroy()`).

**Integration Role**
- Provides discovery + decode engine used by `wlr_xcursor.c`; does not manage wlroots buffers directly.

**Risks**
- `getline`/dirent behavior is platform-sensitive; code uses `_DEFAULT_SOURCE` and `_DIRENT_HAVE_D_TYPE` guards.
- Search path and inheritance are environment-dependent (`XCURSOR_PATH`, `XDG_DATA_HOME`, `HOME`), so runtime results vary by user/system config.
- Loads every regular/link file in theme `cursors/`; malformed files are skipped but can add I/O overhead.
- Duplicate cursor names across inherited themes are intentionally possible at this layer; dedup must happen in consumer.

**Study Notes**
- The callback model is central: parser emits many `xcursor_images` objects; policy decisions (dedup, fallback, conversion) are intentionally deferred upstream.
- Size selection is nearest-match, not exact-only, which affects visual consistency across mixed theme assets.

