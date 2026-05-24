# Research: sources/multimedia/pipewire/spa/plugins/filter-graph/audio-dsp-impl.h

Source group: `group-025594-6fc475c3d67c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/spa/plugins/filter-graph/audio-dsp-avx2.c`
- **Purpose:** AVX2/FMA-optimized DSP kernels for mix/sum/mult/linear ops and FFT-side complex math used by filter-graph audio processing.
- **Important symbols/config:** `dsp_mix_gain_avx2`, `dsp_sum_avx2`, `dsp_mult_avx2`, `dsp_linear_avx2`; FFT helpers `dsp_fft_memalloc_avx2`, `dsp_fft_run_avx2`, `dsp_fft_cmul_avx2`, `dsp_fft_cmuladd_avx2`; `FFT_BLOCK=8`; `#ifdef HAVE_FFTW` path reshapes complex layout (`fft_blocked_avx2` / `fft_interleaved_avx2`).
- **Dependencies:** AVX2 intrinsics (`immintrin.h`), SPA alignment macros (`SPA_IS_ALIGNED`), FFTW or PFFFT backend, `audio-dsp-impl.h`.
- **Integration role:** Selected at runtime via `audio-dsp.c` when CPU flags include AVX2+FMA3; provides fast vectorized primitives while falling back to scalar tail loops for leftovers.
- **Risks:** Heavy reliance on alignment and exact buffer sizing; uses `_mm256_fmadd_ps`/`_mm256_fnmadd_ps` (requires FMA); in FFTW inverse path, input is modified in-place by interleaving/scaling step.
- **Study notes:** Compare with SSE/C versions to validate numerical parity and understand ABI expectations for blocked FFT layout.

## `sources/multimedia/pipewire/spa/plugins/filter-graph/audio-dsp-c.c`
- **Purpose:** Scalar/reference DSP implementation, including biquad, delay, and FFT wrapper logic.
- **Important symbols/config:** Core ops (`dsp_clear_c`, `dsp_copy_c`, `dsp_mix_gain_c`, `dsp_mult_c`, `dsp_linear_c`, `dsp_sum_c`), filter ops (`dsp_biquad_run_c`, `dsp_delay_c`), FFT lifecycle (`dsp_fft_new_c`/`free`/`run`/`cmul`/`cmuladd`).
- **Dependencies:** FFTW or PFFFT via `HAVE_FFTW`, SPA API dispatch (`spa_fga_dsp_*`), `biquad.h`.
- **Integration role:** Baseline implementation and also source of non-SIMD pieces (FFT plan create/free) reused by SIMD table entries in `audio-dsp.c`.
- **Risks:** Exact float comparisons (`gain == 1.0f`, etc.) may skip fast path unexpectedly; delay assumes mirrored buffer strategy (`buffer[w]` and `buffer[w+n_buffer]`); inverse FFT scaling differs between FFTW and PFFFT branches by data layout expectations.
- **Study notes:** Use this as correctness oracle when auditing SIMD variants.

## `sources/multimedia/pipewire/spa/plugins/filter-graph/audio-dsp-impl.h`
- **Purpose:** Internal DSP implementation interface and per-arch function prototype generation.
- **Important symbols/config:** `MAKE_*` macros define signatures for clear/copy/mix/sum/linear/mult/biquad/delay and FFT APIs; compile-time guards `HAVE_SSE`, `HAVE_AVX2`.
- **Dependencies:** Public `audio-dsp.h` types (`spa_fga_dsp`, `biquad`).
- **Integration role:** Contract between `audio-dsp.c` dispatch table and architecture-specific source files.
- **Risks:** Signature drift is easy if macros or method table evolve independently.
- **Study notes:** Good map of all DSP entry points expected by runtime interface.

## `sources/multimedia/pipewire/spa/plugins/filter-graph/audio-dsp-sse.c`
- **Purpose:** SSE-optimized DSP kernels, plus SIMD-optimized biquad and delay implementations.
- **Important symbols/config:** `dsp_mix_gain_sse`, `dsp_sum_sse`, `dsp_mult_sse`, `dsp_linear_sse`, `dsp_delay_sse`; extensive biquad specializations (`dsp_biquad*_sse`) for 1/2/4-channel and paired biquad passes; FFT blocked layout with `FFT_BLOCK=4`.
- **Dependencies:** `xmmintrin.h`, SPA alignment helpers, FFTW/PFFFT dual path.
- **Integration role:** Runtime-selected for SSE CPUs; also reused in AVX2 table for biquad/delay in `audio-dsp.c`.
- **Risks:** Complex state updates in biquad vector paths are correctness-sensitive; breaks out early on NULL channel pointers in grouped loops; mixed aligned/unaligned load/store paths must match buffer alignment guarantees.
- **Study notes:** This file carries most per-sample filter SIMD complexity; prioritize unit tests around biquad state continuity.

