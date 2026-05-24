# Research: sources/multimedia/pipewire/doc/examples/tutorial1.c

Source group: `group-025528-4bf0cffa1981`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/doc/examples/meson.build`
- **Purpose**: Builds PipeWire documentation tutorial executables (`tutorial1`…`tutorial7`) when Meson `examples` option is enabled.
- **Important symbols/config**:
  - `tutorials` list drives target generation.
  - `get_option('examples').allowed()` gates build; `subdir_done()` exits early if disabled.
  - `dependencies: [ pipewire_dep, mathlib ]` links PipeWire and math library.
  - `install: installed_tests_enabled`, `install_dir: installed_tests_execdir / 'examples'` ties install to test-install mode.
- **Dependencies**: Meson options/variables from parent build (`pipewire_dep`, `mathlib`, install dirs).
- **Integration role**: Documentation examples are first-class build targets; can be installed as test executables.
- **Risks**:
  - Assumes each `tutorialN.c` exists and compiles; missing file breaks build.
  - Shared dependency set may be broader than needed per tutorial.
- **Study notes**: Good reference for scalable Meson target generation via `foreach` over tutorial names.

## `sources/multimedia/pipewire/doc/examples/tutorial1.c`
- **Purpose**: Minimal PipeWire init/version sanity example.
- **Important symbols/config**:
  - `pw_init(&argc, &argv)`.
  - `pw_get_headers_version()` vs `pw_get_library_version()` printed to show compile-time vs runtime linkage.
- **Dependencies**: `pipewire/pipewire.h`, stdio output.
- **Integration role**: Baseline “is PipeWire wired correctly” test before event-loop or streaming examples.
- **Risks**:
  - No `pw_deinit()` call (often fine in short-lived demo, but worth noting).
  - No error handling (intentionally minimal).
- **Study notes**: Useful to detect ABI/version mismatch quickly.

## `sources/multimedia/pipewire/doc/examples/tutorial2.c`
- **Purpose**: Connect to PipeWire core and enumerate global registry objects continuously.
- **Important symbols/config**:
  - Main objects: `pw_main_loop`, `pw_context`, `pw_core`, `pw_registry`.
  - Listener: `pw_registry_add_listener(..., registry_events, NULL)`.
  - Callback `registry_event_global` logs `id`, `type`, `version`.
- **Dependencies**: PipeWire core/registry APIs and SPA hook/listener mechanism.
- **Integration role**: First event-driven discovery pattern for remote objects in PipeWire graph.
- **Risks**:
  - No null/error checks after allocations/connect calls.
  - `pw_main_loop_run()` blocks indefinitely until externally terminated.
- **Study notes**: Canonical skeleton for setup/connect/listen/cleanup lifecycle.

## `sources/multimedia/pipewire/doc/examples/tutorial3.c`
- **Purpose**: Adds a synchronous “roundtrip” barrier on top of registry enumeration.
- **Important symbols/config**:
  - `roundtrip_data { pending, loop }`.
  - `pw_core_sync(core, PW_ID_CORE, 0)` issues sync request.
  - `on_core_done` quits loop when matching `seq` is observed.
  - Temporary core listener removed via `spa_hook_remove`.
- **Dependencies**: Same as tutorial2 plus `pw_core_events.done`.
- **Integration role**: Demonstrates waiting for server-side state propagation before proceeding/teardown.
- **Risks**:
  - Reuses main loop for roundtrip; behavior depends on callback ordering.
  - Limited error handling; only logs negative `pw_main_loop_run` result.
- **Study notes**: Key pattern when code must wait for async registry events deterministically.

## `sources/multimedia/pipewire/doc/examples/tutorial4.c`
- **Purpose**: Generate and play a synthesized sine-wave audio stream.
- **Important symbols/config**:
  - Audio constants: `DEFAULT_RATE=44100`, `DEFAULT_CHANNELS=2`, `DEFAULT_VOLUME=0.7`.
  - `pw_stream_new_simple` with media props (`Audio`/`Playback`/`Music`).
  - `on_process` dequeues buffer, writes interleaved `int16_t` PCM, requeues.
  - Format negotiation via `spa_format_audio_raw_build` (`SPA_AUDIO_FORMAT_S16`).
  - Connect flags include `PW_STREAM_FLAG_RT_PROCESS`.
- **Dependencies**: PipeWire stream API, SPA audio format utils, `math.h` (`sin`), `mathlib` link.
- **Integration role**: First real-time producer example using PipeWire buffer lifecycle.
- **Risks**:
  - Hard-coded format/rate/channels; no runtime renegotiation handling.
  - Minimal buffer null checks; no stream state/error callbacks.
  - Real-time callback should avoid heavy operations (example is lightweight).
- **Study notes**: Good reference for dequeue/fill/chunk metadata/queue workflow.

## `sources/multimedia/pipewire/doc/examples/tutorial5.c`
- **Purpose**: Capture video frames and inspect negotiated raw video format.
- **Important symbols/config**:
  - Stream props (`Video`/`Capture`/`Camera`), optional `PW_KEY_TARGET_OBJECT` from argv.
  - `on_param_changed` parses `SPA_PARAM_Format` and stores `spa_video_info`.
  - Supported format choice/ranges built via SPA POD builder.
  - `on_process` reports frame chunk size and requeues buffer.
- **Dependencies**: SPA video format/debug/type-info headers + PipeWire stream APIs.
- **Integration role**: Demonstrates format negotiation + frame consumption path for capture sources.
- **Risks**:
  - No actual rendering/copy implementation (placeholder only).
  - Limited validation for buffer planes/stride-specific handling.
  - No explicit stream-state/error callback handling.
- **Study notes**: Useful template for format introspection before allocating render/processing resources.

## `sources/multimedia/pipewire/doc/examples/tutorial6.c`
- **Purpose**: Bind to a `Client` object from registry and print its properties.
- **Important symbols/config**:
  - `struct data` keeps loop/context/core/registry plus bound `pw_client`.
  - Registry callback filters `type == PW_TYPE_INTERFACE_Client`, then `pw_registry_bind`.
  - `client_info` prints `info->id` and iterates `info->props`, then quits loop.
- **Dependencies**: PipeWire registry binding APIs, client event API, SPA dict iteration.
- **Integration role**: Example of typed object binding from generic registry announcements.
- **Risks**:
  - Binds first seen client only; selection logic is simplistic.
  - No null/error checks on context/core/registry/bind.
  - Potentially quits before discovering other relevant objects.
- **Study notes**: Core pattern for “discover by type, bind, subscribe to typed events”.

## `sources/multimedia/pipewire/doc/examples/tutorial7.c`
- **Purpose**: Build a simple real-time audio DSP filter with input/output DSP ports.
- **Important symbols/config**:
  - Uses `pw_filter_new_simple` and `pw_filter_add_port` for mono float DSP ports.
  - `on_process` pulls DSP buffers via `pw_filter_get_dsp_buffer`, passthrough `memcpy`.
  - Sets process latency param with `spa_process_latency_build`.
  - Connects with `PW_FILTER_FLAG_RT_PROCESS`.
  - Signal handlers (`SIGINT`, `SIGTERM`) trigger clean loop exit.
- **Dependencies**: PipeWire filter API, SPA pod/latency utils, libc signal/memory/math headers.
- **Integration role**: Entry-level plugin-style processing node, closer to real DSP application structure than stream examples.
- **Risks**:
  - RT callback must remain lock-free/allocation-free; example complies but extensions may violate.
  - Minimal failure-path handling (connect failure prints generic error).
  - Port user-data struct exists but unused in snippet.
- **Study notes**: Strong starting point for custom effects; extend `on_process` with DSP while preserving RT constraints.

