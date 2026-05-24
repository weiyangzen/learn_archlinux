# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/gstvideodmabufpool.h

Source group: `group-024780-789301fff006`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/gstvideodecoder.c`
- **Purpose:** Core `GstVideoDecoder` base-class implementation for encoded→raw video decoding, handling lifecycle, parsing/queuing, frame bookkeeping, negotiation, events/queries, QoS, reverse playback, and sync-point recovery.
- **Important symbols/config:** `GstVideoDecoderPrivate` (all runtime state), properties (`qos`, `max-errors`, `min-force-key-unit-interval`, `discard-corrupted-frames`, `automatic-request-sync-points`, `automatic-request-sync-point-flags`), request-sync sentinels (`REQUEST_SYNC_POINT_PENDING/UNSET`), stream lock macros, default vfunc wiring in `class_init`.
- **Dependencies:** GStreamer core (`GstElement`, pads, events, queries, segments), video libs (`gst/video/video.h`, `gstvideopool`, `gstvideometa`, `gstvideoutils*`), adapters/queues, tag and QoS message APIs.
- **Integration role:** This is the canonical contract layer for decoder subclasses (`set_format`, `parse`, `handle_frame`, `finish/drain`, allocation/negotiate hooks). It controls ordering/caps correctness and downstream-visible behavior.
- **Risks:** Complex state machine and lock choreography (`STREAM_LOCK` + `OBJECT_LOCK`); reverse-playback queues are easy to regress; timestamp repair heuristics may mask upstream issues; subframe mode requires strict subclass ownership discipline; negotiation timing around GAP/segment events is fragile.
- **Study notes:** Focus first on forward path (`chain` → `chain_forward` → `decode_frame` → `finish_frame`), then reverse path (`flush_parse`/`flush_decode`), then event/query defaults. Pay attention to where frame refs are transferred/released and when pending events are flushed.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/gstvideodecoder.h`
- **Purpose:** Public API and subclassing contract for `GstVideoDecoder`.
- **Important symbols/config:** Type/check macros, pad/segment/lock macros, `GST_VIDEO_DECODER_ERROR` helper, `GstVideoDecoderClass` vfunc table, `GstVideoDecoderRequestSyncPointFlags`, public methods for packetized/subframe mode, output-state setup, allocation, frame completion/drop, QoS/latency/tags/sync-point control.
- **Dependencies:** `gstadapter`, `gstvideoutils`, `GstVideoCodecFrame/State`, core Gst event/query/buffer types.
- **Integration role:** Boundary between plugin decoders and base-class internals; ABI surface consumed by all video decoder subclasses in gst-plugins and external plugins.
- **Risks:** Mis-implementing vfunc semantics (especially `handle_frame`, `drain`, event chaining) causes subtle ordering/deadlock/flow-return bugs; API docs mention deprecated `reset` but still expose it.
- **Study notes:** Treat as the authoritative checklist for subclass responsibilities and ownership/transfer rules (`transfer full` docs are critical).

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/gstvideodmabufpool.c`
- **Purpose:** `GstVideoDmabufPool` implementation: video buffer pool specialized for VM-backed DMA-BUF via `GstUdmabufAllocator`, with alignment enforcement and optional implicit sync handling via exported sync files.
- **Important symbols/config:** `UDMABUF_ALIGNMENT_MASK` (`256-1`), Linux-guarded code paths (`HAVE_LINUX_DMA_BUF_H`, `DMA_BUF_IOCTL_EXPORT_SYNC_FILE`), custom `release_buffer` deferral via `GSource`, pool `start/stop` managing private `GMainContext` thread, `set_config` allocator/stride alignment rewriting.
- **Dependencies:** `gstvideopool`, `gstudmabufallocator`, DMA-BUF ioctl API (`linux/dma-buf.h`), GLib main loop/thread primitives, dmabuf memory helpers.
- **Integration role:** Drop-in pool for decoders/sinks needing dmabuf-backed video with cross-device-friendly alignment and safe release after GPU write completion.
- **Risks:** Linux-only behavior split; async release lifecycle is subtle (source finalize must not leak/release twice); returning `FALSE` after config mutation relies on caller renegotiation behavior; ioctl failure path logs error but continues per-memory.
- **Study notes:** Trace `set_config` first (allocator/alignment policy), then `release_buffer` deferred path and the source dispatch/finalize lifecycle.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/gstvideodmabufpool.h`
- **Purpose:** Public type declaration/API for `GstVideoDmabufPool`.
- **Important symbols/config:** `GST_TYPE_VIDEO_DMABUF_POOL`, `G_DECLARE_FINAL_TYPE`, constructor `gst_video_dmabuf_pool_new()`.
- **Dependencies:** `gstvideopool.h`.
- **Integration role:** Minimal header exposing pool creation for components that want this specialized pool without depending on implementation details.
- **Risks:** API availability depends on platform/build flags; constructor may return `NULL` when dmabuf unsupported.
- **Study notes:** Small surface by design; behavior is entirely defined in `.c`.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/gstvideodscmeta.c`
- **Purpose:** Implements three GstMeta types carrying H.274 Digitally Signed Content SEI payloads: Initialization, Selection, Verification.
- **Important symbols/config:** Meta API getters/info getters for each type, `gst_buffer_add_video_dsc_*_meta()` attach helpers, init/free/transform callbacks using `gst_h274_dsc_*_copy/free`, debug category `videodscmeta`.
- **Dependencies:** GStreamer meta system, `gsth274.h` data structures/helpers, buffer meta transform/copy flow.
- **Integration role:** Enables parsers/decoders/muxers/validators to move DSC authentication metadata alongside video buffers.
- **Risks:** Sensitive payload logging (`signature`, UUID dumps) can expose data/noise in debug logs; correctness relies on deep-copy/free helpers from H.274 utility layer.
- **Study notes:** Pattern is repetitive and conventional GstMeta design; verification meta is the most sensitive due to signature byte handling.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/gstvideodscmeta.h`
- **Purpose:** Public declarations/macros/structs for DSC metas and attach/get helpers.
- **Important symbols/config:** API/info macros for Initialization/Selection/Verification metas, meta structs embedding `GstMeta` + corresponding `GstH274...` payload, `gst_buffer_get_*` convenience macros, `gst_buffer_add_*` prototypes.
- **Dependencies:** `gst.h`, `gst/video/video.h`, `gst/video/gsth274.h`.
- **Integration role:** Public ABI for any element or app that needs to inspect/attach DSC SEI-derived authentication metadata.
- **Risks:** Consumers must respect payload ownership/lifetime semantics implied by meta copy/free behavior; wrong assumptions about signature length fields could cause misuse.
- **Study notes:** Use together with `.c` to confirm transform semantics (copy-on-buffer-copy) and required null checks before attachment.