## `sources/multimedia/pipewire/spa/plugins/filter-graph/audio-dsp.c`
- **Purpose:** Runtime DSP backend selector and `spa_fga_dsp` object constructor.
- **Important symbols/config:** `dsp_table[]` maps CPU flags to method sets; `MATCH_CPU_FLAGS`; `find_dsp_info`; `spa_fga_dsp_new/free`; `pffft_select_cpu(cpu_flags)`.
- **Dependencies:** `spa/support/cpu.h`, `audio-dsp-impl.h`, `pffft.h`.
- **Integration role:** Central dispatch wiring for all DSP consumers (notably convolver/filter graph plugins).
- **Risks:** AVX2 row requires both `SPA_CPU_FLAG_AVX2 | SPA_CPU_FLAG_FMA3`; if missing FMA3, falls back to SSE/C. Mixed row composition (AVX2 for some ops, SSE/C for others) means behavior/perf profile is hybrid by design.
- **Study notes:** Key place to inspect when performance differs across machines.

## `sources/multimedia/pipewire/spa/plugins/filter-graph/audio-dsp.h`
- **Purpose:** Public-ish FilterGraph AudioDSP interface (method vtable + inline wrappers).
- **Important symbols/config:** `struct spa_fga_dsp`, `struct spa_fga_dsp_methods`, `SPA_TYPE_INTERFACE_FILTER_GRAPH_AudioDSP`, wrapper calls like `spa_fga_dsp_fft_run`, `spa_fga_dsp_biquad_run`, etc.
- **Dependencies:** SPA interface/hook macros, `biquad.h`.
- **Integration role:** Stable ABI between filter-graph core/plugins and backend implementations.
- **Risks:** `SPA_VERSION_FGA_DSP_METHODS` is `0`; ABI extension must be carefully versioned.
- **Study notes:** Wrapper layer hides virtual dispatch details; good entry for call graph tracing.

## `sources/multimedia/pipewire/spa/plugins/filter-graph/audio-plugin.h`
- **Purpose:** Plugin interface for filter-graph audio processors and descriptors.
- **Important symbols/config:** `spa_fga_plugin_methods.make_desc`, `spa_fga_descriptor` lifecycle (`instantiate`, `connect_port`, `run`, etc.), port flags/hints (`SPA_FGA_PORT_*`, `SPA_FGA_HINT_*`).
- **Dependencies:** SPA plugin/interface infrastructure.
- **Integration role:** Contract used by `filter-graph.c` to load plugin modules and build graph nodes.
- **Risks:** Host assumes descriptor callbacks and port metadata are coherent; invalid port flags/hints propagate to routing/control UI behavior.
- **Study notes:** Compare with LADSPA/LV2 adapters to see metadata translation.

## `sources/multimedia/pipewire/spa/plugins/filter-graph/biquad.h`
- **Purpose:** Biquad filter type/coeff/state definition and coefficient setup API.
- **Important symbols/config:** `enum biquad_type`, `struct biquad { b0,b1,b2,a1,a2,x1,x2 }`, `biquad_set(...)`.
- **Dependencies:** None beyond C/C++ linkage guards.
- **Integration role:** Shared model for scalar and SIMD biquad runners.
- **Risks:** Runtime assumes coefficients are normalized/formatted consistently with direct-form state update used in implementations.
- **Study notes:** Actual coefficient math lives in separate `biquad.c` (linked from `audioconvert` object extraction).

## `sources/multimedia/pipewire/spa/plugins/filter-graph/convolver.c`
- **Purpose:** Partitioned FFT convolver (single or multi-IR outputs) with optional background processing scaffolding.
- **Important symbols/config:** `struct convolver`, `struct partition`, `partition_new/run/reset/free`, `convolver_new_many`, `convolver_run_many`; block sizing via `next_power_of_two`; partition chain up to 16 entries.
- **Dependencies:** `spa_fga_dsp` FFT/mix/sum API, pthread/semaphore headers (threading code present but currently disabled by `conv->threaded = false`).
- **Integration role:** Core engine for built-in/sofa convolution plugins.
- **Risks:** Memory-heavy allocations per partition/IR; hardcoded partition array length (`16`) can cap very long IR decomposition; threaded path is currently dormant (maintenance risk if re-enabled).
- **Study notes:** Understand overlap-save style accumulation and `precalc` double-buffering to follow latency/perf behavior.

## `sources/multimedia/pipewire/spa/plugins/filter-graph/convolver.h`
- **Purpose:** Public API for convolver creation/reset/run (single and multi-output IR variants).
- **Important symbols/config:** `struct convolver_ir`, `convolver_new[_many]`, `convolver_run[_many]`, `convolver_reset/free`.
- **Dependencies:** `audio-dsp.h`.
- **Integration role:** Thin contract consumed by plugin implementations.
- **Risks:** Caller must provide correctly sized output buffers and consistent block usage assumptions.
- **Study notes:** API is intentionally small; most behavior detail is in `convolver.c`.

