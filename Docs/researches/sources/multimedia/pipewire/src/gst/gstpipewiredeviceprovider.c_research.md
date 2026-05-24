# Research: sources/multimedia/pipewire/src/gst/gstpipewiredeviceprovider.c

Source group: `group-025619-e389b41771f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/src/gst/.editorconfig`
- Purpose: Enforces uniform text formatting for this subtree.
- Important symbols/configuration: `indent_style=space`, `indent_size=2`, `lf`, `utf-8`, trim trailing whitespace, final newline.
- Dependencies: Editor/IDE support for EditorConfig.
- Integration role: Keeps C sources/headers consistent with project style.
- Risks: None runtime; only tooling consistency.
- Study notes: Useful baseline when reviewing diffs for unrelated whitespace churn.

## `sources/multimedia/pipewire/src/gst/gstpipewire.c`
- Purpose: GStreamer plugin entrypoint for PipeWire elements.
- Important symbols/configuration: `plugin_init()`, `pw_init()`, `gst_element_register()` for `pipewiresrc`/`pipewiresink`, conditional `gst_device_provider_register()`, `GST_PLUGIN_DEFINE`.
- Dependencies: GStreamer plugin API, PipeWire core init, optional device-provider feature flag.
- Integration role: Single registration bridge exposing all PipeWire Gst components.
- Risks: Registration failures for device provider short-circuit init (`FALSE`).
- Study notes: Start here to understand what symbols become visible to Gst.

## `sources/multimedia/pipewire/src/gst/gstpipewireclock.c`
- Purpose: Custom Gst clock backed by PipeWire stream timing.
- Important symbols/configuration: `GstPipeWireClock`, `gst_pipewire_clock_new`, `get_internal_time`, weak stream ref, `last_time`, `time_offset`.
- Dependencies: `pw_stream_get_nsec`, `pw_stream_get_time_n`, Gst clock API.
- Integration role: Used by src/sink stream wrapper as pipeline clock candidate.
- Risks: Falls back to stale `last_time` when stream/time query fails; reset path is currently disabled (`#if 0`).
- Study notes: Time derives from PipeWire ticks/rate + `now` delta, not just wall-clock ns.

## `sources/multimedia/pipewire/src/gst/gstpipewireclock.h`
- Purpose: Type and API definition for PipeWire Gst clock.
- Important symbols/configuration: `G_DECLARE_FINAL_TYPE`, struct fields (`GWeakRef stream`, `last_time`, `time_offset`), `gst_pipewire_clock_new/reset`.
- Dependencies: Gst `GstSystemClock`, PipeWire stream type.
- Integration role: Shared clock contract for stream/sink/src modules.
- Risks: `reset` API exists but implementation is effectively no-op currently.
- Study notes: `time_offset` type is signed (`GstClockTimeDiff`) though used with `GstClockTime` updates.

## `sources/multimedia/pipewire/src/gst/gstpipewirecore.c`
- Purpose: Shared PipeWire core/loop connection manager with fd-keyed reuse.
- Important symbols/configuration: global `cores` list + `cores_lock`, `gst_pipewire_core_get/release`, `make_core`, `do_sync`.
- Dependencies: PipeWire context/core/thread loop, GLib list/locks.
- Integration role: Central connection lifecycle used by stream and device provider.
- Risks: `pending_seq` is not explicitly initialized before `pw_core_sync`; mixed `g_new`/`free` allocation style; timeout-based sync can silently break loop on wait failure.
- Study notes: Reference counting is manual and cross-thread; removal from global list happens before actual teardown.

## `sources/multimedia/pipewire/src/gst/gstpipewirecore.h`
- Purpose: Core struct/API declaration.
- Important symbols/configuration: `GST_PIPEWIRE_DEFAULT_TIMEOUT=30`, `_GstPipeWireCore` fields (`loop`, `context`, `core`, seq/error tracking), get/release APIs.
- Dependencies: Gst headers + PipeWire headers.
- Integration role: Thin shared state object for all active PipeWire clients in plugin.
- Risks: Opaque-ish struct is actually public in header, so ABI changes are sensitive.
- Study notes: Timeout constant is reused by src/sink negotiation waits.

## `sources/multimedia/pipewire/src/gst/gstpipewiredeviceprovider.c`
- Purpose: Implements GstDeviceProvider for discovering PipeWire source/sink devices.
- Important symbols/configuration: `GstPipeWireDevice`, `GstPipeWireDeviceProvider`, node/port proxy tracking, `metadata_property()` for default-device updates, `probe/start/stop`.
- Dependencies: PipeWire registry/node/port/metadata events, SPA JSON parsing, Gst device APIs, format conversion via `gst_caps_from_format`.
- Integration role: Lets `gst-device-monitor` and autoplugging see PipeWire endpoints; can hide overlapping providers (pulse/v4l2/libcamera) based on object path.
- Risks: Complex async lifecycle with many listeners; `start()` returns `TRUE` even on failed connect (error path), which can hide startup failures; default-device sync depends on metadata key shapes.
- Study notes: `list_only` toggles behavior between one-shot probe list and live provider updates.

