# Research: sources/graphics/wayland/cursor/os-compatibility.c

Source group: `group-022241-220b53bf753d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/wayland/cursor/convert_font.c`
- **Purpose:** One-off generator tool that reads `cursor.pcf` (PCF bitmap font), reconstructs cursor+mask pairs into ARGB pixels, and writes generated fallback source `cursor-data.h`.
- **Important symbols/config:**
  - PCF table/type constants (`PCF_METRICS`, `PCF_BITMAPS`, `PCF_GLYPH_NAMES`, etc.).
  - `struct glyph`, global `extracted_font`, global `data_buffer`.
  - `interesting_cursors[]` maps source glyph names to exported cursor names.
  - `output_interesting_cursors()` is active path; `output_all_cursors()` is disabled.
- **Dependencies:** libc + POSIX I/O (`open`, `fstat`, `mmap`), assumes local file `cursor.pcf` and specific PCF formats (notably bitmap `format == 2`, compressed metrics).
- **Integration role:** Build-time/manual asset pipeline tool; output is embedded by runtime library via `#include "cursor-data.h"`.
- **Risks:**
  - Many hard `abort()` paths; minimal validation and no cleanup.
  - Supports only subset of PCF formats; format changes break generation.
  - `find_cursor_and_mask` uses fixed `char mask_name[100]` (overflow risk for long names).
- **Study notes:** Useful to understand provenance of fallback cursors and metadata offsets; not part of runtime cursor loading logic.

---

### `sources/graphics/wayland/cursor/cursor-data.h`
- **Purpose:** Generated static fallback cursor dataset (pixel atlas + metadata) compiled into `libwayland-cursor`.
- **Important symbols/config:**
  - `static uint32_t cursor_data[]`: packed ARGB pixel stream.
  - `struct cursor_metadata` + `cursor_metadata[]`: name, dimensions, hotspot, data offset.
  - Includes both legacy names (`left_ptr`, `xterm`) and cursor-spec aliases (`default`, `text`, `pointer`, resize names) sharing offsets.
- **Dependencies:** `<stdint.h>`; consumed internally by `wayland-cursor.c`.
- **Integration role:** Last-resort fallback when no Xcursor theme loads.
- **Risks:**
  - Large static blob increases binary size.
  - Hand-editing is unsafe; should be regenerated from tool.
  - Name aliasing depends on duplicated metadata entries staying consistent.
- **Study notes:** Offsets are in pixels (uint32 units), not bytes.

---

### `sources/graphics/wayland/cursor/cursor.pcf`
- **Purpose:** Binary PCF font source containing cursor and mask glyphs used by `convert_font.c` to generate fallback header.
- **Important symbols/config:** Contains glyph names (e.g., `left_ptr`, `xterm`, `*_mask`) and bitmap/metric tables per PCF format.
- **Dependencies:** Parsed by custom logic in `convert_font.c`; not directly used at runtime library load.
- **Integration role:** Asset input artifact for fallback generation workflow.
- **Risks:**
  - Opaque binary in repo; difficult to diff/review.
  - Any mismatch with parser assumptions (compressed metrics, bitmap format) can silently break generation.
- **Study notes:** Keep together with converter if fallback cursors need updates; verify generated `cursor-data.h` after regenerating.

---

### `sources/graphics/wayland/cursor/meson.build`
- **Purpose:** Builds and installs `libwayland-cursor`, headers, and pkg-config metadata.
- **Important symbols/config:**
  - `icondir` from option `icon_directory`, fallback to `${prefix}/${datadir}/icons`.
  - SONAME policy: library version forced to `0.<minor>.<patch>` for Wayland 1.x.
  - Source set: `wayland-cursor.c`, `os-compatibility.c`, `xcursor.c`.
  - `-DICONDIR="..."` passed as compile arg.
  - `meson.override_dependency('wayland-cursor', ...)` for Meson >= 0.54.
- **Dependencies:** `wayland_client_dep`, Meson pkgconfig module.
- **Integration role:** Connects cursor module into project build/install and downstream dependency resolution.
- **Risks:**
  - Explicit hard error if Wayland major != 1; future major bump requires manual SONAME policy update.
  - Incorrect `icon_directory` option affects runtime theme search behavior.
- **Study notes:** `ICONDIR` macro feeds `XCURSORPATH` default in `xcursor.c`.

---

### `sources/graphics/wayland/cursor/os-compatibility.c`
- **Purpose:** Portable helpers to create/resize anonymous shared-memory files for cursor pixel transport.
- **Important symbols/config:**
  - `os_create_anonymous_file(off_t size)`:
    - Prefer `memfd_create` (+ seals, optional `MFD_NOEXEC_SEAL` compatibility path).
    - Fallback to temp file under `XDG_RUNTIME_DIR`.
  - `os_resize_anonymous_file(int fd, off_t size)`:
    - Prefer `posix_fallocate` with `SIGALRM` temporarily blocked.
    - Fallback to `ftruncate`.
- **Dependencies:** `config.h` feature macros (`HAVE_MEMFD_CREATE`, `HAVE_POSIX_FALLOCATE`, `HAVE_MKOSTEMP`), POSIX syscalls/signals/fcntl.
- **Integration role:** Backend storage primitive used by `wayland-cursor.c` shm pool.
- **Risks:**
  - Behavior depends on kernel/libc/filesystem support matrix.
  - If fallback path used and `XDG_RUNTIME_DIR` invalid, allocation fails.
  - Signal-mask manipulation could interact with embedding process expectations.
