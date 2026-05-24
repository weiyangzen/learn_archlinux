# Research: sources/multimedia/pipewire/src/examples/video-play-fixate.c

Source group: `group-025617-092ceba234e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/src/examples/audio-capture.c`
- **Purpose:** Minimal `pw_stream` audio capture client that meters per-channel peak levels in terminal.
- **Key symbols/config:** `struct data`, `on_process`, `on_stream_param_changed`; negotiates `SPA_AUDIO_FORMAT_F32`; media props (`Audio`/`Capture`/`Music`), optional `PW_KEY_TARGET_OBJECT`.
- **Dependencies:** PipeWire stream API, SPA audio format parsing/build helpers, libc math/signal.
- **Integration role:** Canonical example of input stream lifecycle (`dequeue -> inspect -> queue`) with realtime processing callback.
- **Risks:** Assumes interleaved float samples in `datas[0]`; if `buf->datas[0].data == NULL`, function returns without re-queueing buffer.
- **Study notes:** Good starting point for format negotiation + runtime metering; compare with `audio-src.c` for symmetric output side.

## `sources/multimedia/pipewire/src/examples/audio-dsp-filter.c`
- **Purpose:** Pass-through DSP filter using `pw_filter` (mono float in/out).
- **Key symbols/config:** `on_process` uses `pw_filter_get_dsp_buffer`; input/output DSP ports; `SPA_PARAM_ProcessLatency` set to 10 ms.
- **Dependencies:** PipeWire filter API, SPA latency param builder.
- **Integration role:** Demonstrates DSP-port workflow (no explicit `pw_buffer` plumbing in process path).
- **Risks:** Hardcoded mono float DSP format; no transform/guardrails for varying channel layouts.
- **Study notes:** Clear template for inserting custom sample-domain DSP.

## `sources/multimedia/pipewire/src/examples/audio-dsp-sink.c`
- **Purpose:** DSP sink endpoint that consumes audio and prints peak meter.
- **Key symbols/config:** `ALLOC_BUFFERS` path with `.add_buffer/.remove_buffer`; memfd-backed buffer allocation sized by `quantum_limit`.
- **Dependencies:** PipeWire filter API, Linux `memfd_create`/`ftruncate`, SPA data flags.
- **Integration role:** Shows sink-style filter node (`Stream/Input/Audio`) and server-driven buffer allocation callback contract.
- **Risks:** Allocation error paths can leave partially initialized state; Linux-specific memfd behavior.
- **Study notes:** Useful reference for `PW_FILTER_PORT_FLAG_ALLOC_BUFFERS` ownership responsibilities.

## `sources/multimedia/pipewire/src/examples/audio-dsp-sink2.c`
- **Purpose:** Variant sink that requests MemFd buffers via params instead of allocating in callback.
- **Key symbols/config:** Builds `SPA_PARAM_Buffers` object (`size`, `stride`, `dataType=MemFd`) and passes it to `pw_filter_add_port`.
- **Dependencies:** PipeWire filter API, SPA POD builder.
- **Integration role:** Demonstrates consumer-side buffer constraints negotiation at port creation.
- **Risks:** Strictly expects `SPA_DATA_MemFd` in `on_add_buffer`; no fallback path.
- **Study notes:** Good contrast with `audio-dsp-sink.c` for “request buffer type” vs “allocate buffer memory”.

## `sources/multimedia/pipewire/src/examples/audio-dsp-src.c`
- **Purpose:** DSP audio source generating sine wave.
- **Key symbols/config:** `struct port.accumulator`; `on_process` writes `sinf` output to DSP out port.
- **Dependencies:** PipeWire filter API, libc math.
- **Integration role:** Minimal source-node pattern (`Stream/Output/Audio`) with realtime synthesis.
- **Risks:** Fixed freq/volume constants; no runtime controls/param updates.
- **Study notes:** Good baseline for procedural generators before adding controls/automation.

