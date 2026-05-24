## `video-orc-dist.c` (chunk `e6fefe00cbe9-00002-of-00004`)

### Purpose
This chunk is an auto-generated ORC kernel table for `gst-libs/gst/video`, implementing hot-path pixel operations:
- RGB/BGR pack/unpack for 15-bit and 16-bit formats (`*_le`, `*_be`, `*_trunc`)
- Channel-order shuffles (`RBGA` pack/unpack variants)
- Resampling and blending (`video_orc_resample_bilinear_u32`, `video_orc_merge_linear_u8`)
- Utility memory/format ops (`memset_2d`, `memcpy_2d`, `convert_u8/u16`, `splat_*`)
- Planar/packed YUV conversions (`I420`, `YUY2`, `UYVY`, `AYUV`, `Y42B`, `Y444`)
- Chroma subsampling/upsampling helpers (`420/422/444` transforms)

### Important symbols/configuration
- `#ifdef DISABLE_ORC`: pure C fallback path.
- Non-`DISABLE_ORC` path: lazy JIT/dispatch via `OrcOnce`, `OrcProgram`, `OrcCode`, `OrcExecutor`, `c->exec`.
- `static const orc_uint8 bc[]`: embedded ORC bytecode (precompiled kernel IR).
- `_backup_*` functions: scalar fallback used if ORC backend unavailable.
- `ORC_VAR_*`, `ex->arrays[]`, `ex->params[]`: positional ABI between wrappers and kernels.
- `ORC_EXECUTOR_M` and stride params: 2D kernels.
- Repeated Apple GCC 4.2 i386 `volatile` guards: historical compiler workaround.

### Dependencies
- ORC runtime API and types (`OrcExecutor`, `orc_program_*`, `orc_once_*`).
- GStreamer/GLib scalar types (`guint8`, `guint16`, `guint32`, `orc_*` unions/macros).
- Endianness-sensitive helpers/macros (`select0lw/select1lw`, `ORC_SWAP_W`, split/merge ops).

### Integration role
This is a performance-critical glue layer between higher-level video format negotiation/conversion and CPU-specific SIMD/scalar execution. Callers use stable C wrappers (`video_orc_*`), while ORC picks optimized codegen at runtime.

### Risks and edge cases
- Endianness and channel-order correctness is fragile (`RGB/BGR`, `YUY2/UYVY`, `*_le/*_be`).
- `*_trunc` vs non-trunc variants differ in color expansion math; visual differences can appear.
- Bilinear kernel indexes `tmp>>16` and `+1`; caller must guarantee source bounds.
- 2D stride/size arithmetic can overflow or walk invalid memory if caller passes bad params.
- Signed/unsigned byte handling (`orc_int8` used as storage) relies on explicit cast patterns; easy to break if refactored manually.
- File is generated; hand edits are high-risk and likely overwritten.

### Study notes
- Treat this file as generated output; source-of-truth is likely ORC DSL/templates in the same subtree.
- For verification, test round-trip pairs (`pack`↔`unpack`) and LE/BE symmetry with known vectors.
- Focus review on wrapper parameter wiring (`arrays`, `params`, strides, `n/m`) and format-mapping correctness, not micro-optimizing scalar loops.
