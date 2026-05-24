# Research: sources/multimedia/pipewire/spa/plugins/audiomixer/benchmark-mix-ops.c

Source group: `group-025580-2aa6322f6563`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/pipewire/spa/plugins/audiomixer/audiomixer.c`
- **Purpose:** SPA node implementation for raw-audio mixing with one output port (`0`) and dynamic input ports (`0..511`).
- **Important symbols/config:** `struct impl`, `struct port`, `struct buffer`; `MAX_PORTS=512`, `MAX_BUFFERS=64`; format negotiation via `SPA_PARAM_Format`; mixing via `mix_ops_process`; runtime state via `SPA_IO_Position` and per-port `SPA_IO_Buffers`/`SPA_IO_AsyncBuffers`.
- **Dependencies:** SPA node/param/pod APIs, data loop locking (`spa_loop_locked`), CPU capability APIs, `mix-ops.h` dispatch layer.
- **Integration role:** Core production mixer plugin (`SPA_NAME_AUDIO_MIXER`) used by PipeWire graph scheduling; exposes node/port info/events and processes buffers in RT callback `impl_node_process`.
- **Risks:** `spa_return_val_if_fail(!this->started || port->io == NULL, -EIO)` compares an array field (`port->io`) to `NULL` (effectively false when started), which can block format/buffer reconfiguration while started in a potentially unintended way; no use of `port_props.volume/mute` in mix path; process assumes `this->position` is set.
- **Study notes:** Read together with `mixer-dsp.c` to see raw-vs-dsp differences; follow buffer lifecycle (`use_buffers` → queue/dequeue → `reuse_buffer`) and format globality (`this->have_format` shared across all ports).

### `sources/multimedia/pipewire/spa/plugins/audiomixer/benchmark-mix-ops.c`
- **Purpose:** Microbenchmark harness for mix kernels across sample counts, source counts, and SIMD variants.
- **Important symbols/config:** `MAX_COUNT=100`; test matrix from `sample_sizes[]` and `src_counts[]`; results stored in `struct stats` and sorted by `compare_func`.
- **Dependencies:** `test-helper.h` CPU-flag detection, `mix-ops.h` function entry points, libc timing (`clock_gettime`).
- **Integration role:** Performance regression/profiling utility, not runtime plugin logic.
- **Risks:** Short fixed iteration count can be noisy; benchmark includes function-call overhead; one label typo (`test_u16` uses `"test_u8"`).
- **Study notes:** Useful to validate dispatch decisions in `mix-ops.c` and compare scalar vs SIMD throughput.

### `sources/multimedia/pipewire/spa/plugins/audiomixer/meson.build`
- **Purpose:** Build graph for audiomixer plugin, SIMD helper libs, unit tests, and benchmark binaries.
- **Important symbols/config:** Conditional SIMD builds (`have_sse`, `have_sse2`, `have_avx2 && have_fma`); `simd_cargs` defines `HAVE_*`; installs shared plugin to `spa_plugindir/audiomixer`.
- **Dependencies:** `spa_dep`, `mathlib`, `pthread_lib`, `dl_lib`, `test_lib`; links `mix-ops` static libs into plugin and tests.
- **Integration role:** Controls which optimized kernels are compiled and available to runtime dispatch.
- **Risks:** Build-time feature macros must match runtime CPU dispatch expectations; missing ISA support falls back to C.
- **Study notes:** Start here when investigating “why a SIMD path isn’t used” (compile-time gating + runtime flags).

### `sources/multimedia/pipewire/spa/plugins/audiomixer/mix-ops-avx2.c`
- **Purpose:** AVX2 implementation of float32 mixing (`mix_f32_avx2`).
- **Important symbols/config:** 32-byte alignment checks; vectorized unroll over 32 samples; scalar tail loop with `_mm_load_ss`.
- **Dependencies:** `immintrin.h`, SPA alignment/macros, `struct mix_ops`.
- **Integration role:** High-performance backend selected by `mix-ops.c` when `HAVE_AVX2` and CPU flag match.
- **Risks:** Zero-source branch calls `memset(dst, 0, n_samples * ops->n_channels * sizeof(float))` after already multiplying `n_samples` by channels, implying double channel factor vs C/SSE implementations.
- **Study notes:** Compare with `mix_f32_sse` for structure parity and with benchmark output for anomaly detection.

### `sources/multimedia/pipewire/spa/plugins/audiomixer/mix-ops-c.c`
- **Purpose:** Scalar reference implementations for all supported sample formats.
- **Important symbols/config:** `MAKE_FUNC` macro generates `mix_<fmt>_c`; uses format-specific `ACCUM`/`CLAMP` macros and optional zero-fill policy.
- **Dependencies:** `mix-ops.h` type/arith macros, SPA memcpy/alignment utils.
- **Integration role:** Baseline and fallback backend; correctness anchor for SIMD tests.
- **Risks:** Macro-generated code can hide per-format edge behavior; correctness depends on conversion/clamp macros.
- **Study notes:** Best file for understanding semantic mixing rules (signed/unsigned offsets, saturation).

### `sources/multimedia/pipewire/spa/plugins/audiomixer/mix-ops-sse.c`
- **Purpose:** SSE float32 mixing kernel (`mix_f32_sse`).
- **Important symbols/config:** 16-byte alignment gate; unroll in 16-sample chunks with 4x `__m128`.
- **Dependencies:** `xmmintrin.h`, SPA alignment helpers.
- **Integration role:** Optional optimized backend for `SPA_CPU_FLAG_SSE`.
- **Risks:** Falls back to scalar tail when alignment fails; behavior should match C path exactly.
- **Study notes:** Useful reference for SIMD style used across this plugin family.

### `sources/multimedia/pipewire/spa/plugins/audiomixer/mix-ops-sse2.c`
- **Purpose:** SSE2 float64 mixing kernel (`mix_f64_sse2`).
- **Important symbols/config:** 16-byte alignment checks; vectorized 8-sample chunk processing using `__m128d`.
- **Dependencies:** `emmintrin.h`, SPA alignment helpers.
- **Integration role:** Optional optimized backend for `SPA_CPU_FLAG_SSE2`.
- **Risks:** Same alignment/consistency considerations as SSE f32 path.
- **Study notes:** Pair with `mix_f64_c` in tests to confirm numerical equivalence.

### `sources/multimedia/pipewire/spa/plugins/audiomixer/mix-ops.c`
- **Purpose:** Runtime dispatch and lifecycle wrapper for mix kernels.
- **Important symbols/config:** `mix_table[]` maps `(format, channels, cpu_flags)` to function; `mix_ops_init` sets `ops->process/clear/free`.
- **Dependencies:** SPA CPU/audio-format enums, compile-time `HAVE_*` macros, all backend functions.
- **Integration role:** Single selection point used by both `audiomixer.c` and `mixer-dsp.c`.
- **Risks:** Table order encodes priority (SIMD entries first); unsupported format/flag combos return `-ENOTSUP`.
- **Study notes:** Critical place to inspect when kernel choice is unexpected.

### `sources/multimedia/pipewire/spa/plugins/audiomixer/mix-ops.h`
- **Purpose:** Shared API/types/macros for mixer kernels.
- **Important symbols/config:** packed `uint24_t/int24_t` conversions; per-format accumulation/clamp macros; `struct mix_ops`; `MIX_OPS_MAX_ALIGN=32`.
- **Dependencies:** SPA utility macros/types; endianness assumptions via `__BYTE_ORDER`.
- **Integration role:** Contract between dispatcher, C kernels, SIMD kernels, and tests.
- **Risks:** 24-bit packing/conversion is subtle and portability-sensitive; macro arithmetic correctness is central to clipping behavior.
- **Study notes:** Read before debugging integer-format artifacts or saturation bugs.

### `sources/multimedia/pipewire/spa/plugins/audiomixer/mixer-dsp.c`
- **Purpose:** SPA node implementation for DSP-format audio mixing (`SPA_MEDIA_SUBTYPE_dsp`, `DSP_F32`).
- **Important symbols/config:** Similar architecture to `audiomixer.c`, but supports mmap of mappable buffers (`BUFFER_FLAG_MAPPED`), uses `spa_ratelimit` for repeated “out of buffers” warnings.
- **Dependencies:** SPA node APIs, mmap/munmap, `mix-ops` dispatcher (f32 path), data loop locking.
- **Integration role:** Second factory variant (`SPA_NAME_AUDIO_MIXER_DSP`) for DSP-style pipelines.
- **Risks:** Same `port->io == NULL` started-state guard pattern; requires correct unmap on error paths (handled via `clear_buffers`); assumes position/io wiring is valid in process.
- **Study notes:** Main delta vs raw mixer is format subtype and memory mapping behavior; compare process loops side-by-side.

### `sources/multimedia/pipewire/spa/plugins/audiomixer/plugin.c`
- **Purpose:** Plugin entry that enumerates available SPA handle factories.
- **Important symbols/config:** `spa_handle_factory_enum` returns `spa_audiomixer_factory` then `spa_mixer_dsp_factory`.
- **Dependencies:** SPA plugin/log headers; extern factory symbols from mixer source files.
- **Integration role:** Discovery bridge so host can instantiate either raw or DSP mixer node.
- **Risks:** Minimal; ordering of factories can matter for some discovery tooling.
- **Study notes:** Starting point for plugin loading flow.

### `sources/multimedia/pipewire/spa/plugins/audiomixer/test-mix-ops.c`
- **Purpose:** Correctness tests for all C kernels and available SIMD kernels.
- **Important symbols/config:** `run_test` + `compare_mem`; deterministic small vectors for saturation/offset behavior; conditional SIMD checks by CPU flags.
- **Dependencies:** `test-helper.h`, `spa/debug/mem.h`, directly includes `mix-ops.c` for dispatch in test TU.
- **Integration role:** Guards arithmetic correctness across formats and ISA-specific implementations.
- **Risks:** Coverage is focused on representative vectors, not exhaustive/randomized; relies on exact byte equality.
- **Study notes:** Best quick validation for clamp semantics and SIMD equivalence to scalar outputs.

