# Research: sources/multimedia/pipewire/spa/plugins/audioconvert/spa-resample-dump-coeffs.c

Source group: `group-025578-f849ebac7850`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/pipewire/spa/plugins/audioconvert/law.h`
- **Purpose:** Fast G.711 A-law / µ-law ↔ float conversion helpers for audioconvert format ops.
- **Important symbols:** `alaw_to_f32()`, `ulaw_to_f32()` (256-entry decode LUTs), `f32_to_alaw()` (0x2000 LUT), `f32_to_ulaw()` (0x4000 LUT), index formulas using `F32_TO_S16()` and offsets.
- **Dependencies:** Requires `uint8_t`, `int16_t`, and macros `S16_TO_F32` / `F32_TO_S16` from surrounding fmt code.
- **Integration role:** Used by sample-format conversion paths to avoid branchy companding math.
- **Risks / study notes:** Very large static tables (size/cache cost), hard to audit manually, and correctness depends on exact scaling/clamping behavior of `F32_TO_S16`.

---

### `sources/multimedia/pipewire/spa/plugins/audioconvert/meson.build`
- **Purpose:** Defines build graph for audioconvert plugin, SIMD variant libs, resampler coefficient generation tool, tests, and benchmarks.
- **Important symbols/config:** `simd_cargs`, `simd_dependencies`, per-ISA static libs (`*_sse`, `*_avx2`, `*_neon`, `*_rvv`), `spa-resample-dump-coeffs` custom target producing `resample-native-precomp.h`.
- **Dependencies:** `spa_dep`, `mathlib`, CPU feature options (`have_sse*`, `have_avx*`, `have_neon`, `have_rvv`), `sndfile_dep` for CLI resampler tool.
- **Integration role:** Central composition point linking scalar+SIMD objects into `audioconvert_lib` and final `spa-audioconvert` shared plugin.
- **Risks / study notes:** Heavy use of `-O3/-Ofast` (numerics/strictness tradeoffs), feature-flag combinatorics can hide build regressions, and precomputed-coeff tuple config affects runtime behavior reproducibility.

---

### `sources/multimedia/pipewire/spa/plugins/audioconvert/peaks-ops-c.c`
- **Purpose:** Scalar fallback for peak analysis.
- **Important symbols:** `peaks_min_max_c()` computes min/max over float block; `peaks_abs_max_c()` computes max absolute sample.
- **Dependencies:** `math.h` (`fminf`, `fmaxf`, `fabsf`), `peaks-ops.h`.
- **Integration role:** Baseline implementation always available and used when SIMD path unavailable.
- **Risks / study notes:** Straightforward; per-sample libm calls may be slower than branchless intrinsics on hot paths.

---

### `sources/multimedia/pipewire/spa/plugins/audioconvert/peaks-ops-sse.c`
- **Purpose:** SSE-accelerated peak analysis.
- **Important symbols:** Horizontal reducers `hmin_ps()` / `hmax_ps()`, vectorized `peaks_min_max_sse()` and `peaks_abs_max_sse()`, alignment pre-loop via `SPA_IS_ALIGNED`.
- **Dependencies:** `<xmmintrin.h>`, `SPA_IS_ALIGNED` macro.
- **Integration role:** Selected by dispatch table when CPU supports SSE.
- **Risks / study notes:** Uses aligned loads (`_mm_load_ps`) after alignment peel; correctness relies on peel logic and sample pointer validity.

---

### `sources/multimedia/pipewire/spa/plugins/audioconvert/peaks-ops.c`
- **Purpose:** Runtime dispatch/initialization for peaks backend.
- **Important symbols:** `peaks_table[]`, `find_peaks_info()`, `peaks_init()`, `MATCH_CPU_FLAGS`.
- **Dependencies:** SPA CPU/log/defs headers; backend functions from `peaks-ops-c.c` and optional SIMD files.
- **Integration role:** Binds `struct peaks` function pointers (`min_max`, `abs_max`, `free`) based on `cpu_flags`.
- **Risks / study notes:** First-match dispatch order matters; feature mask assumptions must match build-time `HAVE_*` defines.

---

### `sources/multimedia/pipewire/spa/plugins/audioconvert/peaks-ops.h`
- **Purpose:** Public internal interface for peaks subsystem.
- **Important symbols:** `struct peaks`, call macros (`peaks_min_max`, `peaks_abs_max`), `peaks_init()`, per-arch function declarations.
- **Dependencies:** SPA defs/log; external `resample_log_topic`.
- **Integration role:** Shared contract between dispatch layer and arch-specific implementations.
- **Risks / study notes:** `SPA_LOG_TOPIC_DEFAULT` is redirected here; include-order side effects are possible if reused unexpectedly.

---

### `sources/multimedia/pipewire/spa/plugins/audioconvert/plugin.c`
- **Purpose:** SPA plugin entry point exposing handle factories.
- **Important symbols:** `spa_handle_factory_enum()`, exported factories `spa_audioconvert_factory`, `spa_audioadapter_factory`.
- **Dependencies:** SPA plugin/log APIs.
- **Integration role:** Loader-visible factory enumeration; index `0/1` defines plugin factory order.
- **Risks / study notes:** Minimal; stable ABI behavior depends on keeping enumeration logic consistent.

---

### `sources/multimedia/pipewire/spa/plugins/audioconvert/resample-native-avx2.c`
- **Purpose:** AVX2+FMA inner products for full/interpolated resampling.
- **Important symbols:** `inner_product_avx2()`, `inner_product_ip_avx2()`, macro expansions `MAKE_RESAMPLER_FULL/INTER(avx2)`.
- **Dependencies:** `resample-native-impl.h`, `<immintrin.h>`, build flags enabling AVX2+FMA.
- **Integration role:** High-throughput backend used by native resampler dispatch.
- **Risks / study notes:** Assumes tap counts/layout compatible with 16/8-step unrolling; relies on compile-time ISA gating to avoid illegal instructions.

---

### `sources/multimedia/pipewire/spa/plugins/audioconvert/resample-native-c.c`
- **Purpose:** Scalar reference inner products for native resampler.
- **Important symbols:** `inner_product_c()`, `inner_product_ip_c()`, pairwise summation pattern, `MAKE_RESAMPLER_*`.
- **Dependencies:** `resample-native-impl.h`.
- **Integration role:** Universal fallback and correctness baseline.
- **Risks / study notes:** Pairwise loop assumes even tap handling via `n_taps/2` with mirrored indices (tap sizing constraints must hold).

---

### `sources/multimedia/pipewire/spa/plugins/audioconvert/resample-native-impl.h`
- **Purpose:** Shared fixed-point math, data structures, and codegen macros for all native resampler backends.
- **Important symbols:** `struct fixp`, `struct native_data`, `struct resample_info`, `MAKE_RESAMPLER_COPY/FULL/INTER`, `INC` phase advancement.
- **Dependencies:** `resample.h`, SPA defs/log.
- **Integration role:** Core template layer generating backend `do_resample_*_*` functions and common ABI.
- **Risks / study notes:** Macro-heavy design is efficient but harder to debug; many assumptions (tap alignment, phase math, buffer bounds) are implicit.

---

### `sources/multimedia/pipewire/spa/plugins/audioconvert/resample-native-neon.c`
- **Purpose:** ARM NEON optimized inner products (AArch64 and ARM32 paths).
- **Important symbols:** `inner_product_neon()`, `inner_product_ip_neon()`, inline asm kernels, `MAKE_RESAMPLER_FULL/INTER(neon)`.
- **Dependencies:** `resample-native-impl.h`, `<arm_neon.h>`.
- **Integration role:** SIMD backend for ARM builds.
- **Risks / study notes:** Inline assembly is architecture-specific and maintenance-heavy; register/clobber correctness is critical.

---

### `sources/multimedia/pipewire/spa/plugins/audioconvert/resample-native-sse.c`
- **Purpose:** SSE optimized inner products for native resampling.
- **Important symbols:** `inner_product_sse()`, `inner_product_ip_sse()`, unrolled 8-sample accumulation.
- **Dependencies:** `resample-native-impl.h`, `<xmmintrin.h>`.
- **Integration role:** x86 SIMD backend used when SSE path selected.
- **Risks / study notes:** Uses `_mm_load_ps` on taps (requires aligned filter storage) and `_mm_loadu_ps` on source (safe for arbitrary source alignment).

---

### `sources/multimedia/pipewire/spa/plugins/audioconvert/resample-native-ssse3.c`
- **Purpose:** SSSE3 backend optimized for slow unaligned-load CPUs using `alignr` patterns.
- **Important symbols:** alignment-switch (`SPA_PTR_ALIGNMENT`), `inner_product_ssse3()`, `inner_product_ip_ssse3()`.
- **Dependencies:** `resample-native-impl.h`, `<tmmintrin.h>`.
- **Integration role:** Specialized x86 path selected with SSSE3 + `SPA_CPU_FLAG_SLOW_UNALIGNED`.
- **Risks / study notes:** Reads from `s-1/s-2/s-3` in some alignment cases; correctness/safety relies on caller-provided readable headroom assumptions.

---

### `sources/multimedia/pipewire/spa/plugins/audioconvert/resample-native.c`
- **Purpose:** Main native resampler implementation: filter design, runtime backend selection, rate/phase processing, history buffering.
- **Important symbols/config:** quality tables per window (`exp`, `blackman`, `kaiser`), `build_filter()`, `find_resample_info()`, `impl_native_process()`, fixed-point rate update, optional precomputed coeff inclusion.
- **Dependencies:** SPA audio format/overflow utilities, `resample-native-impl.h`, optional `resample-native-precomp.h`.
- **Integration role:** Core DSP engine behind `resample_native_init()`.
- **Risks / study notes:** Complex state machine (history/refill/resubmit), many numeric constraints (`MAX_TAPS`, phase math), and window parameter defaults strongly affect quality/perf.

---

### `sources/multimedia/pipewire/spa/plugins/audioconvert/resample-peaks.c`
- **Purpose:** Alternative “resample” mode that downsamples by peak envelope (max-abs per output interval) instead of interpolation.
- **Important symbols:** `struct peaks_data`, `resample_peaks_process()`, counters `i_count/o_count`, embedded `struct peaks`.
- **Dependencies:** `peaks-ops.h`, `resample.h`, SPA audio helpers.
- **Integration role:** Plug-in resample strategy initialized by `resample_peaks_init()`.
- **Risks / study notes:** Counter rollover/normalization logic is subtle; multichannel loop updates shared timing counters and assumes identical per-channel chunking.

---

### `sources/multimedia/pipewire/spa/plugins/audioconvert/resample.h`
- **Purpose:** Resampler API and configuration contract.
- **Important symbols:** `struct resample`, `struct resample_config`, window/parameter enums, function-pointer interface, helper mapping from labels.
- **Dependencies:** SPA CPU/log.
- **Integration role:** Common interface consumed by native and peaks resamplers plus CLI/test tooling.
- **Risks / study notes:** Param index reuse across windows (`*_ALPHA` all index `0`) is intentional but can confuse callers if window context is ignored.

---

### `sources/multimedia/pipewire/spa/plugins/audioconvert/spa-resample-dump-coeffs.c`
- **Purpose:** Build-time tool that generates C header data for precomputed resample filter coefficients.
- **Important symbols:** `parse_tuple()`, `dump_coeffs()`, emitted `precomp_coeffs[]` table keyed by `in_rate,out_rate,quality`.
- **Dependencies:** `resample.h`, `resample-native-impl.h`, SPA log/string/result utilities, getopt.
- **Integration role:** Invoked from Meson custom target to create `resample-native-precomp.h`.
- **Risks / study notes:** Uses fixed-size tuple buffer and `strncpy`; malformed/long tuple input handling deserves attention.

---

### `sources/multimedia/pipewire/spa/plugins/audioconvert/spa-resample.c`
- **Purpose:** Standalone CLI app for file-based resampling via libsndfile and native resampler.
- **Important symbols/config:** option parsing (`-r/-f/-w/-q/-u/-t/-p`), `open_files()`, `do_conversion()` loop with queued input and flushing by delay.
- **Dependencies:** libsndfile, SPA logging/debug/string/result, `resample.h`.
- **Integration role:** Developer/tooling utility for validation and offline conversion.
- **Risks / study notes:** Contains debug-style stderr print for cutoff option; option/error text has minor inconsistencies; buffering logic is non-trivial but representative of streaming use.

---

### `sources/multimedia/pipewire/spa/plugins/audioconvert/test-audioadapter.c`
- **Purpose:** Integration test for audio adapter node setup and reconfiguration behavior.
- **Important symbols:** `setup_context()`, factory discovery via `spa_handle_factory_enum()`, tests `test_init_state()`, `test_split_setup()`, `test_passthrough_setup()`.
- **Dependencies:** SPA node/plugin/audio format APIs, test source factory, SPA log impl.
- **Integration role:** Verifies adapter can follow source and handle port config changes (DSP split and passthrough profiles).
- **Risks / study notes:** Assertion-driven smoke test (not fuzzed); primarily validates control-plane behavior, not DSP output correctness.

