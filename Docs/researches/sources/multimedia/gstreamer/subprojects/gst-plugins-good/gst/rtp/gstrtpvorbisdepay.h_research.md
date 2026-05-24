# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpvorbisdepay.h

Source group: `group-025013-90ccfa23f639`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpulpfecenc.c`
- **Purpose:** Implements `rtpulpfecenc`, an RTP ULPFEC (RFC5109-style) encoder that injects FEC packets into the same RTP seqnum space as media (WebRTC/Skype interop behavior).
- **Key symbols/config:** Properties `pt`, `percentage`, `percentage-important`, `multipacket`, `protected`; per-SSRC context `GstRtpUlpFecEncStreamCtx`; budget-based FEC scheduling (`budget`, `budget_important`); TWCC extmap discovery via caps event and `twcc_ext_id`.
- **Dependencies/integration:** Uses RTP helpers (`gst_rtp_buffer_*`), FEC helpers from `rtpulpfeccommon.*`, and GStreamer pad chain/event model; intended upstream of retransmission elements due seqnum rewriting.
- **Risks/study notes:** Known limitations are documented in-code (`FIXME`): extra remap for SSRC lookup, protected-count not correct for multi-SSRC, and temporary TWCC extension workaround. Sequence-number multiplexing means downstream cannot infer media loss from seq gaps alone.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpulpfecenc.h`
- **Purpose:** Declares element and per-stream encoder state structures.
- **Key symbols/config:** `GstRtpUlpFecEnc` holds global properties and `ssrc_to_ctx`; `GstRtpUlpFecEncStreamCtx` tracks per-SSRC queue, sequence offsets, FEC budgets, packet mapping arrays, and counters.
- **Dependencies/integration:** Built on `GstElement` + pads + `GHashTable` for SSRC fanout.
- **Risks/study notes:** Stateful per-SSRC design means runtime property changes must reconfigure existing contexts (done in `.c`).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtputils.c`
- **Purpose:** Shared RTP utility helpers for metadata copy/drop policy and Exp-Golomb bit parsing.
- **Key symbols/config:** `gst_rtp_copy_meta`, `gst_rtp_drop_meta`, specialized audio/video wrappers, `gst_rtp_read_golomb`, debug category bootstrap via `g_once`.
- **Dependencies/integration:** Uses `GstMeta` transform/tag APIs; called by multiple pay/depay elements to preserve only relevant metadata.
- **Risks/study notes:** Meta filtering is tag-based and conservative; custom metas without expected tags may be dropped.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtputils.h`
- **Purpose:** Internal declarations for RTP utility functions and audio/video meta tag quarks.
- **Key symbols/config:** `G_GNUC_INTERNAL` APIs for copy/drop meta and Golomb parse; exported `rtp_quark_meta_tag_video/audio`.
- **Dependencies/integration:** Included broadly by RTP payloaders/depayloaders.
- **Risks/study notes:** Internal visibility suggests ABI is private to plugin build unit.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpvorbisdepay.c`
- **Purpose:** RTP Vorbis depayloader per RFC 5215; reconstructs Vorbis packets and handles out-of-band/in-band configuration.
- **Key symbols/config:** Config parsing (`gst_rtp_vorbis_depay_parse_configuration`), codebook switching by `ident`, fragmentation reassembly via `GstAdapter`, `VDT`/`F`/packet-count header handling.
- **Dependencies/integration:** Subclasses `GstRTPBaseDepayload`; outputs `audio/x-vorbis`; uses `gstrtputils` and `gst_rtp_base_depayload_push_list/flush`.
- **Risks/study notes:** Robustness paths are mostly warning/drop; malformed config can be fatal (`GST_ELEMENT_ERROR`). Verify behavior around mixed codebook changes and partial fragmented loss.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpvorbisdepay.h`
- **Purpose:** Declares Vorbis depayloader object state and config cache structures.
- **Key symbols/config:** `GstRtpVorbisConfig { ident, headers }`; depay state has `configs`, active `config`, `adapter`, `assembling`.
- **Dependencies/integration:** Extends `GstRTPBaseDepayload`.
- **Risks/study notes:** Config list lifetime management is critical; cleaned on state rollback.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpvorbispay.c`
- **Purpose:** RTP Vorbis payloader per RFC 5215; packetizes Vorbis data/headers and emits SDP `configuration`.
- **Key symbols/config:** Property `config-interval`; header collection + `ident` generation via `fnv1hash`; packet assembler (`payload_pos/left/F/VDT/pkts`) with fragmentation support; periodic in-band config insertion.
- **Dependencies/integration:** Subclasses `GstRTPBasePayload`; uses `gstrtputils` for metadata copying; produces caps with `encoding-params` and base64 `configuration`.
- **Risks/study notes:** There is suspicious logic around `need_headers` toggling in header path (possible dead/unreachable replacement branch). Fragmentation and periodic config insertion are key interop points to test.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpvorbispay.h`
- **Purpose:** Declares Vorbis payloader runtime state.
- **Key symbols/config:** Header cache, in-progress RTP packet bookkeeping, config resend buffers (`config_data/config_interval/last_config`), parsed audio params (`rate/channels`).
- **Dependencies/integration:** Extends `GstRTPBasePayload`.
- **Risks/study notes:** Packet assembly state must be cleared on flush/state change (implemented in `.c`).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpvp8depay.c`
- **Purpose:** Depayloads RTP VP8 into frame buffers, handling partition headers, reassembly, keyframe gating, and packet-loss signaling.
- **Key symbols/config:** Properties `wait-for-keyframe`, `request-keyframe`; adapter-based frame assembly; picture-id gap logic (`last_lost_event`, `stop_lost_events`) to avoid false lost events from FEC packets.
- **Dependencies/integration:** `GstRTPBaseDepayload` + video force-key-unit events + `gstrtputils` metadata filtering.
- **Risks/study notes:** Complex lost-event suppression is correctness-sensitive; behavior depends on picture-id presence/width (7 vs 15-bit). Incomplete-frame handling flushes and may trigger keyframe requests.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpvp8depay.h`
- **Purpose:** Declares VP8 depayloader state machine fields.
- **Key symbols/config:** Reassembly adapter, frame start flags, last dimensions/profile, lost-event staging fields, runtime properties.
- **Dependencies/integration:** Extends `GstRTPBaseDepayload`.
- **Risks/study notes:** State reset on transitions/events is essential to avoid cross-frame corruption.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpvp8pay.c`
- **Purpose:** Payloads VP8 frames into RTP packets with optional PictureID and optional temporal-scaling header fields.
- **Key symbols/config:** Properties `picture-id-mode`, `picture-id-offset`, readable `picture-id`; frame parser to find partitions; header builder sets X/I/L/T fields and marker/start bits.
- **Dependencies/integration:** Uses VP8 bool decoder (`dboolhuff` symbol-renamed at build time), `gstrtputils` metadata copy/drop, `GstRTPBasePayload` buffer-list push path.
- **Risks/study notes:** Parser failures are fatal (`GST_FLOW_ERROR`). Partition parsing and temporal metadata (`GstVP8Meta`) handling are key compatibility points.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpvp8pay.h`
- **Purpose:** Declares VP8 payloader fields for partition maps, picture-id state, and temporal scalability state.
- **Key symbols/config:** `partition_offset/size`, `picture_id_mode/offset/id`, `tl0picidx`.
- **Dependencies/integration:** Extends `GstRTPBasePayload`.
- **Risks/study notes:** `picture_id` accessed atomically in `.c`; consistency relies on single-stream mutation semantics.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpvp9depay.c`
- **Purpose:** Depayloads RTP VP9, parses optional RTP VP9 header sections, reassembles picture data, and manages keyframe/loss behavior.
- **Key symbols/config:** Properties `wait-for-keyframe`, `request-keyframe`; parses I/P/L/F/B/E/V bits, SS width/height, picture-id tracking and lost-event suppression similar to VP8 path.
- **Dependencies/integration:** `GstRTPBaseDepayload`, adapter reassembly, keyframe request events, meta filtering via `gstrtputils`.
- **Risks/study notes:** Handles non-spec sender quirks (SID/D warning case) for browser interop. Loss suppression + picture-id transitions are non-trivial and should be regression-tested.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpvp9depay.h`
- **Purpose:** Declares VP9 depayloader state.
- **Key symbols/config:** Adapter/start flags, SS and last dimensions, picture-id + lost-event staging, inter-picture tracking, keyframe behavior properties.
- **Dependencies/integration:** Extends `GstRTPBaseDepayload`.
- **Risks/study notes:** Correct reset semantics on flush/state transitions are critical.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpvp9pay.c`
- **Purpose:** Payloads VP9 frames into RTP packets with optional picture-id and basic scalability structure emission for keyframes.
- **Key symbols/config:** Picture-id mode/offset properties, frame parser (reads VP9 bitstream header for keyframe + dimensions), header builder for VP9 RTP flags (I/P/B/E/V).
- **Dependencies/integration:** `GstRTPBasePayload`, `gstrtputils` video-meta copy.
- **Risks/study notes:** Picture-id increment logic is duplicated/inconsistent (atomic helper exists; `handle_buffer` also manually increments raw field). Scalability structure is hard-coded “quick interop” shape, not full flexible signaling.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpvp9pay.h`
- **Purpose:** Declares VP9 payloader state fields.
- **Key symbols/config:** Parsed `is_keyframe`, keyframe `width/height`, picture-id controls.
- **Dependencies/integration:** Extends `GstRTPBasePayload`.
- **Risks/study notes:** Minimal state; behavior mostly encoded in `.c` header construction/parsing.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpvrawdepay.c`
- **Purpose:** Depayloads RFC 4175 RAW video RTP into `video/x-raw`, reconstructing lines/planes from line headers.
- **Key symbols/config:** Caps parsing for `sampling/width/height/depth`, mapping to GStreamer formats (`RGB`, `UYVY`, `I420`, `Y41B`, `UYVP`, etc.); per-timestamp frame assembly; buffer-pool negotiation.
- **Dependencies/integration:** Uses `GstVideoFrame`, downstream allocation query, `gstrtputils` video meta copy.
- **Risks/study notes:** Potential lifetime bug: `srccaps` is unreffed before being passed to pool negotiation call. Also interlaced formats explicitly unsupported in depay caps handling.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpvrawdepay.h`
- **Purpose:** Declares raw-video depayloader state.
- **Key symbols/config:** Buffer pool + `GstVideoInfo`, current output frame/outbuf tracking, sampling geometry (`pgroup`, `xinc`, `yinc`).
- **Dependencies/integration:** Extends `GstRTPBaseDepayload`; relies on video pool/meta APIs.
- **Risks/study notes:** Frame/outbuf reset discipline is central for timestamp-based assembly.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpvrawpay.c`
- **Purpose:** Payloads raw video into RFC 4175 RTP with per-line chunk headers.
- **Key symbols/config:** Property `chunks-per-frame`; format-to-sampling mapping, colorimetry mapping, interlace handling; packetizer writes extended seq + multiple line headers + payload blocks.
- **Dependencies/integration:** `GstRTPBasePayload`, `GstVideoFrame`, optional buffer-list batching to reduce push overhead.
- **Risks/study notes:** MTU math/path must always fit header+pixel; code has explicit NO_SPACE failure. Pack/unpack order for planar formats is format-specific and easy to regress.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpvrawpay.h`
- **Purpose:** Declares raw-video payloader state.
- **Key symbols/config:** Cached `GstVideoInfo`, packet group geometry, `chunks_per_frame` property.
- **Dependencies/integration:** Extends `GstRTPBasePayload`.
- **Risks/study notes:** Runtime behavior is dominated by geometry fields computed in setcaps.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/meson.build`
- **Purpose:** Build manifest for the `gstrtp` plugin library in gst-plugins-good.
- **Key symbols/config:** `rtp_sources`/`rtp_headers` lists include all files in this work item; `rtp_args` renames VP8 decoder symbols (`vp8_norm`, `vp8dx_start_decode`, etc.); dependency set includes `gstbase`, `gstaudio`, `gstvideo`, `gstrtp`, `gsttag`, `gstpbutils`, `libm`.
- **Dependencies/integration:** Produces shared plugin library `gstrtp`; integrates docs source list and plugin registration.
- **Risks/study notes:** Source list is long/manual; omissions or wrong order can silently drop elements from build.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/rtpredcommon.c`
- **Purpose:** Implements bitfield helpers for RFC 2198 RED block headers.
- **Key symbols/config:** Get/set APIs for redundancy flag, payload type, timestamp offset, payload length; size helper for redundant vs final block header.
- **Dependencies/integration:** Used by RED encoder/decoder elements for wire-format packing/unpacking.
- **Risks/study notes:** Relies on bitfield layout matching header definition and endian branches from header; assertions enforce max field ranges.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/rtpredcommon.h`
- **Purpose:** Defines `RedBlockHeader` bitfield structure and helper API contracts.
- **Key symbols/config:** Endian-specific bit layout, `RED_BLOCK_TIMESTAMP_OFFSET_MAX` and `RED_BLOCK_LENGTH_MAX`.
- **Dependencies/integration:** Shared low-level RED utility used across RTP RED/FEC components.
- **Risks/study notes:** Bitfield packing can be compiler-sensitive; interoperability depends on this exact layout.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/rtpstorage.c`
- **Purpose:** GObject-based RTP packet storage keyed by SSRC for loss recovery workflows (FEC/RED).
- **Key symbols/config:** `size_time` retention window, per-SSRC stream hash table, signal `packet-recovered`, APIs to append packets and query packets around lost seqnum.
- **Dependencies/integration:** Delegates queue logic to `rtpstoragestream.*`; used by recovery elements to retrieve candidate packets and store recovered packets.
- **Risks/study notes:** Locking is split (global hash lock + per-stream lock); correctness depends on strict lock ordering. If `size_time==0`, recovery APIs are effectively disabled.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/rtpstorage.h`
- **Purpose:** Public/internal API for `RtpStorage`.
- **Key symbols/config:** Type macros, retention getters/setters, append/query/recovery APIs.
- **Dependencies/integration:** Consumed by RED/FEC decoding path.
- **Risks/study notes:** `GST_IS_RTP_STORAGE_CLASS` macro appears to reference `RTP_TYPE_RED_DEC` instead of storage type, likely a typo-risk in type checks.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/rtpstoragestream.c`
- **Purpose:** Per-SSRC queue implementation for `RtpStorage`, including bounded retention and recovery queries.
- **Key symbols/config:** `RtpStorageItem`, sorted insert by RTP seqnum (wrap-aware compare), time-window resize, queue hard limits (~32765 seq span or >10100 items), recovery scan for media+FEC region.
- **Dependencies/integration:** Called only through `rtpstorage.c`; uses RTP seqnum comparison helper from GStreamer.
- **Risks/study notes:** Recovery window logic is nuanced (searches contiguous region ending with relevant FEC packets). Sequence-wrap handling is explicit but complex enough to warrant targeted tests.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/rtpstoragestream.h`
- **Purpose:** Declares per-stream storage data structures and APIs.
- **Key symbols/config:** `RtpStorageStream` (queue, mutex, SSRC, max arrival time), `STREAM_LOCK/UNLOCK`, query/add/resize function prototypes.
- **Dependencies/integration:** Internal companion header for storage subsystem.
- **Risks/study notes:** Header exposes low-level internals, so misuse outside storage module could break invariants (ordering/locking).

