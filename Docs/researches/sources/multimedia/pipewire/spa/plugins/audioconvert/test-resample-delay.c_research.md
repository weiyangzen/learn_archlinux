# Research: sources/multimedia/pipewire/spa/plugins/audioconvert/test-resample-delay.c

Source group: `group-025579-a833848aed89`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/multimedia/pipewire/spa/plugins/audioconvert/test-audioconvert.c](/home/sansha/Github/learn_archlinux/sources/multimedia/pipewire/spa/plugins/audioconvert/test-audioconvert.c)
- **Purpose:** End-to-end behavioral test for SPA audioconvert node: port config transitions (`dsp`/`convert`), format negotiation, channel remap/upmix/downmix correctness.
- **Important symbols/config:** `setup_context()`, `setup_direction()`, `run_convert()`, `struct data` fixtures (`dsp_*`, `conv_*`), channelmix tunables in `items[]` (upmix method, cutoff, levels).
- **Dependencies:** SPA node/param APIs, POD builders/parsers, audio format utils, debug/log helpers, factory lookup via `spa_handle_factory_enum`.
- **Integration role:** Verifies the real node process path (`Start` → buffer setup → `process` → `Suspend`) and validates output bytes against known expected planes/frames.
- **Risks:** Uses exact `memcmp` on float payloads, so algorithmic or SIMD rounding changes can break tests; hardcoded expected remap/upmix values are tightly coupled to channelmix policy constants.
- **Study notes:** Good reference for how PipeWire tests configure `PortConfig` vs per-port `Format`, and how DSP mode maps channels to multiple ports.

### [sources/multimedia/pipewire/spa/plugins/audioconvert/test-channelmix.c](/home/sansha/Github/learn_archlinux/sources/multimedia/pipewire/spa/plugins/audioconvert/test-channelmix.c)
- **Purpose:** Validates channelmix matrix generation across many layout conversions and checks SIMD/C implementation parity for N→M mixing.
- **Important symbols/config:** `test_mix()`, `dump_matrix()`, `CLOSE_ENOUGH`, `_M(...)` masks, `CHANNELMIX_OPTION_UPMIX`, `test_n_m_impl()`.
- **Dependencies:** `channelmix-ops.c`, `test-helper.h` (CPU flags/helpers), SPA logging/assert infrastructure.
- **Integration role:** Guards channel routing/mix coefficient logic that audioconvert relies on for remap/upmix/downmix behavior.
- **Risks:** Expected coefficients are hardcoded; policy tweaks (center/surround gains, RC handling) require broad fixture updates.
- **Study notes:** Useful map of intended matrix semantics per speaker layout (mono/stereo/3.1/5.1/6.1/7.1).

### [sources/multimedia/pipewire/spa/plugins/audioconvert/test-fmt-ops.c](/home/sansha/Github/learn_archlinux/sources/multimedia/pipewire/spa/plugins/audioconvert/test-fmt-ops.c)
- **Purpose:** Comprehensive sample-format conversion test suite (PCM ints, float, 24-bit packed/32, planar/interleaved) including architecture-specific kernels.
- **Important symbols/config:** `run_test()`, `compare_mem()`, `N_SAMPLES`, `N_CHANNELS`, many `test_<fmt>_<fmt>()`, lossless macros tests, `test_noise()`.
- **Dependencies:** `fmt-ops.c`, `test-helper.h`, SPA debug memory dump helpers, CPU feature flags (`SSE2/AVX2/NEON/RVV/...`).
- **Integration role:** Regression net for convert kernels and SIMD dispatch correctness; ensures output exactness and dithering/noise bounds.
- **Risks:** Very strict byte-wise comparisons can be sensitive to rounding-rule changes; runtime SIMD coverage depends on host CPU capability.
- **Study notes:** Best entry point for understanding PipeWire’s exact quantization/clamping expectations and which transforms are intended lossless vs bounded-error.

### [sources/multimedia/pipewire/spa/plugins/audioconvert/test-peaks.c](/home/sansha/Github/learn_archlinux/sources/multimedia/pipewire/spa/plugins/audioconvert/test-peaks.c)
- **Purpose:** Tests peak-analysis operators (min/max and absolute max), including SSE parity against C reference.
- **Important symbols/config:** `test_impl()`, `test_min_max()`, `test_abs_max()`, `peaks_min_max_*`, `peaks_abs_max_*`.
- **Dependencies:** `peaks-ops.c`, `test-helper.h` for CPU flags, SPA logging/asserts.
- **Integration role:** Verifies peak primitives used by metering/analysis paths behave consistently across scalar/SIMD backends.
- **Risks:** Uses exact float equality for SSE-vs-C comparisons; assumes identical reduction ordering/results.
- **Study notes:** Minimal, focused pattern for testing backend dispatch and correctness on random + deterministic vectors.

