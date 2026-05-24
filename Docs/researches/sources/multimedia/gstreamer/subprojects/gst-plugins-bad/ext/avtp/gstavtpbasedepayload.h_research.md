# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/avtp/gstavtpbasedepayload.h

Source group: `group-024251-5ef51cf809d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/avtp/gstavtp.c`
- **Purpose:** Plugin entrypoint and high-level AVTP documentation block.
- **Important symbols/config:** `plugin_init()`, `GST_ELEMENT_REGISTER(...)` calls for all AVTP elements, `GST_PLUGIN_DEFINE(...)`.
- **Dependencies:** GStreamer core; docs indicate optional build-time `libavtp`.
- **Integration role:** Central registry that makes pay/depay/src/sink/CRF elements discoverable.
- **Risks:** `ret |= GST_ELEMENT_REGISTER(...)` means success is “any registered”; partial registration may still return success.
- **Study notes:** Large comment is operationally important (PTP/TAI sync, qdisc/ETF setup, capabilities).

## FILE: `.../gstavtpaafdepay.c`
- **Purpose:** Depayload AAF AVTP PDUs to `audio/x-raw`.
- **Important symbols/config:** `gst_avtp_aaf_depay_process`, caps template (S16BE/S24BE/S32BE/F32BE), `avtp_to_gst_rate/format`, feature consistency checks.
- **Dependencies:** `libavtp` (`avtp_aaf_pdu_get`), GStreamer audio APIs, `GstAvtpBaseDepayload`.
- **Integration role:** Listener-side AAF decoder stage after `avtpsrc`.
- **Risks:** Uses many `g_assert(res==0)` on packet field reads; malformed/unexpected library behavior can abort in debug builds.
- **Study notes:** First valid packet drives caps event; subsequent packets must match cached rate/depth/format/channels or are dropped.

## FILE: `.../gstavtpaafdepay.h`
- **Purpose:** Type/ABI declaration for AAF depayloader.
- **Important symbols/config:** `GstAvtpAafDepay` extends `GstAvtpBaseDepayload`; stores negotiated audio traits.
- **Dependencies:** `gstavtpbasedepayload.h`.
- **Integration role:** Shared contract for class init and runtime state.
- **Risks:** Stateful feature cache means stream format changes mid-stream are intentionally rejected.
- **Study notes:** `GST_ELEMENT_REGISTER_DECLARE(avtpaafdepay)` ties to plugin registration unit.

## FILE: `.../gstavtpaafpay.c`
- **Purpose:** Payload raw audio into AAF AVTP PDUs.
- **Important symbols/config:** `timestamp-mode` enum property, state-time header prebuild (`NULL->READY`, `READY->PAUSED`), `gst_avtp_aaf_pay_chain`.
- **Dependencies:** `libavtp` AAF setters, GStreamer audio caps parsing, `GstAvtpBasePayload`.
- **Integration role:** Talker-side AAF encoder feeding `avtpsink`.
- **Risks:** Header buffer allocated in state changes; failures there block element state transitions. Assumes valid caps before chain path.
- **Study notes:** AVTP timestamp comes from base payload timing model (`mtt`,`tu`,`processing-deadline`,`latency`).

## FILE: `.../gstavtpaafpay.h`
- **Purpose:** Type/enum definitions for AAF payloader.
- **Important symbols/config:** `GstAvtpAafTimestampMode` (`NORMAL`,`SPARSE`), per-stream cached audio params + reusable header memory.
- **Dependencies:** `gstavtpbasepayload.h`.
- **Integration role:** Defines property-backed behavior consumed by `.c`.
- **Risks:** `header` lifecycle must match state transitions to avoid leaks/UAF.
- **Study notes:** Captures wire-format config once caps are known.

## FILE: `.../gstavtpbasedepayload.c`
- **Purpose:** Abstract base for AVTP depayloaders.
- **Important symbols/config:** `streamid` property, sink pad (`application/x-avtp`), virtual `process`, custom segment handling, `gst_avtp_base_depayload_tstamp_to_ptime`.
- **Dependencies:** GStreamer element/pad/event API.
- **Integration role:** Common receive path, stream-id filter context, timestamp conversion, and downstream segment emission.
- **Risks:** Timestamp extrapolation around 32-bit wrap is subtle; logic should be fuzz/regression tested.
- **Study notes:** Drops upstream SEGMENT, then emits segment only after first valid AVTP payload so CAPS->SEGMENT order is preserved.

