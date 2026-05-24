# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtpmanager/gstrtpst2022-1-fecenc.c

Source group: `group-025018-d96f766ee516`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `gstrtpssrcdemux.h`
- **Purpose:** Public type declaration for `rtpssrcdemux`, a `GstElement` that demuxes RTP/RTCP by SSRC and exposes per-SSRC source pads.
- **Important symbols/config:** `GstRtpSsrcDemux` struct fields (`rtp_sink`, `rtcp_sink`, `srcpads`, `max_streams`, `padlock`), class signals `new_ssrc_pad` / `removed_ssrc_pad`, action `clear_ssrc`, type/register macros.
- **Dependencies:** GStreamer core (`gst/gst.h`), GObject type system/macros, GLib container/thread primitives.
- **Integration role:** Interface contract used by `gstrtpssrcdemux.c` and plugin registration in `rtpmanager`.
- **Risks:** Header exposes mutable internal fields (ABI coupling); `max_streams` semantics are not documented here.
- **Study notes:** Correlate with implementation to see pad naming policy, stream eviction behavior, and lock usage around `srcpads`.

### `gstrtpst2022-1-fecdec.c`
- **Purpose:** Implements SMPTE ST 2022-1 FEC decoder element `rtpst2022-1-fecdec`; reconstructs missing RTP media packets using row/column FEC streams.
- **Important symbols/config:**  
  `PROP_SIZE_TIME` (`size-time`, default `1s`) controls retention window; dynamic request sink pads `fec_%u` (max 2), always `sink` + `src`; state stores media/FEC packets in `GSequence` and column lookup hash; 2D matrix dimensions `l` (columns) and `d` (rows) inferred from FEC headers.
- **Core logic:**  
  `parse_header()` decodes 16-byte 2D FEC header; `check_fec()` decides discard/store/reconstruct; `xor_items()` rebuilds exactly one missing packet by XOR over protected set; recursive recovery triggered when newly stored media unlocks row/column checks.
- **Dependencies:** `gst/base` bit reader/writer helpers, RTP buffer API (`gst/rtp/gstrtpbuffer.h`), GLib (`GSequence`, `GHashTable`, `GList`), GStreamer pad/event/state APIs.
- **Integration role:** Used as FEC decoder in `rtpbin` (`fec-decoders` property); consumes media RTP + optional two FEC RTP streams and outputs repaired media RTP.
- **Risks:**  
  Strict dimensional consistency checks reject changing sender matrix; assumes valid RTP timing metadata for trimming (`DTS/PTS`); lock is dropped during `gst_pad_push()` (intentional) so correctness relies on careful ref/lifetime handling; malformed or short payloads are dropped.
- **Study notes:** Verify edge cases around wraparound seqnums with inferred `l/d`, and behavior when `size-time=0` (retention effectively disabled) under high loss bursts.

### `gstrtpst2022-1-fecdec.h`
- **Purpose:** Public declaration for `rtpst2022-1-fecdec` element type and registration.
- **Important symbols/config:** `GST_TYPE_RTPST_2022_1_FECDEC`, cast macro, `gst_rtpst_2022_1_fecdec_get_type()`, `GST_ELEMENT_REGISTER_DECLARE`.
- **Dependencies:** GStreamer core + GObject conventions.
- **Integration role:** Minimal API surface consumed by plugin loader and external code instantiating the element.
- **Risks:** Cast macro is a raw C cast (not type-checking macro), so misuse is easier in non-debug code.
- **Study notes:** Actual behavior/properties are entirely in `.c`; this header is intentionally thin.

### `gstrtpst2022-1-fecenc.c`
- **Purpose:** Implements SMPTE ST 2022-1 FEC encoder element `rtpst2022-1-fecenc`; generates row and column RTP FEC streams from input media RTP.
- **Important symbols/config:**  
  Properties: `columns` (`l`), `rows` (`d`), `pt` (FEC payload type), `enable-column-fec`, `enable-row-fec`; two SOMETIMES src pads `fec_0` (column) and `fec_1` (row) are created on state transition.
- **Core logic:**  
  `FecPacket` accumulates XOR parity; `fec_packet_update()` folds each media packet; `queue_fec_packet()` serializes 16-byte FEC header + parity payload; row packets sent immediately, column packets queued and delayed (`L <= delay < L*D`) via `target_media_seq`.
- **Dependencies:** Same RTP/base APIs as decoder, GLib containers (`GPtrArray`, `GQueue`), GStreamer state/pad/event system.
- **Integration role:** Producer side companion to decoder; commonly wired through `rtpbin fec-encoders`.
- **Risks:**  
  Requires strictly consecutive media seqnums and `SSRC==0` (hard error otherwise); property mutability note says some flags are PLAYING-mutable, but setter rejects changes in `> READY` globally before switch (potential behavioral inconsistency worth checking); queued column packets flushed on EOS.
- **Study notes:** Compare property mutability flags vs runtime guard; inspect whether `dec->fec_sinkpads` equivalent bookkeeping bug exists here (pad bookkeeping is internal and fixed layout).