## `sources/multimedia/pipewire/src/gst/gstpipewiredeviceprovider.h`
- Purpose: Public type definitions for device and device provider.
- Important symbols/configuration: `GstPipeWireDeviceType`, device fields (`id`, `serial`, `fd`, `element`, `priority`), provider runtime fields (core/registry/metadata/hooks/default names/nodes/devices).
- Dependencies: Gst device framework, PipeWire metadata extension, shared core.
- Integration role: Struct layout used directly by implementation for event-driven discovery.
- Risks: Many mutable runtime pointers in public struct increase ABI fragility.
- Study notes: Provider keeps both live registry state and optional probe result list.

## `sources/multimedia/pipewire/src/gst/gstpipewireformat.c`
- Purpose: Bidirectional conversion between GstCaps and PipeWire SPA format pods.
- Important symbols/configuration: media/format mapping tables, `gst_caps_to_format_all`, `gst_caps_from_format`, dmabuf+DRM modifier handling, sanitize/fixate helpers.
- Dependencies: GStreamer audio/video/caps APIs, SPA pod/build/format APIs, optional DMA_DRM support.
- Integration role: Core negotiation glue used by src, sink, and device provider caps extraction.
- Risks: Large mapping tables must stay synced with Gst/SPA enums; malformed dmabuf caps can still leak through if unusual feature combinations occur; conversion logic is branch-heavy and easy to regress.
- Study notes: Two-pass caps iteration (dmabuf first, then non-dmabuf) is intentional for preferred negotiation ordering.

## `sources/multimedia/pipewire/src/gst/gstpipewireformat.h`
- Purpose: Declarations for caps/format conversion utilities.
- Important symbols/configuration: `gst_caps_to_format_all`, `gst_caps_from_format`, `gst_caps_sanitize`, `gst_caps_maybe_fixate_dma_format`.
- Dependencies: GstCaps and SPA pod types.
- Integration role: Shared utility header consumed by src/sink/provider.
- Risks: API contracts assume caller owns/refcounts correctly (not enforced here).
- Study notes: `gst_caps_maybe_fixate_dma_format` is a targeted post-fixup, not generic fixate.

## `sources/multimedia/pipewire/src/gst/gstpipewirepool.c`
- Purpose: Custom GstBufferPool wrapping PipeWire `pw_buffer`s and memory types.
- Important symbols/configuration: `gst_pipewire_pool_wrap_buffer/remove_buffer`, `acquire_buffer`, `release_buffer`, `set_config`, `activated` signal, `allocate_memory` path.
- Dependencies: Gst buffer pool/memory allocators (fd, dmabuf, optional shm), Gst video/audio info, PipeWire buffer API.
- Integration role: Shared buffer transport layer for both src and sink stream paths.
- Risks: Concurrency sensitivity (cond + loop locks); assumes weak stream ref resolves in several paths; remote allocation logic differs under compile-time shm support.
- Study notes: Video meta is explicitly marked `POOLED` to avoid metadata stripping on release.

## `sources/multimedia/pipewire/src/gst/gstpipewirepool.h`
- Purpose: Pool type, pool-data metadata, and public helper APIs.
- Important symbols/configuration: min/max buffer constants, `GstPipeWirePoolData` (spa meta pointers + queued flag), pool mode enum, pause/get-data helpers.
- Dependencies: Gst buffer pool/video/audio, PipeWire buffer/meta structs.
- Integration role: Interface contract for sink/src to manage wrapped buffers.
- Risks: `GstPipeWirePoolData` stores raw pointers to spa metadata; lifetime must track pw_buffer validity.
- Study notes: Compatibility macro for `GST_VIDEO_FORMAT_INFO_IS_VALID_RAW` supports older GStreamer.

## `sources/multimedia/pipewire/src/gst/gstpipewiresink.c`
- Purpose: GstBaseSink implementation sending buffers into PipeWire output streams.
- Important symbols/configuration: properties (`target-object`, `mode`, `slave-method`, `use-bufferpool`, etc.), `setcaps`, `render`, state transitions, rate matching (`spa_dll`), process trigger path.
- Dependencies: GstBaseSink/GstBufferPool/GstVideo, PipeWire stream APIs/events, shared stream/pool/clock/format helpers.
- Integration role: Main outbound element (`pipewiresink`) with negotiation, buffer queuing, and optional driver mode.
- Risks: Lock choreography is complex; data copy/split path for non-pool buffers can be fragile; timing correction logic differs for audio (`rate!=0`) vs video.
- Study notes: `PW_STREAM_FLAG_DRIVER` behavior in provide mode and clock-provide toggling are key for graph timing semantics.