## FILE: `.../gstavtpbasedepayload.h`
- **Purpose:** Base depayloader public struct/API.
- **Important symbols/config:** Fields `streamid`, `last_dts`, `segment_sent`, `seqnum`; virtuals `process` and `sink_event`.
- **Dependencies:** GStreamer core.
- **Integration role:** Shared superclass for AAF/CVF/RVF depayloaders.
- **Risks:** `seqnum` is `guint8`; callers must expect wrap behavior.
- **Study notes:** Exposes helper `gst_avtp_base_depayload_push()` to enforce segment behavior.

## FILE: `.../gstavtpbasepayload.c`
- **Purpose:** Abstract base for AVTP payloaders.
- **Important symbols/config:** Properties `streamid`, `mtt`, `tu`, `processing-deadline`; `gst_avtp_base_payload_calc_ptime`.
- **Dependencies:** GStreamer pad/query/segment APIs.
- **Integration role:** Common talker timing model and latency-query cache.
- **Risks:** Requires valid incoming PTS (`g_assert`); non-timestamped upstream buffers are not tolerated.
- **Study notes:** AVTP presentation time = base_time + running_time + upstream latency + deadline + MTT + TU.

## FILE: `.../gstavtpbasepayload.h`
- **Purpose:** Base payloader type/API declaration.
- **Important symbols/config:** Stores timing knobs and runtime state (`latency`,`segment`,`seqnum`).
- **Dependencies:** GStreamer core.
- **Integration role:** Superclass for AAF/CVF/RVF payloaders and VF pay base.
- **Risks:** Mutable timing properties can affect sync guarantees if changed inconsistently.
- **Study notes:** Explicit helper for AVTP timestamp calculation.

## FILE: `.../gstavtpcrfbase.c`
- **Purpose:** Base transform for CRF-driven synchronization/checking.
- **Important symbols/config:** Properties `streamid`,`ifname`,`address`; AF_PACKET listener thread; CRF validation; moving average period estimation.
- **Dependencies:** `libavtp` CRF, POSIX sockets, GLib threads, `gstbasetransform`.
- **Integration role:** Side-channel CRF clock tracker used by `avtpcrfsync` and `avtpcrfcheck`.
- **Risks:** Threaded shared state appears unsynchronized (no locks/atomics), potential data races between listener and transform thread.
- **Study notes:** Handles MR changes by resetting period history; supports pull multipliers for nominal frequency.

## FILE: `.../gstavtpcrfbase.h`
- **Purpose:** CRF base structs for element + listener thread data.
- **Important symbols/config:** `GstAvtpCrfThreadData` stores socket/thread/control and estimated period state.
- **Dependencies:** `gstbasetransform`, Linux packet headers.
- **Integration role:** Contract for CRF consumers (`check` and `sync`).
- **Risks:** Shared mutable fields (`average_period`, `current_ts`, etc.) are read/write across threads.
- **Study notes:** Encodes CRF semantics (timestamp interval, base freq, pull, type, MR).

## FILE: `.../gstavtpcrfcheck.c`
- **Purpose:** Validate AVTP/H264 timestamps against CRF-derived clock.
- **Important symbols/config:** `drop-invalid` property, `transform_ip`, 25% period threshold, QoS message emission.
- **Dependencies:** CRF base/util, `libavtp` CVF/CRF helpers, math.
- **Integration role:** Listener-side quality gate/diagnostic stage.
- **Risks:** Uses extrapolation assumptions (AVTP tstamp “after” current CRF ts); discontinuities may produce false positives.
- **Study notes:** Can pass-through with logging or actively drop mismatched packets.

## FILE: `.../gstavtpcrfcheck.h`
- **Purpose:** Type declaration for CRF checker.
- **Important symbols/config:** Extends `GstAvtpCrfBase`, adds `drop_invalid`.
- **Dependencies:** CRF base header.
- **Integration role:** Property ABI for plugin registration/introspection.
- **Risks:** Behavior depends heavily on correctness of CRF side-channel state.
- **Study notes:** Minimal wrapper over base + transform implementation.

