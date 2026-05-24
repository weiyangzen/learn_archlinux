# Research: sources/desktop/mutter/src/common/meta-drm-format-helpers.h

Source group: `group-011637-6f962316d5a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/src/common/meta-cogl-drm-formats.c`

- **Purpose**: Provides lookup helpers that map between DRM fourcc formats and Mutter/Cogl format metadata (`MetaFormatInfo` table defined in header).
- **Important symbols/config**:
  - `meta_format_info_from_drm_format(uint32_t)`
  - `meta_format_info_from_cogl_format(CoglPixelFormat)`
  - Uses `G_N_ELEMENTS(meta_format_info)` and linear scan.
- **Dependencies**:
  - `meta-cogl-drm-formats.h` (table + struct + enums)
  - GLib macro utilities.
- **Integration role**: Runtime conversion glue between KMS/DRM buffer formats and rendering-side Cogl/multi-texture handling.
- **Risks**:
  - O(n) lookup; fine for small table, but scales poorly if format list grows significantly.
  - Returns `NULL` for unknown mappings; callers must handle safely.
- **Study notes**:
  - Table-driven behavior lives mostly in header; this C file is intentionally minimal.
  - Check call sites for `NULL` handling and fallback behavior.

---

## `sources/desktop/mutter/src/common/meta-cogl-drm-formats.h`

- **Purpose**: Canonical format mapping table between DRM fourcc, opaque substitutes, Cogl pixel formats, and multi-plane texture formats.
- **Important symbols/config**:
  - `MetaFormatInfo` struct fields:
    - `drm_format`
    - `opaque_substitute`
    - `cogl_format`
    - `multi_texture_format`
  - `static const MetaFormatInfo meta_format_info[]` with endian-specific entries.
  - Compatibility defines for `DRM_FORMAT_S010/S210/.../S416` when older libdrm lacks them.
  - Byte-order split:
    - `#if G_BYTE_ORDER == G_LITTLE_ENDIAN` has broad set including YUV/multi-plane.
    - `#elif ... BIG_ENDIAN` has reduced subset.
- **Dependencies**:
  - `<drm_fourcc.h>`, `cogl/cogl.h`, `meta/meta-multi-texture-format.h`, GLib endian macros.
- **Integration role**:
  - Central source of truth used by import/render paths to decide whether buffers are simple RGBA-like textures or multi-texture YUV-like formats.
  - `opaque_substitute` supports alpha-stripping equivalents for opaque handling.
- **Risks**:
  - Table is `static` in header: each translation unit gets a copy (intentional but increases duplication and requires synchronized recompilation).
  - Any incorrect endian mapping causes channel-swizzle bugs that are visually subtle.
  - Big-endian coverage is much narrower; potential feature parity gaps.
- **Study notes**:
  - Validate whether all formats used by backend/driver negotiation are present here.
  - Track future libdrm updates to remove temporary format defines when baseline version increases.

---

## `sources/desktop/mutter/src/common/meta-drm-format-helpers.c`

- **Purpose**: Converts DRM fourcc numeric format into a readable 4-char string for logs/debugging.
- **Important symbols/config**:
  - `meta_drm_format_to_string(MetaDrmFormatBuf *tmp, uint32_t drm_format)`
  - Special-case: `DRM_FORMAT_INVALID -> "INVALID"`.
  - Non-graph bytes replaced with `'.'`.
  - `G_STATIC_ASSERT(sizeof(tmp->s) == 5)` enforces 4 chars + NUL.
- **Dependencies**:
  - `<drm_fourcc.h>`, GLib (`g_ascii_isgraph`), helper header.
- **Integration role**:
  - Logging/diagnostics utility for format negotiation and error reporting.
- **Risks**:
  - Output is not guaranteed semantically valid for invalid/random values (documented).
  - Caller-provided stack buffer lifetime must outlive immediate usage.
- **Study notes**:
  - Safe, deterministic formatting helper; good candidate to reuse in all DRM-format log paths for consistency.

---

## `sources/desktop/mutter/src/common/meta-drm-format-helpers.h`

- **Purpose**: Public interface for DRM format string helper.
- **Important symbols/config**:
  - `MetaDrmFormatBuf { char s[5]; }`
  - `meta_drm_format_to_string(...)` declaration.
- **Dependencies**:
  - `<stdint.h>`.
- **Integration role**:
  - Encapsulates caller contract: allocate one temporary buffer per conversion.
- **Risks**:
  - Easy misuse if caller assumes returned pointer is always static; for non-`INVALID`, it points into provided buffer.
- **Study notes**:
  - API intentionally tiny; strongest value is avoiding ad-hoc format decoding scattered in codebase.

---

## `sources/desktop/mutter/src/common/meta-drm-timeline.c`

- **Purpose**: GObject wrapper around DRM syncobj timeline operations (import/export/signal-query), including eventfd integration.
- **Important symbols/config**:
  - Type: `MetaDrmTimeline` (`GInitable`, final type).
  - Properties (construct-only):
    - `"drm-fd"`: DRM device fd (duplicated with `F_DUPFD_CLOEXEC`)
    - `"syncobj-fd"`: syncobj fd (also duplicated)
  - Core APIs:
    - `meta_drm_timeline_create_syncobj()`
    - `meta_drm_timeline_import_syncobj()`
    - `meta_drm_timeline_get_eventfd()`
    - `meta_drm_timeline_set_sync_point()`
    - `meta_drm_timeline_is_signaled()`
  - Conditional compile path: `#ifdef HAVE_EVENTFD`.
- **Dependencies**:
  - libdrm syncobj APIs (`drmSyncobj*`), GLib/GObject/GIO error model, POSIX fd ops (`fcntl`, `eventfd`), `meta/util.h` (`g_autofd` usage).
- **Integration role**:
  - Bridges explicit synchronization primitives between DRM/KMS and compositor scheduling/wait logic.
  - Supports importing external syncobj fd, attaching sync points, and waiting via eventfd in GLib event loops.
- **Risks**:
  - Error handling granularity is coarse in some paths (e.g., set-sync-point reports generic failure).
  - `timeline->drm_syncobj` initialized with `-1` though typed `uint32_t`; finalize unconditionally destroys it, relying on lifecycle correctness from successful init.
  - `HAVE_EVENTFD` off-path hard-fails functionality; runtime behavior depends on build config.
  - Thread-safety expectations are not documented; syncobj operations may require external serialization.
- **Study notes**:
  - `GInitable` ensures import step (`drmSyncobjFDToHandle`) succeeds before object is considered usable.
  - Temporary syncobj in `set_sync_point` is a key pattern: import sync_file -> transfer to timeline point -> destroy temp handle.

---

## `sources/desktop/mutter/src/common/meta-drm-timeline.h`

- **Purpose**: Public API for timeline syncobj helper type.
- **Important symbols/config**:
  - `META_TYPE_DRM_TIMELINE`
  - `G_DECLARE_FINAL_TYPE(MetaDrmTimeline, ...)`
  - Function declarations matching implementation.
- **Dependencies**:
  - GLib/GObject types, `<stdint.h>`.
- **Integration role**:
  - Defines synchronization abstraction boundary for other Mutter components without exposing libdrm details directly.
- **Risks**:
  - API does not encode ownership/lifetime rules for input fds beyond behavior implied in implementation; callers need to know fds are duplicated.
- **Study notes**:
  - Pair this header with `.c` for semantics around fd duplication, error domains, and eventfd availability.