## `sources/multimedia/pipewire/src/examples/audio-src-ring.c`
- **Purpose:** `pw_stream` audio source fed from SPA ringbuffer refilled on loop event.
- **Key symbols/config:** `spa_ringbuffer`; `do_refill` event source; `on_process` reads available frames and zero-fills underrun remainder.
- **Dependencies:** PipeWire stream API, SPA ringbuffer utils, SPA audio format helpers.
- **Integration role:** Demonstrates decoupling producer/consumer timing while keeping RT callback lightweight.
- **Risks:** Always signals refill each process cycle; simple refill policy, no adaptive watermarking.
- **Study notes:** Important pattern for bridging non-RT production into RT stream callback.

## `sources/multimedia/pipewire/src/examples/audio-src-ring2.c`
- **Purpose:** Thread-loop + blocking ringbuffer push model for source production.
- **Key symbols/config:** `push_samples` blocks on eventfd when full; `on_process` consumes and signals free-space via eventfd write.
- **Dependencies:** PipeWire thread loop, SPA ringbuffer, SPA system eventfd APIs.
- **Integration role:** Shows external producer thread feeding PipeWire with backpressure.
- **Risks:** `rand()` size expression does not enforce `MIN_SIZE` as comment implies; `pw_thread_loop_start()` appears called twice.
- **Study notes:** Useful for studying blocking producer semantics and explicit wakeup signaling.

## `sources/multimedia/pipewire/src/examples/audio-src.c`
- **Purpose:** Basic sine-wave playback source via `pw_stream`.
- **Key symbols/config:** `fill_f32`, `on_process`, `SPA_AUDIO_FORMAT_F32`, default 44.1kHz stereo.
- **Dependencies:** PipeWire stream API, SPA audio format utils.
- **Integration role:** Simplest output stream example (producer side).
- **Risks:** Fixed format/rate/channels; no dynamic renegotiation logic.
- **Study notes:** Best first file for understanding `pw_stream_connect` and chunk metadata setup.

## `sources/multimedia/pipewire/src/examples/bluez-session.c`
- **Purpose:** BlueZ SPA device monitor/session example that loads device factories and exports discovered objects/nodes.
- **Key symbols/config:** `impl/object/node` hierarchy; `start_monitor` with `SPA_NAME_API_BLUEZ5_ENUM_DBUS`; device/object listeners.
- **Dependencies:** PipeWire core/context export APIs, SPA device/node/monitor APIs, BlueZ SPA plugin presence.
- **Integration role:** Demonstrates dynamic SPA object discovery, instantiation, and re-export to PipeWire graph.
- **Risks:** Complex lifetime management; mixed handle destruction paths (e.g., `free(node->handle)` vs unload helper) are easy to misuse.
- **Study notes:** Good advanced reference for enumerator-driven object graphs and listener chaining.

## `sources/multimedia/pipewire/src/examples/export-sink.c`
- **Purpose:** Exports custom SPA video sink node and renders incoming frames with SDL.
- **Key symbols/config:** Full `spa_node_methods` implementation; supports format/meta/io param enumeration; `impl_node_process` schedules render via `pw_loop_invoke`.
- **Dependencies:** PipeWire core export API, SPA node interfaces, SDL2, mmap.
- **Integration role:** Producer-independent sink implementation usable by other nodes/streams.
- **Risks:** Several node callbacks are stubs; careful thread-boundary handling required between process context and SDL/UI rendering.
- **Study notes:** Strong reference for implementing SPA nodes manually (not `pw_stream`/`pw_filter` wrappers).

## `sources/multimedia/pipewire/src/examples/export-source.c`
- **Purpose:** Exports custom SPA audio source node with reusable shared buffers.
- **Key symbols/config:** `struct buffer` pool + `empty` list; `impl_port_use_buffers`; `impl_node_process` fills selected buffer and sets `SPA_STATUS_HAVE_DATA`.
- **Dependencies:** PipeWire core export API, SPA node/io/param APIs, mmap.
- **Integration role:** Demonstrates explicit buffer lifecycle (`use_buffers` + `reuse_buffer`) in custom source node.
- **Risks:** Enum format advertises planar variants but `port_set_format` accepts only `S16`/`F32`; potential negotiation mismatch.
- **Study notes:** Good for understanding low-level buffer ownership and output signaling semantics.

