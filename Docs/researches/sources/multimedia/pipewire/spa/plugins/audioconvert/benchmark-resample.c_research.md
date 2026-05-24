# Research: sources/multimedia/pipewire/spa/plugins/audioconvert/benchmark-resample.c

Source group: `group-025576-3e68f20aad70`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/spa/plugins/audioconvert/audioadapter.c`

- **Purpose**
  - SPA node adapter that wraps a follower node and optionally an `audioconvert` node, exposing a single node interface that can run in passthrough or conversion mode.
- **Important symbols / configuration**
  - `struct impl`: central state (`follower`, `target`, optional `convert`, IO bridges, param flags, mode/state flags).
  - Port-config modes via `reconfigure_mode()`:
    - `passthrough`: `target = follower`
    - `convert` / `dsp`: `target = convert`
  - Param negotiation paths:
    - `negotiate_format()`, `configure_format()`, `negotiate_buffers()`
    - latency/tag propagation via `recalc_latency()` and `recalc_tag()`.
  - Startup config keys:
    - `audio.adapt.follower` (required pointer string)
    - `audio.adapt.converter` (optional converter factory)
    - `adapter.auto-port-config` (JSON auto port config).
- **Dependencies**
  - SPA core node/pod/param APIs, plugin loader, CPU alignment support.
  - `spa_audioconvert_factory` (embedded converter fallback) or external converter factory via plugin loader.
- **Integration role**
  - Acts as a compatibility/coordination layer between graph-facing ports and follower internals.
  - Merges/forwards node and port params/events from follower + converter; handles port index remapping for monitor/converter ports.
  - Owns shared buffer allocation/use when bridging follower↔converter.
- **Risks / edge cases**
  - Complex state transitions (`started`, `ready`, `in_recalc`, `in_set_param`, `recheck_format`) can produce subtle reentrancy/order bugs.
  - Uses sentinel-index partitioning (`0x100000` ranges) for multi-source enum state; easy to regress.
  - Many dynamic behaviors depend on follower/convert flags (alloc, dynamic data, async), with partial failure paths logged but tolerated.
- **Study notes**
  - Start with `impl_init()` → `load_converter()` → `reconfigure_mode()` for lifecycle.
  - Then trace control path: `impl_node_set_param()` and `impl_node_send_command()`.
  - Data path focus: `impl_node_process()` + `follower_ready()` driver behavior.

---

## `sources/multimedia/pipewire/spa/plugins/audioconvert/audioconvert.c`

- **Purpose**
  - Full audio conversion engine SPA node: format conversion, channel mix/upmix/downmix, resampling, optional filter-graph chain, control/MIDI-driven runtime property changes.
- **Important symbols / configuration**
  - Core state:
    - `struct impl` with `dir[2]` (input/output), per-port formats/buffers, `mix`, `resample`, filter-graph slots (`MAX_GRAPH`), scratch buffers, stage graph.
  - Processing pipeline built dynamically by `recalc_stages()` from stage bits:
    - src convert → resample → filter graph(s) → channelmix → dst convert (+ remap / wav tap stages).
  - Node/port params:
    - Node: `EnumPortConfig`, `PortConfig`, `PropInfo`, `Props`.
    - Port: `EnumFormat`, `Format`, `Buffers`, `Meta`, `IO`, `Latency`, `Tag`.
  - Rich runtime props (`apply_props()` / `audioconvert_set_param()`):
    - volume/mute arrays, channelmix tuning, resample quality/config, dither, debug wav output, filter-graph definitions, volume ramp controls.
- **Dependencies**
  - Internal modules: `volume-ops`, `fmt-ops`, `channelmix-ops`, `resample`, `wavfile`.
  - Optional external filter graph plugin via loader (`filter.graph`).
  - SPA node/pod/latency/tag/control utilities and data loop support.
- **Integration role**
  - Main conversion implementation behind `SPA_NAME_AUDIO_CONVERT`, used directly and by `audioadapter`.
  - Exposes configurable multi-port behavior for DSP/convert/control modes, including monitor ports and latency/tag propagation.
  - Bridges control events (MIDI/UMP/property sequences) into live mixing parameters.
- **Risks / edge cases**
  - High complexity in process loop (`impl_node_process()`): many status combinations, offsets, drain/flush semantics, and multi-port buffer bookkeeping.
  - Dynamic graph loading/removal and property forwarding can race with processing unless data-loop synchronization is correct.
  - Memory mapping/unmapping and scratch resize paths must stay consistent with alignment and bounds.
  - Feature interactions (`monitor_passthrough`, adaptive resample, volume ramp, filter graphs) can create hard-to-debug behavior coupling.
- **Study notes**
  - Read in this order: `impl_init()` → `reconfigure_mode()`/format set → `setup_convert()` → `recalc_stages()` → `impl_node_process()`.
  - Keep separate mental models:
    - control plane (params/props/events)
    - data plane (stage chain + buffers)
    - timing plane (`io_position`, `io_rate_match`, latency recompute).

---

## `sources/multimedia/pipewire/spa/plugins/audioconvert/benchmark-fmt-ops.c`

- **Purpose**
  - Micro-benchmark harness for format conversion primitives from `fmt-ops`.
- **Important symbols / configuration**
  - `run_test1()/run_test()/run_testc()` measure throughput in conversions/sec.
  - Test matrix over `sample_sizes` and `channel_counts`; stores in `results[]`, sorted by `compare_func`.
  - CPU-feature gated runs for SIMD variants (`SSE2`, `AVX2`, `RVV`, etc.) using `cpu_flags`.
- **Dependencies**
  - `fmt-ops.h` conversion functions, `test-helper.h` CPU flag probe.
- **Integration role**
  - Developer performance validation tool; not runtime path.
- **Risks / edge cases**
  - Synthetic buffers and fixed loop counts; not representative of full pipeline/cache behavior.
  - “perf” metric is simple ops-per-second from wall-clock; no warmup/statistical treatment.
- **Study notes**
  - Useful for comparing SIMD vs C fallback coverage and spotting missing optimized kernels.

---

## `sources/multimedia/pipewire/spa/plugins/audioconvert/benchmark-resample.c`

- **Purpose**
  - Benchmark driver for `resample` implementations across rate pairs and CPU feature sets.
- **Important symbols / configuration**
  - Iterates `in_rates[]`/`out_rates[]` and `sample_sizes[]`.
  - Runs both “full” and slight-rate-adjust (“inter”, after `resample_update_rate(1.001)`).
  - CPU-targeted runs for C/SSE/SSSE3/AVX2+FMA when available.
- **Dependencies**
  - `resample.h`, `test-helper.h` CPU flags.
- **Integration role**
  - Offline performance characterization for resampler kernels/paths.
- **Risks / edge cases**
  - Fixed 2-channel setup only; does not cover full channel count variability.
  - Throughput-focused; does not assess quality/latency/error characteristics.
- **Study notes**
  - Good starting point when tuning `resample_native_init()` backend selection.

---

## `sources/multimedia/pipewire/spa/plugins/audioconvert/biquad.c`

- **Purpose**
  - Biquad coefficient generator for multiple filter types (low/high-pass, shelf, peaking, notch, allpass, bandpass).
- **Important symbols / configuration**
  - `biquad_set()` dispatches by `enum biquad_type`.
  - Helper functions implement cookbook formulas with defensive clipping and edge-case fallbacks.
  - `set_coefficient()` normalizes by `a0`.
- **Dependencies**
  - `math.h`, `biquad.h`.
- **Integration role**
  - DSP primitive likely consumed by channelmix/filtering code paths that need standard biquad responses.
- **Risks / edge cases**
  - Uses float storage after double math; precision tradeoff.
  - Explicit fallback behaviors at extreme freq/Q values are policy choices and can affect audible edge behavior.
- **Study notes**
  - Verify expected transfer behavior for cutoff in `{0,1}` and `Q<=0`; those branches intentionally shortcut formulas.

---

## `sources/multimedia/pipewire/spa/plugins/audioconvert/biquad.h`

- **Purpose**
  - Public interface for biquad type enum, state struct, and `biquad_set()` initializer.
- **Important symbols / configuration**
  - `enum biquad_type` includes `BQ_RAW` and `BQ_NONE`.
  - `struct biquad` stores coeffs and input history (`x1`, `x2`) used by filter runtime code.
- **Dependencies**
  - C/C++ compatibility guards only.
- **Integration role**
  - Shared contract between coefficient setup and runtime filter processing components.
- **Risks / edge cases**
  - Header comments mention output history (`y1/y2`), but struct only keeps `x1/x2`; actual output history appears managed in other structs (e.g., LR4 path), so readers should not assume direct biquad runtime state here.
- **Study notes**
  - Treat this as initialization/state metadata API, not a complete processing API.

---

## `sources/multimedia/pipewire/spa/plugins/audioconvert/channelmix-ops-avx.c`

- **Purpose**
  - AVX-optimized channelmix copy/volume kernel for float audio planes.
- **Important symbols / configuration**
  - `vol_avx()` fast paths:
    - `vol==0` clear
    - `vol==1` copy
    - else vector multiply with aligned unrolled AVX blocks + scalar tail.
  - Exported `channelmix_copy_avx()` applies diagonal matrix volume per output channel.
- **Dependencies**
  - `immintrin.h`, `channelmix-ops.h`, alignment/macros from SPA helpers.
- **Integration role**
  - SIMD backend selected by higher-level channelmix init for hot-path gain/copy operations.
- **Risks / edge cases**
  - Alignment-sensitive fast path; falls back partially when unaligned.
  - Only implements subset operation (copy/diag gain), not general matrix mixing.
- **Study notes**
  - Compare with C path for correctness and with benchmark tools for SIMD gain.

---

## `sources/multimedia/pipewire/spa/plugins/audioconvert/channelmix-ops-c.c`

- **Purpose**
  - Scalar C reference/portable implementations for channel mixing, upmix/downmix presets, filtering helpers (LR4), delay-convolution effects.
- **Important symbols / configuration**
  - Core helpers: `vol_c`, `conv_c`, `avg_c`, `sub_c`, `lr4_process_c`, `delay_convolve_run_c`.
  - Generic mixer: `channelmix_f32_n_m_c`.
  - Many specialized layout conversions (`2->5.1`, `5.1->2`, `7.1->4`, etc.) use precomputed matrix and flags.
  - Flags alter behavior: `CHANNELMIX_FLAG_ZERO`, `COPY`, `EQUAL`, identity checks.
- **Dependencies**
  - `channelmix-ops.h`, math/float utilities.
- **Integration role**
  - Baseline implementation and fallback when SIMD kernels unavailable; also includes logic-heavy paths (PSD upmix, LR4 filtering) that define canonical behavior.
- **Risks / edge cases**
  - Large set of hand-coded layout functions is maintenance-heavy; easy to introduce matrix/index mistakes.
  - Stateful pieces (`lr4`, delay buffers) require correct lifecycle/reset elsewhere.
- **Study notes**
  - Use this file as behavioral reference when validating optimized backends.
  - Map each layout function against channel mask macros to verify intended speaker semantics.

