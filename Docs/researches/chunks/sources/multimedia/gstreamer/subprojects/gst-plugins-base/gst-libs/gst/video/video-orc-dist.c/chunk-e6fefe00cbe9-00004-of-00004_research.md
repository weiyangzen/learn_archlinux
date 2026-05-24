## Chunk Notes: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-orc-dist.c` (chunk `00004/00004`)

### Purpose
This chunk is the tail of an auto-generated ORC kernel file for GStreamer video processing. It provides scalar fallback C loops plus ORC JIT dispatch wrappers for:
- horizontal/vertical resampling (`multaps`, `muladdtaps`, `scaletaps`) for `u8/u16` and low-quality (`_lq`) paths,
- chroma up/down sampling (`h2`, `v2`, `v4`) for `u8/u16`,
- dithering/masking kernels (`none`, `ordered`, `verterr`, `fs_muladd`),
- packed-format conversion (`video_orc_convert_UYVY_GRAY8`).

### Important symbols/configuration
- `#ifdef DISABLE_ORC`: selects plain C fallback loops vs ORC-compiled execution.
- Common wrapper pattern:
  - `static OrcOnce once = ORC_ONCE_INIT;`
  - compile/load `OrcProgram` once (`orc_program_new_from_static_bytecode`)
  - execute via `c->exec(ex)`.
- `OrcExecutor` fields used heavily:
  - `ex->arrays[...]` for src/dst pointers
  - `ex->params[...]` for strides/parameters (`p1..p4`, packed int64 masks)
  - `ex->n` vector length
  - `ORC_EXECUTOR_M(ex)` for 2D kernels.
- Recurring constants define rounding/scaling:
  - `0x20` with `>>6` for fixed-point resample normalization.
  - `0x0fff` with `>>12` for `u16` scale path.
  - chroma interpolation weights (`3`, `2`) and `v4` downsample weighting/rnd (`+4`, `>>3`).
- Type helpers/macros: `orc_union16/32/64`, `ORC_CLAMP_UB/UW`, `ORC_PTR_OFFSET`.

### Dependencies
- ORC runtime/compiler API (`OrcProgram`, `OrcCode`, `OrcExecutor`, bytecode loader, `orc_once_*`).
- GStreamer/GLib integer types (`guint8`, `gint16`, `gint32`, etc.).
- Build-time generation pipeline (this file is generated; manual edits are fragile).

### Integration role
These exported `video_orc_*` symbols are low-level hot-path primitives called by higher-level `gst/video` resample, chroma, dither, and format-conversion routines. This file is effectively the CPU-kernel backend that balances portability (fallback C) and speed (ORC JIT/static bytecode).

### Risks / correctness concerns
- Mixed signed/unsigned handling (`orc_int8*` used with `guint8` then `convubw`) is intentional but easy to break if refactored.
- Many ops are non-saturating adds/mults (`addw/addl`, `mullw/mulll`), so overflow/wrap behavior is relied upon in some paths.
- 2D kernels depend on correct stride units (bytes via `ORC_PTR_OFFSET`); wrong caller stride breaks memory access.
- `ORC_RESTRICT` implies non-aliasing assumptions; overlapping buffers may misbehave.
- 64-bit parameter packing/unpacking (`ex->params[...]` low/high words) is delicate.
- Presence of Apple GCC `volatile` workarounds indicates historical compiler codegen sensitivity.

### Study notes
- Naming convention is consistent and useful for mapping behavior:
  - `multaps`: compute weighted contribution only.
  - `muladdtaps`: accumulate into existing destination.
  - `scaletaps`: finalize fixed-point accumulator to output type.
  - `_lq`: 16-bit low-quality accumulator variants.
- Every function exists in dual form: readable C fallback loop + ORC bytecode wrapper; the fallback loop is the best reference for exact arithmetic semantics.