### [sources/multimedia/pipewire/spa/plugins/audioconvert/test-resample-delay.c](/home/sansha/Github/learn_archlinux/sources/multimedia/pipewire/spa/plugins/audioconvert/test-resample-delay.c)
- **Purpose:** Validates reported resampler delay/phase by estimating delay from input/output signals and comparing with `resample_delay()+resample_phase()`.
- **Important symbols/config:** `difference()`, golden-section `minimum()`, `find_delay()`, `feed_sine()`, `check_delay*()`, CLI options for targeted runs.
- **Dependencies:** `resample.h`, math functions (`sinf/expf/floor/sqrt`), SPA parsing helpers for CLI args.
- **Integration role:** High-value correctness test for latency accounting under copy/full/interp modes, multiple rates, and dynamic rate changes.
- **Risks:** Numerical sensitivity to tolerance/window; `difference()` updates `wb` per-sample (not accumulated), which can skew normalization behavior.
- **Study notes:** Strong reference for black-box verification of DSP latency when white-box internals are hard to reason about.

### [sources/multimedia/pipewire/spa/plugins/audioconvert/test-resample.c](/home/sansha/Github/learn_archlinux/sources/multimedia/pipewire/spa/plugins/audioconvert/test-resample.c)
- **Purpose:** Exercises native resampler processing and consistency of `resample_in_len()`/`resample_out_len()` under varied rates/phase/options.
- **Important symbols/config:** `feed_1()`, `pull_blocks()`, `pull_blocks_out()`, `check_inout_len()`, direct `native_data->phase` injection.
- **Dependencies:** `resample.h`, `resample-native-impl.h`, SPA logging/assert macros.
- **Integration role:** Catches boundary/rounding regressions in block sizing math and phase handling that can cause underruns/overruns.
- **Risks:** Touches private implementation details (`struct native_data`), so refactors can break tests even if public behavior remains valid.
- **Study notes:** Good for understanding expected contract between length prediction APIs and `resample_process()` consumption/production.

### [sources/multimedia/pipewire/spa/plugins/audioconvert/test-source.c](/home/sansha/Github/learn_archlinux/sources/multimedia/pipewire/spa/plugins/audioconvert/test-source.c)
- **Purpose:** Implements a minimal SPA output node used as a test source/plugin with props, format negotiation, buffer queueing, and process loop.
- **Important symbols/config:** `struct impl`, `struct port`, `impl_node_*` method table, `port_set_format()`, `impl_node_port_use_buffers()`, `impl_node_process()`.
- **Dependencies:** SPA handle/node/io/param/pod APIs, log/topic system, list utilities, audio format parsing/building.
- **Integration role:** Provides controllable source behavior for audioconvert/channelmix tests and demonstrates required node-method contracts.
- **Risks:** Factory name is `SPA_NAME_AUDIO_PROCESS_CHANNELMIX` despite being a test source; potential confusion when tracing factory selection.
- **Study notes:** Useful template for writing custom SPA nodes: listener emission, param enumeration, IO wiring, and reusable buffer lifecycle.

### [sources/multimedia/pipewire/spa/plugins/audioconvert/volume-ops-c.c](/home/sansha/Github/learn_archlinux/sources/multimedia/pipewire/spa/plugins/audioconvert/volume-ops-c.c)
- **Purpose:** Scalar reference implementation for applying gain to `float` samples.
- **Important symbols/config:** `volume_f32_c()`, fast paths for `VOLUME_MIN` (zero fill) and `VOLUME_NORM` (copy).
- **Dependencies:** `volume-ops.h`, `memset`, `spa_memcpy`.
- **Integration role:** Baseline backend and fallback when SIMD is unavailable.
- **Risks:** Equality checks on float constants (`== 0.0f/1.0f`) rely on caller passing canonical values.
- **Study notes:** Defines expected semantics that SIMD implementations must match exactly.