## `sources/multimedia/pipewire/src/examples/export-spa-device.c`
- **Purpose:** Loads SPA device factory object and exports it through PipeWire core.
- **Key symbols/config:** `make_device`, `pw_context_find_factory("spa-device-factory")`, module load `libpipewire-module-spa-device-factory`.
- **Dependencies:** PipeWire impl API (`pipewire/impl.h`), SPA device factory module.
- **Integration role:** Minimal bridge from SPA device factory to PipeWire-exported device object.
- **Risks:** Thin error handling/cleanup; assumes module/factory availability.
- **Study notes:** Useful for testing standalone SPA device exports.

## `sources/multimedia/pipewire/src/examples/export-spa.c`
- **Purpose:** Loads SPA node handle and exports node to PipeWire.
- **Key symbols/config:** `make_node`, `pw_context_load_spa_handle`, `pw_core_export`, proxy `bound_props` prints assigned global id.
- **Dependencies:** PipeWire impl API, SPA node factory module.
- **Integration role:** Minimal SPA node export pipeline for arbitrary factory/library inputs.
- **Risks:** Resource/error paths are terse; external factory naming must match runtime installation.
- **Study notes:** Handy smoke-test utility for factory-based node loading.

## `sources/multimedia/pipewire/src/examples/gmain.c`
- **Purpose:** Integrates PipeWire loop iteration into GLib `GMainLoop` via custom `GSource`.
- **Key symbols/config:** `PipeWireSource`, `pipewire_loop_source_dispatch`, registry listener prints globals.
- **Dependencies:** GLib main loop, PipeWire loop/context/core APIs.
- **Integration role:** Interop pattern for apps already driven by GLib event loop.
- **Risks:** Dispatch ignores app callback and always iterates loop; application logic must be listener-driven.
- **Study notes:** Core pattern is `pw_loop_get_fd` + `g_source_add_unix_fd`.

## `sources/multimedia/pipewire/src/examples/internal.c`
- **Purpose:** Builds an in-process graph: audiotest source -> ALSA sink -> explicit link.
- **Key symbols/config:** `pw_context_connect_self`, module loads (`spa-node-factory`, `link-factory`), waits for bound IDs then creates link.
- **Dependencies:** PipeWire impl APIs, installed SPA ALSA/audiotest plugins.
- **Integration role:** Demonstrates self-hosted PipeWire graph without external daemon connection.
- **Risks:** Assumes device path (`hw:0`) and plugin availability; limited failure diagnostics per object creation.
- **Study notes:** Good for understanding object creation/linking against same core.

## `sources/multimedia/pipewire/src/examples/local-v4l2.c`
- **Purpose:** Local graph wiring: V4L2 source node linked to custom SDL-render sink node.
- **Key symbols/config:** Custom `spa_node_methods` sink side + `make_nodes` creates exported sink, local v4l2 source, and link.
- **Dependencies:** PipeWire impl APIs, libspa-v4l2, SDL2.
- **Integration role:** End-to-end in-process video capture/render example with explicit link management.
- **Risks:** Hardware dependency (V4L2 device availability); texture/format negotiation must match SDL capabilities.
- **Study notes:** Good companion to `export-sink.c` for in-process wiring patterns.

## `sources/multimedia/pipewire/src/examples/meson.build`
- **Purpose:** Builds example executables conditionally based on option/dependency availability.
- **Key symbols/config:** Ordered `examples` list; `examples_extra_deps` map; per-example `executable(...)`.
- **Dependencies:** Meson options (`examples`), `pipewire_dep`, `mathlib`, optional `sdl_dep`, `glib2_dep`, `drm_dep`.
- **Integration role:** Canonical build matrix for this examples directory.
- **Risks:** Missing optional deps silently skip examples; test/install behavior tied to `installed_tests_enabled`.
- **Study notes:** File order reflects intended learning progression (simple -> advanced).

## `sources/multimedia/pipewire/src/examples/midi-src.c`
- **Purpose:** MIDI source filter producing periodic UMP note on/off events based on graph sample timeline.
- **Key symbols/config:** `PERIOD_NSEC`; clock continuity handling (`clock_id`, `offset`, `position`); SPA sequence POD generation with `SPA_CONTROL_UMP`.
- **Dependencies:** PipeWire filter API, SPA pod/control APIs.
- **Integration role:** Demonstrates timeline-correct control-event generation in process callback.
- **Risks:** Uses integer period conversion (rounding); fixed 4096-byte MIDI buffer may constrain dense event bursts.
- **Study notes:** Strong reference for sample-time scheduling rather than wall-clock scheduling.