## `sources/multimedia/pipewire/spa/plugins/filter-graph/filter-graph.c`
- **Purpose:** Main SPA filter-graph handle implementation: parse graph JSON, load plugins, instantiate/connect/run nodes, expose properties/events.
- **Important symbols/config:** Core structs (`impl`, `graph`, `node`, `port`, `descriptor`, `plugin`, `link`); parsing (`load_graph`, `load_node`, `parse_link`, `parse_volume`, `parse_params`); lifecycle (`impl_activate/deactivate/reset/process`); topology sort (`sort_reset`, `sort_next_node`); external IO mapping (`setup_graph`).
- **Dependencies:** Extensive SPA infra (CPU, loop, plugin loader, pod/json/audio utils), `audio-plugin.h`, `audio-dsp-impl.h`, `dlopen` path via loader, runtime props like `clock.quantum-limit`.
- **Integration role:** Orchestrator tying DSP backend + plugin descriptors into executable graph with control and latency handling.
- **Risks:** Large, stateful parser/constructor with many allocation branches; assumes one incoming link per input port; graph misconfiguration can fail late during setup/activation; latency mismatch only warns, does not auto-compensate.
- **Study notes:** For debugging graph issues, follow flow: `load_graph` → `setup_graph` → `impl_activate` → `impl_process`.

## `sources/multimedia/pipewire/spa/plugins/filter-graph/ladspa.h`
- **Purpose:** Bundled LADSPA 1.1 API definitions for LADSPA plugin bridging.
- **Important symbols/config:** `LADSPA_Descriptor`, port/property/hint macros, `ladspa_descriptor()` entrypoint type.
- **Dependencies:** None (self-contained API header).
- **Integration role:** Used by LADSPA adapter plugin (`plugin_ladspa.c`, not included here) to interface legacy LADSPA plugins.
- **Risks:** External ABI surface; mistakes in adapter mapping (hints, in-place behavior, lifecycle) can cause host-plugin incompatibility.
- **Study notes:** This is canonical reference text; treat as compatibility contract, not implementation logic.

## `sources/multimedia/pipewire/spa/plugins/filter-graph/meson.build`
- **Purpose:** Build orchestration for filter-graph shared library and optional plugin modules/SIMD static libs.
- **Important symbols/config:** SIMD static libs (`filter_graph_sse`, `filter_graph_avx2_fma`, `filter_graph_neon`), baseline `filter_graph_c`; compile defs (`HAVE_SSE`, `HAVE_AVX2`, `HAVE_FMA`, `PFFFT_SIMD_DISABLE`); optional plugins gated by deps (`libmysofa`, `lilv`, `ebur128`, `avfilter`, `onnxruntime`).
- **Dependencies:** SPA core deps, sndfile, mathlib, dynamic loader lib, optional third-party libs.
- **Integration role:** Controls which optimized backends and plugin formats are built/installed.
- **Risks:** Feature matrix depends on toolchain/CPU flags and dep discovery; mismatched compile flags can silently alter runtime backend availability.
- **Study notes:** Check generated compile definitions first when runtime lacks expected SIMD/plugin features.

## `sources/multimedia/pipewire/spa/plugins/filter-graph/pffft.c`
- **Purpose:** Embedded PFFFT implementation (scalar + SIMD variants) with runtime CPU function selection (when built in scalar-dispatch mode).
- **Important symbols/config:** `PFFFT_Setup`; transform pipeline (`pffft_transform`, `pffft_transform_ordered`, `pffft_zreorder`, `pffft_zconvolve*`); SIMD macro abstraction (`HAVE_SSE/HAVE_NEON/HAVE_ALTIVEC`, `PFFFT_SIMD_DISABLE`); CPU routing via `pffft_select_cpu`.
- **Dependencies:** `<spa/support/cpu.h>`, intrinsics for enabled SIMD targets, aligned alloc helpers.
- **Integration role:** FFT backend when FFTW unavailable, and also used for z-domain convolution helpers.
- **Risks:** Strict transform size constraints (`N=(2^a)(3^b)(5^c)` with minimum SIMD-related factors); alignment-critical code paths; large, performance-tuned code is hard to modify safely.
- **Study notes:** Separate “ordered” vs internal packed layout is central; convolver uses internal layout for efficiency.

## `sources/multimedia/pipewire/spa/plugins/filter-graph/pffft.h`
- **Purpose:** Public API for PFFFT setup/transform/reorder/convolution and aligned allocation.
- **Important symbols/config:** `PFFFT_Setup`, `pffft_direction_t`, `pffft_transform_t`, API calls (`pffft_new_setup`, `pffft_transform`, `pffft_zconvolve`, etc.).
- **Dependencies:** Standard C only.
- **Integration role:** Interface consumed by DSP layer (`audio-dsp-c.c`, SIMD files) when FFTW is not used.
- **Risks:** Caller must respect alignment and size restrictions documented in header; misuse can cause incorrect output or crashes.
- **Study notes:** Header comments clearly describe scaling convention (`backward(forward(x)) = N*x`) and reorder semantics; essential for correct inverse scaling logic.