## FILE: `.../gstavtpcrfsync.c`
- **Purpose:** Rewrite AVTP (and optional H264) timestamps to align with CRF timing grid.
- **Important symbols/config:** `set_avtp_tstamp`, `set_avtp_mr_bit`, `transform_ip`, ceiling-based quantization to CRF period.
- **Dependencies:** CRF base/util, `libavtp` AAF/CVF.
- **Integration role:** Talker/relay path timestamp phase-lock stage before transmit.
- **Risks:** In-place buffer/timestamp mutation; if CRF not yet available it warns and passes through unsynchronized.
- **Study notes:** Also shifts `GST_BUFFER_PTS/DTS` so scheduler send time matches rewritten PDU timestamps.

## FILE: `.../gstavtpcrfsync.h`
- **Purpose:** Type declaration for CRF synchronizer.
- **Important symbols/config:** Thin subclass of `GstAvtpCrfBase`.
- **Dependencies:** CRF base header.
- **Integration role:** Enables element exposure and type checks.
- **Risks:** No extra state; all thread/timing caveats inherited from base.
- **Study notes:** Behavior entirely in `.c` transform logic.

## FILE: `.../gstavtpcrfutil.c`
- **Purpose:** Shared helpers for CRF sync/check.
- **Important symbols/config:** `buffer_size_valid`, `get_avtp_tstamp`, `h264_tstamp_valid`.
- **Dependencies:** `libavtp` AAF/CVF/common APIs.
- **Integration role:** Centralized packet validity/timestamp extraction utilities.
- **Risks:** Uses `g_assert` on field access; malformed library interactions can abort in debug.
- **Study notes:** Explicitly treats H264 timestamp validity via `H264_PTV` + CVF subtype.

## FILE: `.../gstavtpcrfutil.h`
- **Purpose:** Prototypes for CRF utility helpers.
- **Important symbols/config:** Exposes packet-size and timestamp helper APIs.
- **Dependencies:** `avtp.h`, CRF base type.
- **Integration role:** Shared include for `crfcheck`/`crfsync`.
- **Risks:** Header naming says “UTILS” while filename is singular; minor consistency issue only.
- **Study notes:** Narrow API surface keeps CRF callers simple.

## FILE: `.../gstavtpcvfdepay.c`
- **Purpose:** Depayload CVF/H.264 AVTP to `video/x-h264` (AVC/AU).
- **Important symbols/config:** AVTP header validation, FU-A reassembly, single-NAL handling, M-bit based frame push, codec_data caps synthesis.
- **Dependencies:** `libavtp` CVF/common, VF depay base.
- **Integration role:** Listener video path (`avtpsrc -> avtpcvfdepay -> decoder`).
- **Risks:** Unsupported STAP/MTAP/FU-B packets are dropped; packet loss triggers partial flush/discard strategy.
- **Study notes:** Maintains intermediate `fragments` buffer until FU-A end; pushes incomplete access units on loss as best effort.

## FILE: `.../gstavtpcvfdepay.h`
- **Purpose:** Type declaration for CVF depayloader.
- **Important symbols/config:** Fields `seqnum`, `fragments`.
- **Dependencies:** `gstavtpvfdepaybase.h`.
- **Integration role:** Instance state backing FU reassembly.
- **Risks:** Instance struct embeds `GstAvtpVfDepayBaseClass` (class type) instead of instance base; unusual and likely layout bug to verify.
- **Study notes:** Header should be cross-checked against compiled tree/upstream.

## FILE: `.../gstavtpcvfpay.c`
- **Purpose:** Payload AVC H.264 into CVF AVTP packets, with MTU-aware fragmentation.
- **Important symbols/config:** `gst_avtp_cvf_pay_extract_nals`, `gst_avtpcvpay_fragment_nal`, `prepare_avtp_packets`, codec_data parsing for NAL length size.
- **Dependencies:** `libavtp` CVF/common, VF pay base.
- **Integration role:** Talker video path (`encoder -> avtpcvfpay -> avtpsink`).
- **Risks:** Requires valid AVC `codec_data`; malformed/absent caps degrade operation. Only AVC/AU style supported.
- **Study notes:** Sets H264 timestamp on all fragments; AVTP timestamp/TV/M only on last fragment.

