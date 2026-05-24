# Research: sources/multimedia/pipewire/spa/plugins/filter-graph/plugin_ebur128.c

Source group: `group-025595-1ba69340645e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/spa/plugins/filter-graph/plugin_builtin.c`

- **Purpose**: Core built-in filter-graph DSP plugin set for PipeWire SPA; exports many reusable nodes (mixing, biquads, convolver, delay, math utilities, gating, debug, etc.) via factory `filter.graph.plugin.builtin`.
- **Important symbols/config**:
  - Plugin wiring: `struct plugin`, `builtin_descriptor()`, `builtin_plugin_make_desc()`, `impl_init()`.
  - Generic node lifecycle: `builtin_instantiate/connect_port/cleanup`.
  - Major nodes: `mixer`, `bq_*`/`bq_raw`, `convolver`/`convolver2`, `delay`, `param_eq`, `dcblock`, `noisegate`, `zeroramp`, `busy`.
  - JSON-heavy configs: raw biquad coefficients, convolver impulse metadata (`filename`, `offset`, `length`, `channel`, `resample_quality`), `param_eq` filter lists / files.
- **Dependencies**:
  - Internal DSP helpers: `audio-dsp.h`, `biquad.h`, `convolver.h`.
  - SPA infra: JSON parser, overflow helpers, logging, loop support.
  - Optional libraries/features: `sndfile` (`HAVE_SNDFILE`), resampler from spa plugins (`HAVE_SPA_PLUGINS`).
- **Integration role**: This is the “standard library” of filter-graph operators; descriptors expose typed ports + control hints so graph config can compose signal chains without external plugin systems.
- **Risks / sharp edges**:
  - `recip_run()` checks `in[0] == 0.0f` inside sample loop (likely bug; should test `in[n]`).
  - `convolver2_instantiate()` does not obviously clear `ir[]` resources on success (possible leak depending on `convolver_new_many` ownership).
  - `resample_buffer()` non-`HAVE_SPA_PLUGINS` branch logs `impl->log` (undefined symbol in that branch).
  - Several controls allow zero durations (`ramp`, `noisegate` attack/release) -> divide-by-zero behavior possible.
  - `sine` has `Phase` port but run path does not apply it.
- **Study notes**:
  - Descriptor/port patterns are consistent and useful for understanding all other filter-graph plugins.
  - Convolver path is the most complex area (file format dispatch, sample-rate matching, optional resample, latency reporting).
  - `param_eq` supports both EasyEffects-style files and inline JSON filters, including per-channel overrides.

---

## `sources/multimedia/pipewire/spa/plugins/filter-graph/plugin_ebur128.c`

- **Purpose**: Loudness-analysis plugin using libebur128 plus helper node `lufs2gain`; factory `filter.graph.plugin.ebur128`.
- **Important symbols/config**:
  - Analyzer node: `ebur128_desc`, `ebur128_instantiate/activate/run/deactivate`.
  - Config keys: `max-history`, `max-window`, `use-histogram`.
  - Control outputs: momentary/short-term/global/window LUFS, loudness range, sample peak, true peak.
  - Utility node: `lufs2gain_desc` converts LUFS delta to linear gain.
- **Dependencies**: `ebur128.h`, SPA JSON/logging, filter-graph plugin API.
- **Integration role**: Enables in-graph metering and automatic gain-control signal derivation without modifying audio path (audio is passed through from input ports to output ports).
- **Risks / sharp edges**:
  - Averages by `c` for some metrics; if no active input channels and notify ports connected, divide-by-zero is possible.
  - `ebur128_sample_peak(st[i], i, ...)` / `true_peak(..., i, ...)` use channel index `i` though each state is 1-channel; worth verifying against libebur128 expectations.
- **Study notes**:
  - Mode bits are dynamically enabled only for requested outputs, reducing unnecessary libebur128 work.
  - Includes version-specific max-window workaround for ebur128 `1.2.5/1.2.6`.

---

## `sources/multimedia/pipewire/spa/plugins/filter-graph/plugin_ffmpeg.c`

- **Purpose**: Dynamic bridge from filter-graph nodes to arbitrary FFmpeg `libavfilter` audio graphs; factory `filter.graph.plugin.ffmpeg`.
- **Important symbols/config**:
  - Dynamic descriptor builder: `ffmpeg_plugin_make_desc()` parses graph string (passed as descriptor name), discovers in/out pads, creates SPA ports and a latency control port.
  - Runtime: `ffmpeg_instantiate()` builds per-instance graph with `abuffer -> graph -> aformat -> abuffersink`.
  - Processing: `ffmpeg_run()` pushes planar float buffers in, pulls fixed-size chunks out, tracks delay via frame PTS.
- **Dependencies**: `libavfilter`, `libavutil` channel-layout/sample-format APIs, SPA logging.
- **Integration role**: Lets filter-graph consume FFmpeg’s large audio filter ecosystem while preserving SPA node model (ports, run callbacks).
- **Risks / sharp edges**:
  - Many FFmpeg API return values are not validated (`avfilter_init_str`, `avfilter_link`, `avfilter_graph_config`), so failures may surface later as runtime errors.
  - Assumes provided channel buffer pointers exist and match declared layouts; null/mismatch can break processing.
- **Study notes**:
  - Port naming convention is derived from FFmpeg pad names and channel count.
  - Descriptor object owns dynamic graph metadata and must be freed through `desc.free`.

---

## `sources/multimedia/pipewire/spa/plugins/filter-graph/plugin_ladspa.c`