### [sources/multimedia/pipewire/spa/plugins/audioconvert/volume-ops-sse.c](/home/sansha/Github/learn_archlinux/sources/multimedia/pipewire/spa/plugins/audioconvert/volume-ops-sse.c)
- **Purpose:** SSE-optimized `float` volume scaling with aligned unrolled vector loop and scalar tail.
- **Important symbols/config:** `volume_f32_sse()`, 16-sample unroll, alignment gate using `SPA_IS_ALIGNED`, `_mm_*` intrinsics.
- **Dependencies:** `volume-ops.h`, `<xmmintrin.h>`.
- **Integration role:** Performance backend selected by CPU dispatch in `volume-ops.c`.
- **Risks:** Requires careful alignment path correctness; tail uses scalar SSE ops per sample (correct but less efficient).
- **Study notes:** Simple SIMD pattern used elsewhere in audioconvert kernels: aligned bulk + safe remainder.

### [sources/multimedia/pipewire/spa/plugins/audioconvert/volume-ops.c](/home/sansha/Github/learn_archlinux/sources/multimedia/pipewire/spa/plugins/audioconvert/volume-ops.c)
- **Purpose:** Runtime backend selector/initializer for volume processing.
- **Important symbols/config:** `volume_table[]`, `find_volume_info()`, `MATCH_CPU_FLAGS`, `volume_init()`, `impl_volume_free()`.
- **Dependencies:** CPU flags API, SPA utility macros, implementations declared in `volume-ops.h`.
- **Integration role:** Connects generic `struct volume` API to architecture-specific function pointers and exposes selected function metadata.
- **Risks:** Dispatch depends on table order; first matching entry wins, so priority changes can affect backend choice.
- **Study notes:** Canonical PipeWire pattern for ops dispatch tables with optional compile-time SIMD entries.

### [sources/multimedia/pipewire/spa/plugins/audioconvert/volume-ops.h](/home/sansha/Github/learn_archlinux/sources/multimedia/pipewire/spa/plugins/audioconvert/volume-ops.h)
- **Purpose:** Public interface for volume processing ops and backend function declarations.
- **Important symbols/config:** `struct volume`, `VOLUME_MIN`, `VOLUME_NORM`, `volume_init`, `volume_process`, `volume_free`, `VOLUME_OPS_MAX_ALIGN`.
- **Dependencies:** SPA defs/audio raw headers, standard C headers for memory/string operations.
- **Integration role:** Shared contract between dispatcher (`volume-ops.c`) and backend implementations (`*-c.c`, `*-sse.c`).
- **Risks:** API assumes caller initializes fields like `cpu_flags`; missing init leads to wrong/no backend.
- **Study notes:** Read first when tracing how higher-level nodes invoke volume kernels.

### [sources/multimedia/pipewire/spa/plugins/audioconvert/wavfile.c](/home/sansha/Github/learn_archlinux/sources/multimedia/pipewire/spa/plugins/audioconvert/wavfile.c)
- **Purpose:** Small WAV writer supporting multiple SPA raw formats (planar and interleaved) and writing proper RIFF/WAVE headers.
- **Important symbols/config:** `struct wav_file`, `format_info[]`, `MAKE_WRITEN_FUNC`, `write_headers()`, `wav_file_open/close/write`.
- **Dependencies:** POSIX I/O (`open/write/lseek/close`), SPA audio format identifiers, `spa_streq`.
- **Integration role:** Utility used by tests/tools to dump converted audio for offline inspection/debug.
- **Risks:** Header sizes use 32-bit lengths (WAV classic limit); `length==0` writes `-1` sentinel, which may not be accepted by all readers.
- **Study notes:** Clear example of handling planar-to-interleaved serialization in fixed-size chunks.

### [sources/multimedia/pipewire/spa/plugins/audioconvert/wavfile.h](/home/sansha/Github/learn_archlinux/sources/multimedia/pipewire/spa/plugins/audioconvert/wavfile.h)
- **Purpose:** Minimal public header for WAV writer abstraction.
- **Important symbols/config:** Opaque `struct wav_file`, `struct wav_file_info` (contains `spa_audio_info`), open/close/write prototypes.
- **Dependencies:** SPA defs and audio format headers.
- **Integration role:** Stable interface for callers without exposing file internals.
- **Risks:** `wav_file_write` argument name `size` represents sample count, so misuse is possible without reading implementation.
- **Study notes:** Keep call sequence strict: `wav_file_open(...,"w",...)` → repeated `wav_file_write()` → `wav_file_close()` to finalize header lengths.