## FILE: `.../gstavtpcvfpay.h`
- **Purpose:** Type declaration for CVF payloader.
- **Important symbols/config:** Cached `header` packet and `nal_length_size`.
- **Dependencies:** `gstavtpvfpaybase.h`.
- **Integration role:** Stores codec-specific runtime context for fragmenter.
- **Risks:** `header` lifetime tied to state transitions; leak risk if error paths bypass cleanup.
- **Study notes:** Minimal state; heavy logic lives in `.c`.

## FILE: `.../gstavtprvfdepay.c`
- **Purpose:** Depayload RVF raw video AVTP stream (currently GRAY16_LE path).
- **Important symbols/config:** Rich AVTP RVF field validation; dynamic format lock (`format_fixed`); fragment assembly keyed by line/i_seq/EF.
- **Dependencies:** `libavtp` RVF/common, GStreamer video, VF depay base.
- **Integration role:** Listener raw-video path for IEEE 1722 RVF.
- **Risks:** Supports narrow format subset; many stream parameter mismatches cause drop. Loss handling discards incomplete frame.
- **Study notes:** Handles both large and small raster modes; computes line/fragment sizes from negotiated RVF metadata.

## FILE: `.../gstavtprvfdepay.h`
- **Purpose:** Type declaration for RVF depayloader.
- **Important symbols/config:** Stores fixed-format fields and derived fragmentation geometry.
- **Dependencies:** `gstavtpvfdepaybase.h`.
- **Integration role:** Stateful RVF decoder context across packets.
- **Risks:** Same unusual embedding of `GstAvtpVfDepayBaseClass` in instance struct; verify layout correctness.
- **Study notes:** Carries enough metadata to validate constant stream format after first packets.

## FILE: `.../gstavtprvfpay.c`
- **Purpose:** Payload raw video frames into RVF AVTP packets with raster-aware fragmentation.
- **Important symbols/config:** `new_caps` maps `GstVideoInfo` -> RVF fields; large/small raster split; per-fragment line/i_seq/EF metadata; timestamp on first fragment.
- **Dependencies:** `libavtp` RVF/common, GStreamer video, VF pay base.
- **Integration role:** Talker raw-video path.
- **Risks:** Limited format/interlace/depth support; error path around PD/frame-rate branch deserves careful review.
- **Study notes:** Uses fixed payload size via padding so stream_data_len stays constant.

## FILE: `.../gstavtprvfpay.h`
- **Purpose:** Type declaration for RVF payloader.
- **Important symbols/config:** Fragment geometry (`fragment_size`, `num_lines`, `i_seq_max`) and reusable header/padding buffers.
- **Dependencies:** `gstavtpvfpaybase.h`.
- **Integration role:** Runtime state for RVF packet generator.
- **Risks:** Padding buffer management must match caps renegotiation/state resets.
- **Study notes:** Encapsulates large-raster bookkeeping.

## FILE: `.../gstavtpsink.c`
- **Purpose:** Network sink that transmits AVTPDUs via AF_PACKET + SO_TXTIME.
- **Important symbols/config:** Properties `ifname`,`address`,`priority`; socket setup with `SO_PRIORITY` and `SO_TXTIME(CLOCK_TAI)`; custom render scheduling and errqueue parsing.
- **Dependencies:** Linux packet/txtime APIs, GStreamer `GstBaseSink`.
- **Integration role:** Final talker egress stage after payload/sync elements.
- **Risks:** Hardcoded `TAI_OFFSET` (37s) is brittle vs leap-second updates; bad host time sync causes missed/deferred TX.
- **Study notes:** Overrides `get_times` to disable base sink timing; uses SCM_TXTIME control message per packet.

## FILE: `.../gstavtpsink.h`
- **Purpose:** Type declaration for AVTP sink.
- **Important symbols/config:** Socket fd/address and prebuilt `msghdr` storage.
- **Dependencies:** `gstbasesink`, Linux `sockaddr_ll`.
- **Integration role:** Persistent transport state between start/render/stop.
- **Risks:** Raw socket privileges/capabilities required by deployment.
- **Study notes:** `msg` allocation/cleanup paired with start/stop.