## `sources/multimedia/pipewire/src/gst/gstpipewiresink.h`
- Purpose: Sink type definition and enums.
- Important symbols/configuration: `GstPipeWireSinkMode`, `GstPipeWireSinkSlaveMethod`, sink private state (`negotiated`, `rate_match`, `is_rawvideo`, etc.).
- Dependencies: GstBaseSink + stream/pool/core types.
- Integration role: Shared ABI for sink implementation and plugin registration.
- Risks: `use_bufferpool` stored as `gboolean` while logic uses tri-state constants (`AUTO/YES/NO`) from pool enum.
- Study notes: Header documents operational modes used by property `mode`.

## `sources/multimedia/pipewire/src/gst/gstpipewiresrc.c`
- Purpose: GstPushSrc implementation receiving buffers from PipeWire input streams.
- Important symbols/configuration: negotiation (`gst_pipewire_src_negotiate`, `handle_format_change`), create loop with keepalive/resend-last, disconnect policy enum handling, buffer recycle hook.
- Dependencies: GstBaseSrc/PushSrc, Gst video/meta/events, PipeWire stream events and buffer API, format conversion helpers.
- Integration role: Main inbound element (`pipewiresrc`) with live-source behavior, latency reporting, and caps mediation.
- Risks: High complexity around flush/disconnect/queue thresholds to avoid deadlocks; many wait loops depend on correct signaling; EOS/keepalive timestamp rewriting can surprise downstream if clocks are absent.
- Study notes: Buffer ownership uses parent-buffer/meta and custom `dispose` callback to return buffers to PipeWire safely.

## `sources/multimedia/pipewire/src/gst/gstpipewiresrc.h`
- Purpose: Source type definition, properties/state fields, and disconnect policy enum.
- Important symbols/configuration: `_GstPipeWireSrc` fields for negotiation/runtime (`caps`, `possible_caps`, `flushing`, `started`, `last_buffer`, latency, transform).
- Dependencies: GstPushSrc, Gst video info (+ optional DMA_DRM), PipeWire/spa types, pool/core.
- Integration role: Runtime state contract used throughout src implementation.
- Risks: Prototype mismatch: header declares `gst_pipewire_src_on_stream_disconnect_get_type`, implementation defines `gst_pipewire_src_on_disconnect_get_type`.
- Study notes: `use_bufferpool` is `gint` here (supports tri-state better than sink header’s boolean field).

## `sources/multimedia/pipewire/src/gst/gstpipewirestream.c`
- Purpose: Shared stream wrapper object used by src and sink.
- Important symbols/configuration: `gst_pipewire_stream_open/close`, client/stream property copy, creation of `pw_stream`, pool and clock initialization.
- Dependencies: shared core manager, pipewire stream APIs, pool/clock modules, Gst object lifecycle.
- Integration role: Encapsulates common connection/setup/teardown logic so src/sink focus on direction-specific behavior.
- Risks: Close path assumes valid core when called; clock-lost message always posted on close (requires caller expectations).
- Study notes: `client_properties` update core properties before creating stream; `stream_properties` apply at stream creation.

## `sources/multimedia/pipewire/src/gst/gstpipewirestream.h`
- Purpose: Stream object struct/API declaration.
- Important symbols/configuration: relatives (`element`, `core`, `pool`, `clock`), timing/rate-match fields (`spa_dll`, error stats), PipeWire stream handle/listener, common properties (`fd`, `path`, `target_object`, etc.).
- Dependencies: GstObject, PipeWire, shared core.
- Integration role: Cross-cutting state object passed between sink/src and helper modules.
- Risks: Many mutable fields shared across callbacks/threads; synchronization discipline is external.
- Study notes: `io_position` pointer is externally provided via stream `io_changed` event.

## `sources/multimedia/pipewire/src/gst/meson.build`
- Purpose: Build manifest for the `gstpipewire` shared plugin.
- Important symbols/configuration: `pipewire_gst_sources`, conditional inclusion of `gstpipewiredeviceprovider.c`, `shared_library('gstpipewire', ...)`, install dir under `gstreamer-1.0`.
- Dependencies: `spa_dep`, `gst_dep`, `pipewire_dep`, `mathlib`, `configinc`.
- Integration role: Governs compilation/linking and optional feature toggling for device provider.
- Risks: Header list includes device provider header regardless of option; source list gating must match compile-time feature macros.
- Study notes: Plugin artifact exported through `plugins = [pipewire_gst]` for parent build integration.

