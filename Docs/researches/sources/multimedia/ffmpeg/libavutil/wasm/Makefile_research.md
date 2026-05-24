# Research: sources/multimedia/ffmpeg/libavutil/wasm/Makefile

Source group: `group-023602-0915c481f752`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavutil/wasm/Makefile`
- **Purpose**: Registers WebAssembly-specific CPU feature code for `libavutil` build.
- **Important symbols/configuration**:
  - `OBJS += wasm/cpu.o`: appends the wasm CPU detection object to the object list.
- **Dependencies**:
  - Relies on the surrounding FFmpeg make system defining/consuming `OBJS`.
- **Integration role**:
  - Ensures `ff_get_cpu_flags_wasm()` / `ff_get_cpu_max_align_wasm()` implementation is linked for wasm targets.
- **Risks**:
  - If this line is omitted or conditioned incorrectly elsewhere, wasm builds may miss CPU flag/alignment backend and fail at link or runtime feature dispatch.
- **Study notes**:
  - Very small but critical wiring point; confirms wasm has an explicit `libavutil` CPU backend path.

### `sources/multimedia/ffmpeg/libavutil/wasm/cpu.c`
- **Purpose**: Provides wasm-target CPU capability reporting and max alignment policy for FFmpeg `libavutil`.
- **Important symbols/configuration**:
  - `ff_get_cpu_flags_wasm(void)`: returns feature bitmask.
    - Initializes `flags = 0`.
    - Adds `AV_CPU_FLAG_SIMD128` when `HAVE_SIMD128` is set.
  - `ff_get_cpu_max_align_wasm(void)`:
    - Returns `16` with SIMD128, else `8`.
  - Compile-time gate: `#if HAVE_SIMD128`.
- **Dependencies**:
  - `<stdint.h>` for `size_t`-related types.
  - `"libavutil/cpu_internal.h"` for CPU flag constants and internal API contract.
  - Build-time macro provisioning for `HAVE_SIMD128`.
- **Integration role**:
  - Feeds FFmpeg’s internal CPU feature dispatch/alignment decisions on wasm.
  - Couples SIMD feature availability to both optimization flags and memory alignment guarantees.
- **Risks**:
  - Compile-time-only detection means no runtime probing; mismatched toolchain macro settings could under/over-enable SIMD paths.
  - Alignment assumptions (`16` vs `8`) must stay consistent with actual wasm SIMD code and allocators.
- **Study notes**:
  - Minimal implementation suggests wasm feature surface is intentionally narrow here (SIMD128 only).
  - Good entry point for tracing how `AV_CPU_FLAG_SIMD128` influences codec/DSP path selection across FFmpeg.

