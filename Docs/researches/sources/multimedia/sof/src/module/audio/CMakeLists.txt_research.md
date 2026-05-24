# Research: sources/multimedia/sof/src/module/audio/CMakeLists.txt

Source group: `group-025918-fcfa1d49417b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/module/audio/CMakeLists.txt`
- **Purpose**: Registers non-inline audio module API implementation files in the `sof` target.
- **Important symbols/config**:
  - `add_local_sources(sof ...)`
  - Adds `source_api.c` and `sink_api.c`.
- **Dependencies**: Relies on SOF build macros/functions (`add_local_sources`) defined by parent CMake infrastructure.
- **Integration role**: Ensures source/sink public API functions (kept out-of-line for size/inline limits) are compiled and linked into the module.
- **Risks**:
  - Missing file entries would silently drop API symbols at link/runtime.
  - Ordering is minimal risk here, but target name mismatch would break inclusion.
- **Study notes**:
  - This file is purely wiring; behavior lives entirely in the two C files.

### `sources/multimedia/sof/src/module/audio/sink_api.c`
- **Purpose**: Implements exported public sink-side audio buffer/API helpers that are too large for inline headers.
- **Important symbols/config**:
  - Export gating:
    - `#ifndef CONFIG_CORE_COUNT` → `#define EXPORT_SYMBOL(...)` (no-op for native system-service builds).
    - Else includes `<rtos/symbol.h>` for real symbol export.
  - Core functions:
    - Buffer lifecycle: `sink_get_buffer`, `sink_commit_buffer`
    - Typed wrappers: `sink_get_buffer_s16`, `sink_get_buffer_s32`
    - Format/params setters: `sink_set_frm_fmt`, `sink_set_valid_fmt`, `sink_set_rate`, `sink_set_channels`, `sink_set_buffer_fmt`, `sink_set_overrun`, `sink_set_params`, `sink_set_alignment_constants`
    - Queries: `sink_get_frame_bytes`, `sink_get_free_frames`
  - State fields used:
    - `requested_write_frag_size` guards one outstanding write request.
    - `num_of_bytes_processed` accounting.
    - `audio_stream_params` mutable format/rate/channel/etc container.
    - `ops` vtable (`get_buffer`, `commit_buffer`, `on_audio_format_set`, `audio_set_ipc_params`, `set_alignment_constants`).
- **Dependencies**:
  - Headers: `<module/audio/sink_api.h>`, `<module/audio/audio_stream.h>`, optionally `<rtos/symbol.h>`.
  - Uses helper `get_frame_bytes(...)` and sink accessors (`sink_get_frm_fmt`, `sink_get_channels`, `sink_get_free_size`).
  - Uses errno-style returns (`-EBUSY`, `-ENODATA`).
- **Integration role**:
  - Acts as a stable facade over backend sink implementations via `ops`.
  - Enforces request/commit protocol and centralizes format propagation callbacks (`on_audio_format_set`).
- **Risks**:
  - `sink_commit_buffer` increments `num_of_bytes_processed` by `commit_size` even if `ops->commit_buffer` fails; accounting may diverge from actual committed bytes.
  - `sink_set_overrun` is not marked with `EXPORT_SYMBOL`, unlike neighboring setters; may be intentional or an API visibility inconsistency.
  - `sink_get_free_frames` divides by `sink_get_frame_bytes(sink)` without local zero-check.
- **Study notes**:
  - API design strongly assumes single outstanding fragment semantics.
  - Format setters all follow “update params then optional backend callback” pattern.

### `sources/multimedia/sof/src/module/audio/source_api.c`
- **Purpose**: Implements exported public source-side audio read/release helpers outside inline headers.
- **Important symbols/config**:
  - Same export gating pattern using `CONFIG_CORE_COUNT` and `EXPORT_SYMBOL`.
  - Core functions:
    - Data lifecycle: `source_get_data`, `source_release_data`
    - Typed wrappers: `source_get_data_s16`, `source_get_data_s32`
    - Queries: `source_get_frame_bytes`, `source_get_data_frames_available`
  - State fields used:
    - `requested_read_frag_size` enforces one outstanding read request.
    - `num_of_bytes_processed` accounting.
    - `ops` vtable (`get_data`, `release_data`).
- **Dependencies**:
  - Headers: `<module/audio/source_api.h>`, `<module/audio/audio_stream.h>`, optionally `<rtos/symbol.h>`.
  - Uses helper/accessor stack: `get_frame_bytes`, `source_get_frm_fmt`, `source_get_channels`, `source_get_data_available`.
  - Errno-style returns (`-EBUSY`, `-ENODATA`).
- **Integration role**:
  - Source-side counterpart to `sink_api.c`; provides standardized read/release contract over concrete source backends.
  - Adds typed convenience APIs and frame-based availability calculation.
- **Risks**:
  - `source_release_data` increments `num_of_bytes_processed` even when `ops->release_data` fails, mirroring possible accounting inconsistency.
  - Typed wrappers convert byte size to sample count via shifts (`>>1`, `>>2`), assuming s16/s32 data contracts are respected by caller/backend.
- **Study notes**:
  - `source_get_data_frames_available` safely guards divide-by-zero (`frame_bytes > 0`), unlike sink free-frame helper.
  - Source/sink files are intentionally symmetric; reviewing diffs between them is useful for spotting accidental API drift.

