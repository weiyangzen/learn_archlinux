# Research: sources/multimedia/pipewire/doc/dox/tutorial/tutorial6.dox

Source group: `group-025527-0e03a10df78f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/doc/dox/tutorial/index.dox`
- **Purpose**: Doxygen landing page for the PipeWire API tutorial series; defines learning flow and points to examples.
- **Important symbols/configuration**: `\page page_tutorial`, `\subpage page_tutorial1..7`, `\ref`, `\snippet`.
- **Dependencies**: Doxygen processing, referenced tutorial pages, referenced example sources (`audio-src.c`, `video-play.c`), and `page_examples`.
- **Integration role**: Navigation hub tying tutorial parts and example programs into generated docs.
- **Risks**: Broken doc links/snippets if referenced pages/files drift or are renamed.
- **Study notes**: Use this file first to map tutorial progression and locate practical example entry points.

## `sources/multimedia/pipewire/doc/dox/tutorial/tutorial1.dox`
- **Purpose**: Intro/getting-started tutorial for minimal PipeWire app setup and compilation.
- **Important symbols/configuration**: `pw_init()`, `pkg-config --cflags --libs libpipewire-0.3`, minimal `meson.build` dependency example.
- **Dependencies**: `tutorial1.c` snippet, PipeWire dev package exposing `libpipewire-0.3.pc`, GCC/Meson toolchains.
- **Integration role**: Baseline prerequisite for all later tutorials (initialization and build wiring).
- **Risks**: Version-suffixed pkg-config name can change; tutorial sample output versions may become stale.
- **Study notes**: Treat this as environment validation before moving to runtime/event-loop tutorials.

## `sources/multimedia/pipewire/doc/dox/tutorial/tutorial2.dox`
- **Purpose**: Shows daemon connection and global object enumeration through registry events.
- **Important symbols/configuration**: `pw_main_loop_new`, `pw_context_new`, `pw_context_connect`, `pw_core_get_registry`, `pw_registry_add_listener`, `pw_registry_events.global`, `pw_main_loop_run`.
- **Dependencies**: Core PipeWire client types (`pw_loop`, `pw_main_loop`, `pw_context`, `pw_core`, `pw_registry`), SPA hook utilities.
- **Integration role**: Introduces canonical client lifecycle and async event handling pattern used in later parts.
- **Risks**: Tutorial explicitly omits error handling/allocation checks; infinite loop if never quit.
- **Study notes**: Focus on object ownership/lifetime and listener wiring, since these recur in stream/filter examples.

## `sources/multimedia/pipewire/doc/dox/tutorial/tutorial3.dox`
- **Purpose**: Explains forced roundtrip (`sync`/`done`) to know when prior async actions completed.
- **Important symbols/configuration**: `pw_core_add_listener`, `pw_core_sync`, `on_core_done`, `PW_ID_CORE`, `pw_main_loop_quit`, `spa_hook_remove`, teardown (`pw_proxy_destroy`, `pw_core_disconnect`, `pw_context_destroy`, `pw_main_loop_destroy`).
- **Dependencies**: Core event sequencing semantics and SPA return/sequence behavior.
- **Integration role**: Adds deterministic completion boundary and proper teardown discipline.
- **Risks**: Sequence/id matching bugs can deadlock loop exit; double-destroy misuse is called out as error.
- **Study notes**: This is the key pattern for “wait until server caught up” in non-blocking codepaths.

## `sources/multimedia/pipewire/doc/dox/tutorial/tutorial4.dox`
- **Purpose**: First stream tutorial for audio playback (tone generation).
- **Important symbols/configuration**: `pw_stream_new_simple`, stream media keys (`PW_KEY_MEDIA_TYPE/CATEGORY/ROLE`), format pod via `spa_format_audio_raw_build`, `pw_stream_connect` with `PW_DIRECTION_OUTPUT` and flags `AUTOCONNECT|MAP_BUFFERS|RT_PROCESS`, buffer queue/dequeue process flow.
- **Dependencies**: PipeWire stream API, SPA POD/buffer APIs, realtime-safe callback constraints.
- **Integration role**: Establishes stream negotiation + processing callback model for media pipelines.
- **Risks**: `RT_PROCESS` misuse (alloc/I/O/locks) can break realtime behavior; incorrect buffer metadata handling can corrupt playback.
- **Study notes**: Compare `pw_stream_new_simple` convenience path vs `pw_stream_new` manual control path.

## `sources/multimedia/pipewire/doc/dox/tutorial/tutorial5.dox`
- **Purpose**: Video capture stream tutorial with format negotiation and frame handling.
- **Important symbols/configuration**: Capture properties (`Video/Capture/Camera`), optional `PW_KEY_TARGET_OBJECT`, `param_changed` + `process` events, `SPA_PARAM_EnumFormat` with `CHOICE_ENUM` and `CHOICE_RANGE`, `PW_DIRECTION_INPUT`, parsing via `spa_format_parse` and `spa_format_video_raw_parse`.
- **Dependencies**: Stream API plus richer SPA POD format descriptions for video.
- **Integration role**: Extends tutorial4 pattern to negotiated multi-format capture workflows.
- **Risks**: Assuming fixed format before `param_changed`; mishandling NULL/cleared params; selecting too-broad format ranges may increase negotiation complexity.
- **Study notes**: Learn negotiation-first design: consume final agreed format before processing frames.

## `sources/multimedia/pipewire/doc/dox/tutorial/tutorial6.dox`
- **Purpose**: Demonstrates binding registry objects into typed proxies for methods/events.
- **Important symbols/configuration**: `pw_registry_bind`, `pw_client_add_listener`, client `info` event, explicit proxy destruction.
- **Dependencies**: Registry enumeration from tutorial2, proxy/event model.
- **Integration role**: Bridges discovery (`global`) into active interaction with concrete objects.
- **Risks**: Proxy leaks if not destroyed; binding wrong type/version could fail (not deeply covered here).
- **Study notes**: This is the transition from passive introspection to controllable object interaction.

## `sources/multimedia/pipewire/doc/dox/tutorial/tutorial7.dox`
- **Purpose**: Introduces `pw_filter` for realtime DSP processing with input/output ports.
- **Important symbols/configuration**: `pw_filter_new_simple`, media keys (`Audio/Filter/DSP`), `pw_filter_add_port` with `PW_DIRECTION_INPUT/OUTPUT` and `PW_FILTER_PORT_FLAG_MAP_BUFFERS`, DSP format key `PW_KEY_FORMAT_DSP`, `spa_process_latency_build`, `pw_filter_connect` with `PW_FILTER_FLAG_RT_PROCESS`, `pw_filter_get_dsp_buffer`.
- **Dependencies**: PipeWire filter API, SPA process-latency params, external tools for manual graph linking (`pw-link`, Helvum/qpwgraph/Carla).
- **Integration role**: Completes progression from basic client/stream usage to graph-inserted DSP node design.
- **Risks**: Realtime callback safety constraints remain strict; filters are not auto-connected, so testing can appear “silent” without manual links.
- **Study notes**: Key conceptual distinction vs `pw_stream`: filter is graph-processing infrastructure, not standalone source/sink behavior.