## `sources/multimedia/pipewire/src/examples/sdl.h`
- **Purpose:** SDL2 <-> SPA video format conversion helpers and format enum builder.
- **Key symbols/config:** `sdl_video_formats[]`, `sdl_format_to_id`, `id_to_sdl_format`, `sdl_build_formats`.
- **Dependencies:** SDL2 renderer format info, SPA POD/video format APIs.
- **Integration role:** Shared helper used by many video examples for negotiation payload construction.
- **Risks:** Mapping correctness is endianness-conditional and includes duplicates/UNKNOWN entries; needs maintenance with new formats.
- **Study notes:** Central utility for understanding how examples advertise SDL-supported video formats.

## `sources/multimedia/pipewire/src/examples/utils.h`
- **Purpose:** Small hex encode/decode helpers (used by capability/device-id examples).
- **Key symbols/config:** `encode_hex`, `ascii_hex_to_hex`, `decode_hex`.
- **Dependencies:** libc (`open_memstream`, `strlen`, stdio).
- **Integration role:** Encodes binary device IDs into JSON-safe strings and decodes back.
- **Risks:** `decode_hex` does not validate even-length input before indexing `i+1`.
- **Study notes:** Utility-level file; relevant mostly for device-ID capability negotiation demos.

## `sources/multimedia/pipewire/src/examples/video-dsp-play.c`
- **Purpose:** `pw_filter` video input (DSP F32 RGBA) rendered via SDL.
- **Key symbols/config:** `on_filter_param_changed` expects `SPA_VIDEO_FORMAT_RGBA_F32`; `on_process` converts float pixels to RGBA8 texture.
- **Dependencies:** PipeWire filter API, SPA video DSP format parsing, SDL2.
- **Integration role:** Demonstrates DSP-video consumer port with filter events (`io_changed`, `param_changed`, `process`).
- **Risks:** Assumes valid `SPA_IO_Position` before texture setup; CPU-side conversion cost per frame.
- **Study notes:** Useful for DSP-video interoperability and filter-side buffer dequeue pattern.

## `sources/multimedia/pipewire/src/examples/video-dsp-src.c`
- **Purpose:** DSP video source stream generating synthetic frames + metadata (damage/crop/cursor/header) and tags.
- **Key symbols/config:** `on_process` writes float RGBA pixels; timer-driven `pw_stream_trigger_process`; `on_stream_param_changed` sets buffers/meta requirements.
- **Dependencies:** PipeWire stream API, SPA video/tag/meta helpers.
- **Integration role:** Rich producer example for downstream consumers needing metadata + tag propagation.
- **Risks:** If buffer data is null, function returns without queueing buffer; metadata sizing/offset logic is manual and error-prone.
- **Study notes:** High-value reference for composing multiple video metadata types in one producer.

## `sources/multimedia/pipewire/src/examples/video-play-fixate.c`
- **Purpose:** Advanced video consumer showing format fixation, modifier negotiation, and optional device-ID capability negotiation.
- **Key symbols/config:** `build_format(s)`, capability parsing (`PW_CAPABILITY_DEVICE_ID_NEGOTIATION`, device IDs), renegotiation event, optional DMA import fail emulation.
- **Dependencies:** PipeWire stream/capability APIs, SPA peer/dict/json helpers, DRM modifiers, SDL2, local `utils.h`.
- **Integration role:** End-to-end example of modern negotiation flow before activation (`PW_STREAM_FLAG_INACTIVE`).
- **Risks:** `munmap` uses `d[0].data` instead of mapped pointer in DMA path; fake device/modifier tables are static test fixtures.
- **Study notes:** Best file for studying negotiation state machines and fallback/renegotiation logic.

