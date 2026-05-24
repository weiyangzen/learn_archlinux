# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rist/gstristrtxreceive.c

Source group: `group-024489-ea61352dbd71`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rist/gstrist.c`
- **Purpose:** Utility logic for RIST RTP sequence number extension (`16-bit seq -> 32-bit extended seq`) with wrap/unwrap handling.
- **Important symbols/configuration:** `gst_rist_rtp_ext_seq(guint32 *extseqnum, guint16 seqnum)`; sentinel init value `-1`; uses `G_MAXINT16` as half-range threshold.
- **Dependencies:** GLib/GStreamer core macros (`g_return_val_if_fail`, `GST_WARNING`).
- **Integration role:** Shared by `ristrtpext` and `ristrtxsend` to maintain stable packet history/indexing across seqnum wrap.
- **Risks:** Behavior is intentionally asymmetric: in one forward-jump unwrap case it returns adjusted value without updating stored `*extseqnum`; callers must understand this contract.
- **Study notes:** This is a 16-bit adaptation of `gst_rtp_buffer_ext_timestamp` semantics; read it as “monotonic tracker with bounded backward interpretation.”

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rist/gstrist.h`
- **Purpose:** Public internal header for all RIST plugin element type declarations and shared helper APIs.
- **Important symbols/configuration:** Type macros and `GST_ELEMENT_REGISTER_DECLARE` for `ristsrc`, `ristsink`, `ristrtxsend`, `ristrtxreceive`, `ristrtpext`, `ristrtpdeext`; helper APIs `gst_rist_rtp_ext_seq`, `gst_rist_rtx_send_set_extseqnum`, `gst_rist_rtx_send_clear_extseqnum`.
- **Dependencies:** `<gst/gst.h>`.
- **Integration role:** Central ABI surface tying sub-elements together.
- **Risks:** Tight coupling between sink/src RTCP handlers and `ristrtxsend` internals through exported setter/clearer methods.
- **Study notes:** This header defines the plugin’s element graph vocabulary.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rist/gstristplugin.c`
- **Purpose:** Plugin entry point and element registration.
- **Important symbols/configuration:** `plugin_init`, `GST_PLUGIN_DEFINE`, registers `ristsrc`, `ristsink`, `ristrtxsend`, `ristrtxreceive`, `roundrobin`, `ristrtpext`, `ristrtpdeext`.
- **Dependencies:** `gstrist.h`, `gstroundrobin.h`, GStreamer plugin macros.
- **Integration role:** Makes all RIST-related elements discoverable under one plugin.
- **Risks:** `ret |= GST_ELEMENT_REGISTER(...)` means partial registration can still return success if at least one registration succeeded.
- **Study notes:** Registration order reflects runtime composition dependencies (source/sink + helper elements).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rist/gstristrtpdeext.c`
- **Purpose:** Removes RIST RTP header extension; optionally restores dropped MPEG-TS null packets; drops very old packets using extended seq checks.
- **Important symbols/configuration:** `GstRistRtpDeext`, chain function `gst_rist_rtp_deext_chain`; extension ID check `('R'<<8|'I')`; read-only props `max-ext-seqnum`, `have-ext-seqnum`.
- **Dependencies:** RTP buffer APIs (`gst/rtp/rtp.h`), buffer/memory map APIs.
- **Integration role:** Receiver-side normalization stage (`ristsrc` RTX path) before jitterbuffer/downstream RTP consumers.
- **Risks:** Manual packet reconstruction and header rewriting are sensitive to malformed extension/payload combinations; intentionally drops packets older than half-window (`G_MAXINT16`) relative to max seen.
- **Study notes:** NPD restoration only tracks first 7 TS packets (7-bit bitmap); extension length is expected to be exactly one 32-bit word.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rist/gstristrtpext.c`
- **Purpose:** Adds RIST RTP header extension; can remove TS null packets and/or attach sequence-number extension.
- **Important symbols/configuration:** `drop-null-ts-packets`, `sequence-number-extension` properties; `extseqnum` state reset on `GST_BUFFER_FLAG_DISCONT`; extension payload encoding in 4 bytes.
- **Dependencies:** RTP buffer APIs, in-place payload edits (`memmove`), `gst_rist_rtp_ext_seq`.
- **Integration role:** Sender-side pre-dispatch stage in `ristsink`.
- **Risks:** Hard error if incoming RTP already has extension; hard error for padding when null-drop is enabled; only first 7 TS packets scanned, so benefit is bounded.
- **Study notes:** Acts as pass-through when both properties are false.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rist/gstristrtxreceive.c`
- **Purpose:** Converts RIST retransmission packets back to original stream form and flags them as retransmissions.
- **Important symbols/configuration:** Detect RTX by SSRC LSB (`ssrc & 1`), clear LSB for output SSRC, set `GST_RTP_BUFFER_FLAG_RETRANSMISSION`; stats props `num-rtx-requests`, `num-rtx-packets`.
- **Dependencies:** RTP buffer parsing, custom upstream event handling (`GstRTPRetransmissionRequest`).
- **Integration role:** Receiver auxiliary path element used by `ristsrc`.
- **Risks:** Assumes RIST SSRC convention is always respected; malformed/non-RTP buffers are dropped with warning.
- **Study notes:** Mainly lightweight metadata/SSRC translation plus counters.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rist/gstristrtxsend.c`
- **Purpose:** Maintains per-SSRC RTP history and serves retransmissions on upstream request events.
- **Important symbols/configuration:** `SSRCRtxData` with `GSequence` queue; properties `max-size-time`, `max-size-packets`, stats counters; RTX SSRC = master SSRC + 1; async push via `GstDataQueue` task loop.
- **Dependencies:** RTP APIs, `GSequence`, `GHashTable`, `GstDataQueue`, `gst_rist_rtp_ext_seq`.
- **Integration role:** Sender auxiliary path used by `ristsink`/`rtpbin` `request-aux-sender`.
- **Risks:** Extension parsing in `process_buffer()` appears inconsistent with `ristrtpext` layout (uses `bits` and `GST_READ_UINT16_BE(extdata)`); verify correctness for sequence-extension-assisted NACK lookup.
- **Study notes:** Queue trimming is packet-count/time based per SSRC; retransmit packets are deep-copied and SSRC-adjusted.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rist/gstristsink.c`
- **Purpose:** RIST transmitter bin (TR-06-1 + parts of TR-06-2), including bonding support and retransmission handling.
- **Important symbols/configuration:** `GstRistSink`, `RistSenderBond`, `bonding-method` enum (`broadcast`/`round-robin`), optional custom `dispatcher`, props for RTCP intervals/bandwidth, multicast options, RIST extension toggles.
- **Dependencies:** `rtpbin`, UDP elements, `ristrtxsend`, `ristrtpext`, `roundrobin`, GI/O DNS/socket APIs.
- **Integration role:** Top-level sender element composing all helper elements and per-link sessions.
- **Risks:** Multiple correctness issues visible in this file:
  - `PROP_PORT` odd-port early `return` while `bonds_lock` is held (lock leak/deadlock risk).
  - `gst_rist_sink_get_bonds()` serializes with `:` separators, while parser expects comma-separated entries.
  - `gst_rist_sink_set_bonds()` allocates `addrs` and does not free it on success (leak).
