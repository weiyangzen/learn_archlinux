# Research: sources/multimedia/pipewire/spa/plugins/test/test-helper.h

Source group: `group-025599-04162a0ffa06`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/pipewire/spa/plugins/test/fakesink.c`

- **Purpose**: Test SPA node that behaves like a sink-side endpoint (1 input port), consuming queued buffers on timer events and signaling `NEED_DATA`.
- **Important symbols/config**:
  - `struct impl` holds SPA node state, timer source, callbacks, and one `struct port`.
  - `struct port` tracks format, `SPA_IO_Buffers`, fixed buffer pool (`MAX_BUFFERS=16`), and `ready` queue.
  - `impl_node_send_command()` handles `Start`/`Pause`, gates on `have_format` and `n_buffers`.
  - `consume_buffer()` dequeues ready buffer, sets chunk/meta header, marks buffer outstanding, updates timing.
  - Factory export: `spa_fakesink_factory` with name `"fakesink"`.
- **Dependencies**: SPA core interfaces (`spa_node`, params/pod APIs, list utils), data loop + data system timerfd integration, logging.
- **Integration role**: Loaded via plugin factory; participates in test graphs as a minimal sink-like node that exercises buffer lifecycle and callback readiness.
- **Risks / gaps**:
  - No real media processing (`render_buffer()` empty).
  - Node-level props are advertised (`SPA_PARAM_Props` read/write) but `enum_params` / `set_param` return `-ENOENT` for all ids.
  - `port_enum_formats()` is `-ENOTSUP`; no format discovery path.
  - Timer progression uses `elapsed_time = buffer_count` (effectively 1ns step), unrealistic timing.
  - `impl_node_port_reuse_buffer()` unsupported.
- **Study notes**: Good reference for minimal sink buffer state machine (`ready` queue + `outstanding` flag), timer-driven pull/consume, and SPA hook/event emission.

## FILE: `sources/multimedia/pipewire/spa/plugins/test/fakesrc.c`

- **Purpose**: Test SPA source node (1 output port) that produces buffers on timer events and signals `HAVE_DATA`.
- **Important symbols/config**:
  - `struct props { pattern; }` with `SPA_PARAM_Props` support (`patternType`).
  - `struct port` uses `empty` queue for reusable output buffers.
  - `make_buffer()` pops from `empty`, fills metadata/chunk, publishes through `SPA_IO_Buffers`.
  - `reuse_buffer()` requeues returned buffers and restarts timer after underrun.
  - Factory export: `spa_fakesrc_factory` with name `"fakesrc"`.
- **Dependencies**: Same SPA node/param/pod/list/log/timerfd stack as `fakesink`, plus props parsing (`spa_pod_parse_object`).
- **Integration role**: Minimal synthetic producer for tests; validates output-side buffer ownership, reuse callbacks, and async readiness.
- **Risks / gaps**:
  - No payload generation (`fill_buffer()` is empty), so “pattern” property has no behavioral effect.
  - `port_enum_formats()` returns `0` immediately; no advertised formats for negotiation.
  - Timer cadence is also effectively 1ns increments (`elapsed_time = buffer_count`).
  - Underrun behavior logs error and halts until buffer reuse; expected in tests but noisy.
- **Study notes**: Useful mirror to `fakesink` for understanding SPA output flow: `HAVE_DATA` publication, downstream reuse, and underrun recovery.

## FILE: `sources/multimedia/pipewire/spa/plugins/test/meson.build`

- **Purpose**: Build/install test SPA plugin shared library.
- **Important symbols/config**:
  - `test_sources = ['fakesrc.c', 'fakesink.c', 'plugin.c']`
  - `shared_library('spa-test', ...)`
  - Install path: `spa_plugindir / 'test'`
  - Dependencies: `spa_dep`, `pthread_lib`
- **Dependencies**: Meson build system, SPA dependency target, pthread.
- **Integration role**: Produces loadable module containing both factories, discoverable under SPA plugin dir.
- **Risks / gaps**: Minimal build recipe; no per-file compile flags or test-only guards here.

## FILE: `sources/multimedia/pipewire/spa/plugins/test/plugin.c`

- **Purpose**: Plugin entry point exposing factory enumeration for this module.
- **Important symbols/config**:
  - Extern factories: `spa_fakesrc_factory`, `spa_fakesink_factory`
  - `spa_handle_factory_enum()` returns index `0 -> fakesrc`, `1 -> fakesink`, else `0` (end).
- **Dependencies**: SPA plugin ABI (`spa/support/plugin.h`), logging topic registration macro.
- **Integration role**: Required glue so SPA loader can discover/create test node handles.
- **Risks / gaps**: Static ordering dependency by index; simple and conventional.

## FILE: `sources/multimedia/pipewire/spa/plugins/test/test-helper.h`

- **Purpose**: Test utility helpers for dynamic plugin loading and CPU flag discovery.
- **Important symbols/config**:
  - `get_factory()` iterates exported factories by name/version.
  - `load_handle()` resolves `SPA_PLUGIN_DIR` (fallback `PLUGINDIR`), `dlopen`s library, finds enum symbol, alloc/init handle.
  - `get_cpu_flags()` loads `support/libspa-support.so`, gets `SPA_TYPE_INTERFACE_CPU`, reads `spa_cpu_get_flags`.
- **Dependencies**: `dlopen/dlsym/dlclose`, env var `SPA_PLUGIN_DIR`, SPA factory and CPU interfaces.
- **Integration role**: Shared helper for tests to instantiate plugin handles without hard-linking modules.
- **Risks / gaps**:
  - `load_handle()` returns only `spa_handle*`; `dlopen` handle is not tracked for later `dlclose` by caller.
  - `get_cpu_flags()` frees handle directly (`free(handle)`) without explicit `handle->clear`, which may skip resource teardown for handles that require it.
  - Uses `alloca` for path buffer (fine here, but stack-based and non-portable style concern).
- **Study notes**: Demonstrates canonical SPA runtime discovery path (plugin path -> enum function -> factory lookup -> handle init).

