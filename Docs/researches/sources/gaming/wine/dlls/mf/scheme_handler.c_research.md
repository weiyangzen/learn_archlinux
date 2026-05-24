# Research: sources/gaming/wine/dlls/mf/scheme_handler.c

Source group: `group-018999-406477e519c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/gaming/wine/dlls/mf/sar.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/sar.c)
- **Purpose:** Implements Wine’s Media Foundation audio renderer sink (SAR): one fixed stream sink backed by WASAPI (`IAudioClient`/`IAudioRenderClient`), including clock-state handling, sample queueing, and renderer services.
- **Important symbols/config:** `struct audio_renderer` (multi-interface COM object), `audio_renderer_flags` (`SAR_PREROLLED`, `SAR_SEEKING`, `SAR_ADDING_SILENCE`, etc.), `queued_object` (sample/marker queue), `sar_create_mmdevice()` (endpoint selection via attributes), `audio_renderer_create_audio_client()` (WASAPI init), `audio_renderer_render()` (event-driven buffer fill), `MFCreateAudioRenderer*()` exports.
- **Dependencies:** MF core/event APIs (`IMFMediaSink`, `IMFStreamSink`, `IMFPresentationClock`, `IMFMediaEventQueue`, work items), MMDevice/WASAPI (`IMMDevice`, `IAudioClient`, `IAudioClock`, volume services), Wine list/debug utilities.
- **Integration role:** Serves as the concrete audio sink used by topologies; exposes audio services (`MR_POLICY_VOLUME_SERVICE`, `MR_STREAM_VOLUME_SERVICE`, `MR_AUDIO_POLICY_SERVICE`) and presentation time source; recognized by session logic through `mf_is_sar_sink()`.
- **Risks/limitations:** Playback rate support is effectively `0.0` (scrub) or `1.0` only; audio policy methods are stubs (`E_NOTIMPL`); format path currently locks to device mix format (no explicit conversion/resampling strategy here); many failures only log warnings and continue, so degraded behavior can be silent.
- **Study notes:** Trace this lifecycle for behavior debugging: `SetCurrentMediaType` -> `audio_renderer_create_audio_client` -> clock start/restart -> `MEStreamSinkRequestSample`/`ProcessSample` -> render callback loop -> marker/end-of-segment silence handling.

## [sources/gaming/wine/dlls/mf/scheme_handler.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/scheme_handler.c)
- **Purpose:** Generic asynchronous `IMFSchemeHandler` implementation with pluggable byte-stream creation, used for `file:` and URLMON-backed schemes.
- **Important symbols/config:** `struct scheme_handler` (handler + async callback + cached resolver), `create_object_context` (url/flags/props payload), `scheme_handler_result` (maps caller async result to created object), `BeginCreateObject`/`EndCreateObject`/`CancelObjectCreation`, callback `Invoke()` that creates stream then optionally resolves media source.
- **Dependencies:** MF async primitives (`MFCreateAsyncResult`, `MFPutWorkItemEx`), `IMFSourceResolver`, file path/url helpers (`PathCreateFromUrlW`, `URLOpenBlockingStreamW`), byte-stream creators (`MFCreateFile`, `MFCreateMFByteStreamOnStream`).
- **Integration role:** Bridges URL-to-object creation for MF source resolution pipeline; constructors `file_scheme_handler_construct()` and `urlmon_scheme_handler_construct()` select concrete stream creation behavior.
- **Risks/limitations:** Cancellation is result-list based and does not abort in-flight I/O work; URLMON path uses blocking stream open in async callback worker; content type is forced to `"application/octet-stream"` for URLMON streams, which may reduce type specificity.
- **Study notes:** For failures, inspect status propagation chain: callback `Invoke()` -> stored `scheme_handler_result` -> `IMFAsyncResult_SetStatus(caller, hr)` -> `EndCreateObject()` retrieval.

## [sources/gaming/wine/dlls/mf/session.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/mf/session.c)
- **Purpose:** Core Media Foundation session orchestrator (`IMFMediaSession`) implementing topology management, command/state transitions, event routing, clock/rate control, and sample flow across sources/transforms/sinks.
- **Important symbols/config:** `struct media_session` (global state), command queue via `session_op` and `session_command` enum, detailed transition FSM in `command_state`, topology runtime graph via `topo_node`/`media_source`/`media_sink`, transform buffering via `transform_stream`.
- **Dependencies:** MF session/event/clock/topology APIs, `IMFTopoLoader`, `IMFQualityManager`, sink/source event generators, transform APIs (`IMFTransform`), renderer service access (`MFGetService`), Wine list/debug helpers.
- **Integration role:** Central coordinator tying together resolved topology, renderer activation/binding, source and sink subscription, request-sample propagation, transform drain/format-change handling, and session-level event emission (`MESession*`, `MEError`, end-of-presentation flow).
- **Risks/limitations:** High concurrency/state complexity (multiple async callbacks mutating shared state under `cs`); several unimplemented/stubbed areas (`TEE` nodes, topology node attribute editor, partial seek handling FIXME); behavior correctness is sensitive to event ordering and flag invariants.
- **Study notes:** Most critical paths to understand are: `SetTopology` resolution/binding -> `Start` transition (`STARTING_SOURCES` -> preroll/start sinks) -> `MEStreamSinkRequestSample` pull chain through transforms -> end-of-stream/presentation stop path. For bugs, align observed events with `command_state` transitions first.