## FILE: `.../gstavtpsrc.c`
- **Purpose:** Network source receiving AVTPDUs from multicast MAC on AF_PACKET socket.
- **Important symbols/config:** Properties `ifname`,`address`; live `GstPushSrc` config (`do_timestamp`, blocksize 1500); cancellable receive in `fill`.
- **Dependencies:** Linux packet sockets, GIO `GSocket`/`GCancellable`, GStreamer `GstPushSrc`.
- **Integration role:** Listener ingress stage before depayloaders.
- **Risks:** `gst_buffer_unmap` appears duplicated in one error branch after already unmapping; verify for potential bug.
- **Study notes:** Uses `ETH_P_TSN` and `PACKET_ADD_MEMBERSHIP` for destination MAC filtering.

## FILE: `.../gstavtpsrc.h`
- **Purpose:** Type declaration for AVTP source.
- **Important symbols/config:** Stores interface/mac properties plus `GSocket` and cancellable.
- **Dependencies:** `gstpushsrc`, GIO.
- **Integration role:** Runtime socket ownership and unlock behavior.
- **Risks:** Correct lock discipline around cancellable is important during stop/unlock races.
- **Study notes:** Thin wrapper around push-src lifecycle hooks.

## FILE: `.../gstavtpvfdepaybase.c`
- **Purpose:** Abstract video depay base on top of AVTP base depay.
- **Important symbols/config:** `out_buffer` aggregation lifecycle; `gst_avtp_vf_depay_base_push` lazily emits caps via subclass callback.
- **Dependencies:** `gstavtpbasedepayload`.
- **Integration role:** Shared push/caps sequencing for CVF/RVF depayloaders.
- **Risks:** Requires subclass `depay_push_caps` non-null when first push occurs; uses assertions.
- **Study notes:** Cleans up pending `out_buffer` on `READY->NULL`.

## FILE: `.../gstavtpvfdepaybase.h`
- **Purpose:** Video depay base type and callback declaration.
- **Important symbols/config:** callback typedef `GstAvtpDepayVdDepayPushCapsFunction`; `out_buffer`.
- **Dependencies:** AVTP base depay header.
- **Integration role:** Contract for subclass caps push and buffer aggregation.
- **Risks:** `GST_AVTP_VF_DEPAY_BASE_GET_CLASS` macro references `GST_AVTP_VF_DEBAYPAY_BASE` (typo) which looks incorrect; verify build headers.
- **Study notes:** Another place to validate header consistency with generated/installed headers.

## FILE: `.../gstavtpvfpaybase.c`
- **Purpose:** Abstract video pay base adding MTU/interval-aware packet scheduling.
- **Important symbols/config:** Properties `mtu`, `measurement-interval`, `max-interval-frames`; chain path builds AVTP packet array then spreads DTS/PTS (`gst_avtp_vf_pay_base_spread_ts`).
- **Dependencies:** AVTP base payload, subclass callbacks `new_caps`/`prepare_avtp_packets`.
- **Integration role:** Shared timing/fragment-send orchestration for CVF/RVF payloaders.
- **Risks:** Timestamp spreading can push packet times later than source DTS under pressure; logs warning but still proceeds.
- **Study notes:** Handles flush-stop caveat: seeking while PLAYING may mis-time first post-flush frames.

## FILE: `.../gstavtpvfpaybase.h`
- **Purpose:** Video pay base type, shared properties, subclass callback API.
- **Important symbols/config:** `mtu`, `measurement_interval`, `max_interval_frames`, `last_interval_ct`.
- **Dependencies:** AVTP base payload header.
- **Integration role:** Interface layer for CVF/RVF pay implementations.
- **Risks:** Property misconfiguration directly affects TSN conformance and packet pacing.
- **Study notes:** No direct public helper APIs here; behavior implemented in `.c`.

## FILE: `.../meson.build`
- **Purpose:** Build wiring for AVTP plugin sources/headers/docs and feature gating.
- **Important symbols/config:** `avtp_sources`, `avtp_headers`, `plugin_sources['avtp']`; option `avtp`; dependency `avtp >= 0.2.0`.
- **Dependencies:** Linux host check + `struct sock_txtime` availability, libs `gio`, `gstaudio`, `gstvideo`, `libm`, `libavtp`.
- **Integration role:** Conditionally builds `gstavtp` shared plugin only on supported Linux + found dependency.
- **Risks:** If option enabled on unsupported host it hard-errors; otherwise silently skips plugin via `subdir_done()`.
- **Study notes:** Explicit source list is useful for auditing element coverage and doc extraction.