- **Study notes:** Key reliability/safety layer preventing SIGBUS and FD leaks across exec.

---

### `sources/graphics/wayland/cursor/os-compatibility.h`
- **Purpose:** Public internal header exposing anonymous file helpers.
- **Important symbols/config:** `os_create_anonymous_file`, `os_resize_anonymous_file`.
- **Dependencies:** `<sys/types.h>` for `off_t`.
- **Integration role:** Interface boundary used by cursor shm pool implementation.
- **Risks:** Minimal; ABI surface is tiny but relied on by cursor allocation path.
- **Study notes:** Good entry point for platform-portability auditing.

---

### `sources/graphics/wayland/cursor/wayland-cursor.c`
- **Purpose:** Main Wayland cursor theme runtime: loads cursor images, stores them in shared memory, exposes API to clients.
- **Important symbols/config:**
  - `struct wl_cursor_theme`, `struct cursor_image`, `struct cursor`.
  - `shm_pool_*` helpers for wl_shm pool allocation/resizing.
  - Theme loading sequence:
    1. `xcursor_load_theme(name, size, ...)`
    2. fallback `xcursor_load_theme(NULL, ...)`
    3. built-in `load_fallback_theme()` (`cursor-data.h`).
  - API: `wl_cursor_theme_load/destroy/get_cursor`, `wl_cursor_image_get_buffer`, `wl_cursor_frame[_and_duration]`.
- **Dependencies:** Wayland client shm APIs, `xcursor.c` loader, `os-compatibility.c`, generated `cursor-data.h`.
- **Integration role:** Core library implementation consumed by Wayland clients for pointer rendering.
- **Risks:**
  - Partial-construction cleanup in callbacks is delicate; some allocation failure paths are lossy.
  - `wl_cursor_frame_and_duration` intentionally odd behavior for zero-delay frames (documented, not fixed).
  - Resizing mmap pool remaps data pointer; external stale pointers would be invalid (internal code currently controls usage).
- **Study notes:** Critical path is “theme load -> shm copy -> buffer creation on demand”; buffer objects are lazily created per image.

---

### `sources/graphics/wayland/cursor/wayland-cursor.h`
- **Purpose:** Public API for cursor themes, images, and animation frame selection.
- **Important symbols/config:**
  - `struct wl_cursor_image` fields: dimensions, hotspot, delay.
  - `struct wl_cursor` fields: image array and name.
  - Functions: theme load/destroy/get, image buffer retrieval, frame calculation.
- **Dependencies:** `stdint.h`; forward-declared Wayland types (`wl_shm`, `wl_buffer`).
- **Integration role:** External contract for applications/toolkits using `libwayland-cursor`.
- **Risks:** API exposes mutable structs; callers can corrupt invariants if they write fields.
- **Study notes:** Hotspot constraints are documented but not enforced by this header itself.

---

### `sources/graphics/wayland/cursor/xcursor.c`
- **Purpose:** Xcursor theme/file loader adapted from libXcursor: reads cursor files, resolves theme paths/inheritance, and emits loaded image sets via callback.
- **Important symbols/config:**
  - File format parsing constants (`XCURSOR_MAGIC`, chunk/header layouts, `XCURSOR_IMAGE_TYPE`).
  - Loader pipeline:
    - Parse file header/TOC.
    - Choose closest available size (`xcursor_file_best_size`).
    - Load image chunks (`xcursor_read_image`).
  - Theme discovery:
    - Path sources: `XCURSOR_PATH`, `XDG_DATA_HOME`, defaults (`XCURSORPATH`, `ICONDIR`).
    - Inheritance parsing from `index.theme` `Inherits=...`.
    - Cycle protection via `xcursor_nodelist`.
- **Dependencies:** stdio/stdlib/string, directory APIs, environment variables, compile-time `ICONDIR`.
- **Integration role:** Supplies parsed `xcursor_images` into `wayland-cursor.c` callback for shm upload.
- **Risks:**
  - Loads *all* files in theme cursor directories; potentially expensive.
  - Duplicate cursor names can appear across inherited themes; relies on upper layer dedupe.
  - Many filesystem/env assumptions; odd setups may degrade to fallback.
- **Study notes:** Strong boundary: this module parses and discovers; it does not interact with Wayland objects directly.

---

### `sources/graphics/wayland/cursor/xcursor.h`
- **Purpose:** Internal loader API and data structures shared with `wayland-cursor.c`.
- **Important symbols/config:**
  - `struct xcursor_image`: decoded frame (pixels + metadata).
  - `struct xcursor_images`: named set of frames.
  - Functions: `xcursor_load_theme`, `xcursor_images_destroy`.
- **Dependencies:** `<stdint.h>`.
- **Integration role:** Bridge contract between theme parsing (`xcursor.c`) and runtime cursor packaging (`wayland-cursor.c`).
- **Risks:** Structs are mutable and not opaque; misuse outside intended call flow could break ownership assumptions.
- **Study notes:** Ownership rule is callback consumer must eventually destroy via `xcursor_images_destroy()`.

