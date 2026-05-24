# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/v4l2codecs/gstv4l2codecalphadecodebin.h

Source group: `group-024600-fc0810beaa57`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/v4l2codecs/gstv4l2codecallocator.c`
- **Purpose:** Custom `GstDmaBufAllocator` that owns a pool of exported V4L2 buffers and recycles them when `GstMemory` is released.
- **Important symbols/config:** `GstV4l2CodecAllocator`, per-buffer `GstV4l2CodecBuffer`, qdata quark `"GstV4l2CodecBuffer"`, custom `dispose` hook `gst_v4l2_codec_allocator_release`, `flushing` + `buffer_cond`.
- **Dependencies:** `gst_v4l2_decoder_*` buffer create/export/remove/request APIs, Gst fd allocator, `GQueue`, `GCond`.
- **Integration role:** Used by stateless decoders as sink/source memory allocator; supports both single-memory alloc and multi-plane `gst_buffer_append_memory()` flow.
- **Risks:** manual ref/dispose cycle breaking is fragile; `gst_v4l2_codec_allocator_alloc()` assumes `num_mems==1`; `gst_v4l2_codec_allocator_create_buffer()` is TODO/unimplemented; detach/free behavior differs by driver remove-bufs support.
- **Study notes:** Lifecycle is `prepare -> pop from pool -> decode/use -> custom dispose -> return to pool`, with flush wakeups via `g_cond_broadcast`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/v4l2codecs/gstv4l2codecallocator.h`
- **Purpose:** Public allocator API for v4l2codecs decoders.
- **Important symbols/config:** final type `GstV4l2CodecAllocator` over `GstDmaBufAllocator`; API for `new`, `alloc`, `prepare_buffer`, `wait_for_buffer`, `detach`, `set_flushing`, `memory_get_index`.
- **Dependencies:** `gstv4l2decoder.h`, `gstv4l2codecdevice.h`, GStreamer allocators/core.
- **Integration role:** Shared utility header imported by codec decoder elements and pools.
- **Risks:** header exposes `create_buffer()` though C file returns `FALSE` (API exists but not functional).
- **Study notes:** `gst_v4l2_codec_memory_get_index()` is key for mapping `GstMemory` back to V4L2 buffer index.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/v4l2codecs/gstv4l2codecalphadecodebin.c`
- **Purpose:** Abstract bin that composes alpha-capable decode pipeline for codecs like VP8/VP9 alpha streams.
- **Important symbols/config:** rank offset `+10`; pipeline components `codecalphademux -> multiqueue -> decoder(main/alpha) -> alphacombine`; QoS forced off on both decoders.
- **Dependencies:** `gst/pbutils` missing-element messaging, `gst_v4l2_decoder_register`.
- **Integration role:** Wrapper element class; subclasses supply `decoder_name` and register concrete bins.
- **Risks:** pad-link return values are not checked; construction errors deferred until `NULL->READY`; relies on external elements (`codecalphademux`, `alphacombine`) being present.
- **Study notes:** ghost pads are created early with no targets, then pointed after successful internal graph creation.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/v4l2codecs/gstv4l2codecalphadecodebin.h`
- **Purpose:** Defines derivable base class for alpha decode bins.
- **Important symbols/config:** `GstV4l2CodecAlphaDecodeBinClass` with `decoder_name`; register helper `gst_v4l2_codec_alpha_decode_bin_register`.
- **Dependencies:** `gstv4l2decoder.h`.
- **Integration role:** Subclass contract for codec-specific alpha decoder bin registration.
- **Risks:** `decoder_name` lifetime/ownership must be managed by subclass class-init.
- **Study notes:** API is intentionally small; implementation complexity is in `.c`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/v4l2codecs/gstv4l2codecav1dec.c`
- **Purpose:** Stateless AV1 hardware decoder element (`v4l2slav1dec`) using V4L2 request API + DMABuf.
- **Important symbols/config:** kernel min warning target 6.5; AV1 control ABI checks; internal allocators/pool; `need_sequence`, `need_negotiation`, `copy_frames`; extensive AV1->V4L2 control marshaling (`sequence/frame/tile/film grain`).
- **Dependencies:** `gst/codecs/gstav1decoder.h`, `linux/v4l2-controls.h`, common allocator/pool/decoder helpers.
- **Integration role:** Registers per-device AV1 decoder type, negotiates src formats/caps, drives request submission and output synchronization.
- **Risks:** several `return FALSE;` in `GstFlowReturn` paths can map to `GST_FLOW_OK` (error-signaling bug risk); `fill_global_motion()` computes mapped enum then overwrites `type` via `memcpy`; duplicated bit-depth change checks in format-change logic.
- **Study notes:** decode path is `new_sequence/new_picture -> collect tile OBUs -> `end_picture` submits controls/request -> `output_picture` waits completion and optionally copies/crops-equivalent output.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/v4l2codecs/gstv4l2codecav1dec.h`
- **Purpose:** AV1 decoder registration declaration.
- **Important symbols/config:** `gst_v4l2_codec_av1_dec_register(...)`.
- **Dependencies:** `gstv4l2decoder.h`.
- **Integration role:** Called by plugin/device discovery glue to register concrete AV1 element.
- **Risks:** none in header itself.
- **Study notes:** mirrors H264/H265/MPEG2 header pattern.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/v4l2codecs/gstv4l2codecdevice.c`
- **Purpose:** Discover V4L2 stateless codec devices by traversing Media Controller topology and udev.
- **Important symbols/config:** `GstV4l2CodecDevice` miniobject; `MEDIA_IOC_G_TOPOLOGY` double-fetch with topology version retry; entity/pad/link/interface walkers; doc-mode env `GST_V4L2_CODEC_GEN_DOC=1`.
- **Dependencies:** `gudev`, media uAPI (`linux/media.h`), ioctl/open/close/stat helpers.
- **Integration role:** Produces device list consumed during plugin registration for per-device element instantiation.
- **Risks:** likely logic bug where both `source_dev` and `sink_dev` are queried from `source_entity` (not `sink_entity`), which can mask mismatches; topology assumptions depend on immutable enabled links.
- **Study notes:** this file is the hardware enumeration gate; failures here prevent any decoder registration.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/v4l2codecs/gstv4l2codecdevice.h`
- **Purpose:** Defines codec device descriptor and discovery/free APIs.
- **Important symbols/config:** `GstV4l2CodecDevice` fields (`name`, `function`, media/video paths, `src_caps`).
- **Dependencies:** GStreamer miniobject.
- **Integration role:** Shared object passed into per-codec class init and registration.
- **Risks:** `src_caps` ownership/lifetime spans registration paths; must be consistently unref’d elsewhere.
- **Study notes:** `function` maps media entity role (encoder/decoder).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/v4l2codecs/gstv4l2codech264dec.c`
- **Purpose:** Stateless H.264 decoder (`v4l2slh264dec`) with frame/slice mode handling and V4L2 request submission.
- **Important symbols/config:** kernel min warning 5.11; decode mode/start code controls; SPS/PPS/scaling/decode/slice/pred-weight controls; field-pair handling via sub-requests and hold-capture flag.
- **Dependencies:** `gst/codecs/gsth264decoder.h`, V4L2 controls, shared allocator/pool/decoder utils.
- **Integration role:** Registers per-device decoder type, negotiates caps, manages internal bitstream/output DMABuf pools, maps DPB/reference lists to V4L2 ABI.
- **Risks:** multiple `GstFlowReturn` functions return `FALSE` on failure path; DPB timestamp/comment/code are easy to misread and could desync reference lookup if timestamp basis changes; heavy statefulness around first/second field and first slice.
- **Study notes:** submission model is robust: sequence controls sent lazily, PPS/decode params first-slice only, per-slice controls only when slice-based mode.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/v4l2codecs/gstv4l2codech264dec.h`
- **Purpose:** H.264 decoder registration declaration.
- **Important symbols/config:** `gst_v4l2_codec_h264_dec_register(...)`.
- **Dependencies:** `gstv4l2decoder.h`.
- **Integration role:** plugin init hook target.
- **Risks:** none in header itself.
- **Study notes:** thin interface, all behavior in `.c`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/v4l2codecs/gstv4l2codech265dec.c`
- **Purpose:** Stateless H.265/HEVC decoder (`v4l2slh265dec`) with support for frame-based, slice-based, and frame-based-with-slices devices.
- **Important symbols/config:** kernel min warning 5.20; optional control support probes (`scaling_matrix`, `slice_params`, `entry_point_offsets`, ext RPS); crop handling via `GstVideoConverter` when conformance window requires non-zero offset.
- **Dependencies:** `gst/codecs/gsth265decoder.h`, V4L2 controls, shared allocator/pool/decoder code, video converter API.
- **Integration role:** Per-device registration + runtime decode orchestration, including advanced HEVC controls and optional ABI branches.
- **Risks:** `GstFlowReturn` error paths with `return FALSE`; timestamp basis in DPB/write vs lookup must stay consistent; DMABuf+crop is explicitly rejected (can force negotiation failure).
- **Study notes:** distinguishes three decode styles and conditionally emits slice-related controls, which is central to cross-driver compatibility.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/v4l2codecs/gstv4l2codech265dec.h`
- **Purpose:** H.265 decoder registration declaration.
- **Important symbols/config:** `gst_v4l2_codec_h265_dec_register(...)`.
- **Dependencies:** `gstv4l2decoder.h`.
- **Integration role:** plugin/device registration glue.
- **Risks:** none in header itself.
- **Study notes:** same pattern as other codec headers.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/v4l2codecs/gstv4l2codecmpeg2dec.c`
- **Purpose:** Stateless MPEG-2 decoder (`v4l2slmpeg2dec`) using V4L2 sequence/picture/quant controls and request API.
- **Important symbols/config:** kernel min enforced at open (5.14); fixed bitdepth 8; profile limited to Main/Simple; sequence/quantiser refresh flags `need_sequence`/`need_quantiser`.
- **Dependencies:** `gst/codecs/gstmpeg2decoder.h`, V4L2 controls, shared allocator/pool/decoder helpers.
- **Integration role:** Performs per-sequence renegotiation/allocation and submits per-picture requests (including paired field handling via sub-request + hold flag).
- **Risks:** allocator creation in `decide_allocation` lacks NULL checks unlike other decoders; profile-change branch sets `self->streaming = TRUE` (suspicious state mutation); some `GstFlowReturn` functions return `FALSE` on failure.
- **Study notes:** simpler control model than H264/H265/AV1, but still uses same allocator/pool/request architecture.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/v4l2codecs/gstv4l2codecmpeg2dec.h`
- **Purpose:** MPEG-2 decoder registration declaration.
- **Important symbols/config:** `gst_v4l2_codec_mpeg2_dec_register(...)`.
- **Dependencies:** `gstv4l2decoder.h`.
- **Integration role:** plugin init/device loop registration entry.
- **Risks:** none in header itself.
- **Study notes:** consistent public API shape across all decoder headers.