- **Purpose**: LADSPA adapter plugin; loads one LADSPA shared object and exposes its descriptors through SPA filter-graph API; factory `filter.graph.plugin.ladspa`.
- **Important symbols/config**:
  - Loader path flow: `impl_init()` -> `make_search_paths()` -> `load_ladspa_plugin()` -> `ladspa_handle_load_by_path()`.
  - Descriptor bridge: `ladspa_plugin_make_desc()` maps LADSPA ports/ranges/defaults to `spa_fga_port`.
  - Range/default mapping logic: `get_default()`, `ladspa_port_update_ranges()`.
  - Config-ish init keys in `info`: `filter.graph.path`, optional `library.filter-path`.
- **Dependencies**: `dlopen/dlsym`, LADSPA C API (`ladspa.h`), SPA logging/utilities.
- **Integration role**: Legacy plugin compatibility layer for LADSPA effects inside PipeWire filter graphs.
- **Risks / sharp edges**:
  - Path filtering (`library.filter-path`) strips `"../"` segments heuristically; not a full path-normalization/security model.
  - Uses LADSPA descriptor-owned strings for names; lifetime relies on loaded module remaining open.
- **Study notes**:
  - Supports direct absolute path loading (unless path filtering is enabled) and search-path lookup via `LADSPA_PATH`.

---

## `sources/multimedia/pipewire/spa/plugins/filter-graph/plugin_lv2.c`

- **Purpose**: LV2 adapter plugin based on Lilv; instantiates LV2 plugins as filter-graph nodes with optional worker/state/options/log features; factory `filter.graph.plugin.lv2`.
- **Important symbols/config**:
  - Shared world/context cache: static `_context`, `context_ref/unref`, URI map/unmap table.
  - Descriptor builder: `lv2_plugin_make_desc()` maps LV2 port classes/properties to SPA flags/hints/ranges.
  - Runtime instance: `lv2_instantiate()` configures LV2 features (`urid`, buf-size, options, worker schedule, log), optional state restore from JSON config.
  - Worker bridging: `work_schedule()/work_respond()` + `spa_loop_invoke()` between main/data loops.
- **Dependencies**: `lilv`, LV2 extension headers (`atom`, `worker`, `state`, `options`, `log`, `buf-size`), SPA loop/log APIs.
- **Integration role**: Full-featured modern plugin-host bridge for LV2 ecosystem with realtime/non-realtime coordination.
- **Risks / sharp edges**:
  - Global context singleton is not obviously synchronized across threads.
  - Nominal block length option is fixed to `1024` in code, not negotiated per run quantum.
  - State restore expects config keys matching LV2 URIs exactly; mismatch quietly skips restore.
- **Study notes**:
  - Good reference for SPA loop cross-thread invocation patterns.
  - Explicitly handles Atom ports by wiring an empty atom if no external sequence source is provided.

---

## `sources/multimedia/pipewire/spa/plugins/filter-graph/plugin_onnx.c`

- **Purpose**: ONNX Runtime adapter for filter-graph; maps model tensors to SPA audio/control ports using JSON descriptor metadata; factory `filter.graph.plugin.onnx`.
- **Important symbols/config**:
  - Model/session init: `load_model()`.
  - Dynamic descriptor: `onnx_plugin_make_desc()` parses JSON label (must include `filename`), inspects model I/O tensors, applies optional `input-tensors` / `output-tensors` mappings.
  - Tensor mapping semantics via `data`: `port:<name>`, `control:<name>`, `param:rate`, `tensor:<other>`.
  - Runtime block processing: `onnx_run()` accumulates by `blocksize`, runs inference, copies tensor data to/from connected ports.
- **Dependencies**: `onnxruntime_c_api.h`, SPA JSON/logging, filter-graph API.
- **Integration role**: ML inference node for audio/control pipelines, with explicit tensor-to-port wiring.
- **Risks / sharp edges**:
  - Resource management appears incomplete: no obvious release of per-instance `OrtValue` tensors, descriptor `OrtSession`, plugin env/session options in normal cleanup.
  - `blocksize` default handling is fragile; if left zero, run loop can stall (`chunk == 0` path).
  - Several parse/validation returns are not checked consistently (e.g., parse helpers), increasing misconfiguration risk.
- **Study notes**:
  - JSON-in-label approach is unusual but powerful for per-model declarative wiring.
  - Type support exists beyond float tensors, but SPA port exposure is currently float-only for audio/control.

---

## `sources/multimedia/pipewire/spa/plugins/filter-graph/plugin_sofa.c`

- **Purpose**: SOFA-based binaural spatializer (`spatializer`) using `libmysofa` HRTFs + convolver backend; factory `filter.graph.plugin.sofa`.
- **Important symbols/config**:
  - Config keys: `filename` (required), `blocksize`, `tailsize`, `gain`, `latency`.
  - Core flow: load SOFA (`mysofa_open_cached`), build IRs from azimuth/elevation/radius in `spatializer_reload()`, create/update convolvers, crossfade old/new filters in `spatializer_run()`.
  - Control interaction: `control_changed` triggers reload; latency exposed on control output.
- **Dependencies**: `mysofa`, internal `convolver.h`, SPA loop/log/DSP interfaces.
- **Integration role**: Real-time HRTF spatialization node with seamless IR switching coordinated across data/main loops.
- **Risks / sharp edges**:
  - Interpolation path uses temp buffers sized by `quantum_limit`, but loop can iterate `SampleCount` samples; if `SampleCount > quantum_limit`, potential OOB access.
  - Writes latency output `port[6][0]` without null-port guard.
  - SOFA-provided sample delays are currently logged then dropped (not applied).
- **Study notes**:
  - Uses double-convolver crossfade strategy to avoid clicks on position changes.
  - Good example of lock-safe “build new state off-thread, atomically switch, deferred free” pattern.