- **Study notes:** RTCP APP subtype 0 sends range NACK requests upstream; subtype 1 conveys seqnum extension to `ristrtxsend`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rist/gstristsrc.c`
- **Purpose:** RIST receiver bin (TR-06-1 + parts of TR-06-2), URI handler (`rist://`), bonding, RTP de-extension, RTX receive path.
- **Important symbols/configuration:** `GstRistSrc`, `RistReceiverBond`, URI query-to-property mapping, dynamic payload support via `caps`/`encoding-name`, jitterbuffer tuning (`reorder-section`, `max-rtx-retries`).
- **Dependencies:** `rtpbin`, UDP/dynudpsink, `ristrtxreceive`, `ristrtpdeext`, GI/O resolver/socket, `gst/net` metadata.
- **Integration role:** Top-level receiver element feeding RTP downstream while handling RTCP/NACK internals.
- **Risks:** Several concrete issues:
  - `PROP_PORT` odd-port early `return` while `bonds_lock` is held (deadlock risk).
  - `gst_rist_src_get_bonds()` uses `:` joining but setter parses comma list.
  - `gst_rist_src_set_bonds()` leaks `addrs` on success.
  - `PROP_ENCODING_NAME` path unrefs `caps` without NULL check; `gst_rist_src_request_pt_map()` can return `NULL`.
  - `gst_rist_src_change_state()` calls `gst_rist_src_start()` on `NULL->READY` but ignores failure result.
- **Study notes:** RTCP send address is learned dynamically for unicast via `GstNetAddressMeta` probes.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rist/gstroundrobin.c`
- **Purpose:** Generic dispatcher element distributing incoming buffers evenly across requested src pads (non-duplicating alternative to `tee`).
- **Important symbols/configuration:** Request pad template `src_%d`; per-instance `index`; chain picks one src pad per buffer.
- **Dependencies:** Core GStreamer element/pad APIs.
- **Integration role:** Optional bonding dispatcher in `ristsink` for link load distribution.
- **Risks:** No explicit policy for backpressure balancing between branches; pushes directly to selected pad in strict round-robin order.
- **Study notes:** Sink pad proxies caps/scheduling but not allocation (explicitly noted).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rist/gstroundrobin.h`
- **Purpose:** Public type declaration for `roundrobin` element.
- **Important symbols/configuration:** `GST_TYPE_ROUND_ROBIN`, cast macros, `gst_round_robin_get_type`, register declaration.
- **Dependencies:** `<gst/gst.h>`.
- **Integration role:** Enables plugin-level registration and use in bin construction.
- **Risks:** Minimal; standard GObject/GStreamer header.
- **Study notes:** Kept intentionally small; behavior lives fully in `.c`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rist/meson.build`
- **Purpose:** Build definition for the `gstrist` plugin library and doc source tracking.
- **Important symbols/configuration:** `rist_sources`, `rist_headers`, `plugin_sources['rist']`, option gate `if get_option('rist').disabled()`, library target `gstrist`.
- **Dependencies:** `gstrtp_dep`, `gstnet_dep`, `gio_dep`; common bad-plugin c args/include dirs.
- **Integration role:** Wires all RIST/roundrobin sources into `gst-plugins-bad` build/install pipeline.
- **Risks:** Feature is fully compile-time gated by Meson option; disabled option silently excludes the entire subdir.
- **Study notes:** Source list matches the runtime element set registered in `gstristplugin.c`.