### `gstrtpst2022-1-fecenc.h`
- **Purpose:** Public declaration for `rtpst2022-1-fecenc` type and registration.
- **Important symbols/config:** `GST_TYPE_RTPST_2022_1_FECENC`, cast macro, `gst_rtpst_2022_1_fecenc_get_type()`, registration declare macro.
- **Dependencies:** GStreamer core.
- **Integration role:** External/API entry point for creating encoder element.
- **Risks:** Same raw-cast macro caveat as decoder header.
- **Study notes:** Configuration surface (rows/columns/PT/enable flags) is defined in `.c`, not in header.

### `gstrtputils.c`
- **Purpose:** Small RTP helper implementation for mapping SDP-like `extmap-*` fields in a `GstStructure` to RTP header extension IDs.
- **Important symbols/config:** `gst_rtp_get_extmap_id_for_attribute(const GstStructure*, const gchar*)`; scans fields named `extmap-<id>`, matches value to `ext_name`, accepts IDs `1..14`.
- **Dependencies:** GLib string helpers, GStreamer `GstStructure` API.
- **Integration role:** Shared utility for RTP manager components that parse extension mapping metadata.
- **Risks:** Returns `0` for not found and for invalid ranges; caller must treat `0` as sentinel. ID range excludes 15 explicitly.
- **Study notes:** Check call sites for assumptions about one-byte/two-byte RTP header extension profiles and whether ID 15 handling is intentional per RFC constraints.

### `gstrtputils.h`
- **Purpose:** Internal RTP utility declarations/constants.
- **Important symbols/config:** `GST_RTP_NTP_UNIX_OFFSET` (`2208988800LL`), internal visibility declaration of `gst_rtp_get_extmap_id_for_attribute`.
- **Dependencies:** GStreamer core headers and visibility macros (`G_GNUC_INTERNAL`).
- **Integration role:** Shared include for RTP manager internals needing NTP/UNIX epoch conversion or extmap helper.
- **Risks:** Internal API only; external use would be unstable.
- **Study notes:** Track where `GST_RTP_NTP_UNIX_OFFSET` is consumed to verify consistent NTP timestamp conversions.

### `meson.build` (rtpmanager)
- **Purpose:** Build manifest for `gstrtpmanager` plugin in `gst-plugins-good/gst/rtpmanager`.
- **Important symbols/config:**  
  `rtpmanager_sources` includes new ST2022-1 FEC encoder/decoder and `gstrtputils.c`; `rtpmanager_headers` exported list; library target `gstrtpmanager`; dependencies `gstbase`, `gstnet`, `gstrtp`, `gstaudio`, `gio`; conditional `if get_option('rtpmanager').disabled()`.
- **Integration role:** Controls compilation, documentation source registration, plugin installation path.
- **Risks:** Any file list drift breaks build/docs; feature gating only at subdir level (no per-feature option granularity shown).
- **Study notes:** Useful anchor for identifying module boundaries and mandatory link deps for RTP manager.

### `rtpjitterbuffer.c`
- **Purpose:** Core RTP jitter buffer engine (`RTPJitterBuffer` GObject): packet ordering, duplicate suppression, buffering watermark mode, and RTP->PTS mapping with skew/RFC7273 logic.
- **Important symbols/config:**  
  Modes enum behavior (`NONE`, `SLAVE`, `BUFFER`, `SYNCED`); delay-derived watermarks (15%/90%); skew window constants (`MAX_WINDOW=512`, `MAX_TIME=2s`); packet queue is `GQueue` of `RTPJitterBufferItem`.
- **Core logic:**  
  `rtp_jitter_buffer_calculate_pts()` handles extended RTP timestamps, resync heuristics, RFC7273/NTP clock paths, and monotonicity guards; `calculate_skew()` implements low-point averaging skew estimator; insertion path keeps seqnum order while allowing event/query items (`seqnum=-1`).
- **Dependencies:** RTP/RTCP buffer APIs, GStreamer clock APIs (system/NTP/PTP calibration/mastering), GLib containers/mutex/signals.
- **Integration role:** Backend used by higher-level jitterbuffer/session elements to schedule playout and buffering state.
- **Risks:**  
  Complex clock-domain interplay (pipeline/media clocks, calibration) is error-prone; heavy conditional behavior for RTX/gaps/wraparound may hide corner-case regressions; some paths depend on valid input DTS presence.
- **Study notes:** For debugging A/V sync, focus on `need_resync`, `base_*` fields, and RFC7273 branches; for packet handling issues, inspect `rtp_jitter_buffer_insert()` duplicate and event interleaving behavior.

### `rtpjitterbuffer.h`
- **Purpose:** Public/internal interface for `RTPJitterBuffer` object and item structure.
- **Important symbols/config:**  
  `RTPJitterBuffer` state fields (clock/skew/buffering), `RTPJitterBufferItem` layout intentionally GList-compatible, function APIs for append/pop/flush/PTS calculation/sync introspection, `RTP_JITTER_BUFFER_MAX_WINDOW`.
- **Dependencies:** GStreamer core + RTCP headers, GLib object/type system.
- **Integration role:** Contract used by jitterbuffer/session implementations across `rtpmanager`.
- **Risks:** Exposed struct layout increases ABI sensitivity; callers must respect ownership and unlink precondition before `rtp_jitter_buffer_free_item()`.
- **Study notes:** The header docs explain intended mode semantics clearly; cross-check with `.c` for behavior divergences (especially buffering and RFC7273 flags).