## `sources/multimedia/pipewire/src/examples/video-play-pull.c`
- **Purpose:** Pull-mode video consumer using `pw_stream_trigger_process`, timer fallback, and `RequestProcess` command handling.
- **Key symbols/config:** Driver stream flag, `have_request_process`/timeout control, cursor+crop metadata rendering.
- **Dependencies:** PipeWire stream API, SPA video/meta APIs, SDL2.
- **Integration role:** Demonstrates consumer-driven scheduling instead of push callbacks only.
- **Risks:** Scheduling logic (driver/lazy/request) is subtle; incorrect timer policy can over/under-trigger processing.
- **Study notes:** Good reference for “active pulling” in graph-driven environments.

## `sources/multimedia/pipewire/src/examples/video-play-reneg.c`
- **Purpose:** Video consumer that periodically renegotiates format (resolution toggle) during streaming.
- **Key symbols/config:** `reneg_format`, periodic timer started in `STREAMING`, standard raw-format buffer constraints update.
- **Dependencies:** PipeWire stream API, SPA video format APIs, SDL2.
- **Integration role:** Shows dynamic format reconfiguration at runtime.
- **Risks:** Repeated texture recreation path does not explicitly destroy prior texture before replacement.
- **Study notes:** Focus file for renegotiation behavior and stream stability under format changes.

## `sources/multimedia/pipewire/src/examples/video-play-sync.c`
- **Purpose:** Video consumer with SyncTimeline metadata support (acquire/release synchronization points).
- **Key symbols/config:** CLI flags `--sync/--release/--force-release`; negotiates `SPA_META_SyncTimeline`; reads/writes sync FDs in `on_process`.
- **Dependencies:** PipeWire stream API, SPA sync-timeline/meta/latency/tag helpers, SDL2.
- **Integration role:** Demonstrates explicit buffer synchronization contract across producer/consumer.
- **Risks:** Blocking `read/write` on sync fds inside process callback can stall if peer misbehaves.
- **Study notes:** Key example for explicit sync semantics and feature-flag negotiation.

## `sources/multimedia/pipewire/src/examples/video-play.c`
- **Purpose:** Standard video input stream renderer with metadata support and optional DSP subtype handling.
- **Key symbols/config:** Handles `SPA_META_Header`, crop, cursor; parses peer capability/tag/latency params; inactive connect then activate on paused.
- **Dependencies:** PipeWire stream API, SPA format/tag/peer/dict/latency utilities, SDL2.
- **Integration role:** Primary “full-featured” playback example for raw + DSP video.
- **Risks:** Complexity in multi-subtype handling and metadata-driven rendering paths; texture lifecycle not aggressively managed across renegotiations.
- **Study notes:** Central reference consumer for many PipeWire stream features in one place.

## `sources/multimedia/pipewire/src/examples/video-src-alloc.c`
- **Purpose:** Video source that allocates and shares its own buffer memory (`PW_STREAM_FLAG_ALLOC_BUFFERS`).
- **Key symbols/config:** `.add_buffer/.remove_buffer` create/map memfd; timer-driven frame production; writes video metadata/cursor/crop.
- **Dependencies:** PipeWire stream API, SPA video/meta APIs, Linux memfd/mmap/fcntl seals.
- **Integration role:** Producer-side memory ownership example for fd-backed shared buffers.
- **Risks:** Linux-specific allocation path; failure handling depends on availability of `memfd_create`.
- **Study notes:** Foundational for understanding custom allocator responsibilities in PipeWire streams.

## `sources/multimedia/pipewire/src/examples/video-src-fixate.c`
- **Purpose:** Source-side modifier/device fixation and capability negotiation with alloc-buffer flow.
- **Key symbols/config:** `build_format`/`fixate_format`, peer capability discovery, inactive connect then activate, fake dmabuf/memfd allocation path.
- **Dependencies:** PipeWire stream/capability APIs, SPA peer/dict/video APIs, DRM modifiers, local `utils.h`.
- **Integration role:** Companion to `video-play-fixate.c` showing producer-side fixation and negotiation announcements.
- **Risks:** `on_stream_remove_buffer` only unmaps/closes in dmabuf-marked path; memfd path can leak; intentional “fake dmabuf” behavior is test-oriented.
- **Study notes:** Best source example for full negotiation lifecycle + dynamic format fixation decisions.

