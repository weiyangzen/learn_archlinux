# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstbuffermemory.h

Source group: `group-025007-c7f356b5ca92`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/README`
- **Purpose:** Architectural guide for RTP payloaders/depayloaders in this directory, plus canonical `application/x-rtp` caps semantics and SDP/NEWSEGMENT mapping.
- **Important symbols/config:** Caps keys (`media`, `payload`, `clock-rate`, `encoding-name`, `encoding-params`, `ssrc`, `seqnum-offset`, `npt-*`, `play-speed`, `play-scale`, `maxptime`), sender/receiver timestamp formulas, jitterbuffer role/latency tradeoff.
- **Dependencies:** RTP/SDP/RTSP ecosystem and RFCs (3550/3551/4566 etc.), GStreamer timing model, `rtpjitterbuffer`, optionally `rtpbin`.
- **Integration role:** Shared behavioral contract all RTP elements should follow for caps normalization, timing, and SDP interoperability.
- **Risks:** Old examples/reference links; historical naming inconsistencies (`clock-base` vs `timestamp-offset`/`seqnum-base`) can confuse implementers.
- **Study notes:** Treat this as policy doc; compare each element’s setcaps/process logic against these rules when auditing bugs.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/TODO`
- **Purpose:** Legacy backlog for RTP module improvements.
- **Important symbols/config:** Items around MPEG4 config header handling, H263 packetization, ffmpeg bitrate/framerate negotiation.
- **Dependencies:** H263/MPEG4 payloaders and ffmpeg-based encode/decode behavior.
- **Integration role:** Signals known technical debt and historical pain points.
- **Risks:** Likely stale; tasks may be obsolete or already addressed elsewhere.
- **Study notes:** Useful for regression-hunting in H263/MPEG4 paths.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/dboolhuff.LICENSE`
- **Purpose:** BSD-style license notice for imported VP8 bool-huffman decoder code.
- **Important symbols/config:** Redistribution clauses, no-endorsement clause, warranty disclaimer.
- **Dependencies:** Applies to `dboolhuff.c/.h` lineage from WebM/libvpx.
- **Integration role:** Compliance artifact for third-party code.
- **Risks:** None in runtime; legal risk if omitted/mispackaged.
- **Study notes:** Keep bundled with derived files.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/dboolhuff.c`
- **Purpose:** Minimal runtime implementation of VP8 bool-decoder state bootstrap/refill.
- **Important symbols/config:** `vp8_norm[256]` normalization LUT, `vp8dx_start_decode`, `vp8dx_bool_decoder_fill`, `VP8DX_BOOL_DECODER_FILL` macro use.
- **Dependencies:** `dboolhuff.h`, GLib types via header; imported algorithm assumptions from libvpx.
- **Integration role:** Utility used by VP8 RTP paths for bitstream parsing.
- **Risks:** Manual bit-buffer math is fragile; `if (source_sz && !source)` check occurs after pointer arithmetic assignment.
- **Study notes:** Verify callers always initialize with valid source; fuzzing is valuable here.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/dboolhuff.h`
- **Purpose:** VP8 bool-decoder types, constants, macro refill loop, and inline decode helpers.
- **Important symbols/config:** `BOOL_DECODER`, `VP8_BD_VALUE`, `VP8_LOTS_OF_BITS`, `VP8DX_BOOL_DECODER_FILL`, `vp8dx_decode_bool`, `vp8_decode_value`, `vp8dx_bool_error`.
- **Dependencies:** `<limits.h>`, GLib annotations, architecture bit-width.
- **Integration role:** Core header-only decode logic shared by VP8 depay/parsing code.
- **Risks:** Macro complexity and bit-width dependence; inline function state mutation can hide subtle off-by-one/end-of-stream issues.
- **Study notes:** `vp8dx_bool_error` comments are unusually clear; use them for debugging EOF behavior.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/fnv1hash.c`
- **Purpose:** FNV-1 hash implementation used for Ogg-in-RTP identifiers.
- **Important symbols/config:** `FNV1_HASH_32_INIT`, `FNV1_HASH_32_PRIME`, `fnv1_hash_32_new/update/to_24`, `MASK_24`.
- **Dependencies:** GLib integer types.
- **Integration role:** Deterministic 24-bit ident generation for payload encoders.
- **Risks:** None major; algorithm intentionally simple/non-cryptographic.
- **Study notes:** `to_24` folds high byte into lower 24 bits via XOR.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/fnv1hash.h`
- **Purpose:** Public declarations for FNV-1 helper.
- **Important symbols/config:** Three hash API functions; includes GST headers.
- **Dependencies:** `gst/gst.h` and RTP/base headers (includes are broader than strictly needed).
- **Integration role:** Utility API used by payloaders needing stable stream IDs.
- **Risks:** Minimal; header dependency breadth slightly increases compile coupling.
- **Study notes:** Candidate for include-minimization cleanup.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstasteriskh263.c`
- **Purpose:** RTP H263-1998 depay-to-Asterisk-specific framing converter.
- **Important symbols/config:** Element `asteriskh263`; custom 6-byte header (`timestamp`,`length|M-bit`), `lastts` delta tracking; sink caps fixed to RTP H263-1998.
- **Dependencies:** `gstrtpbuffer`, `GstAdapter`, plugin registration helper.
- **Integration role:** Niche interoperability bridge for Asterisk format consumers.
- **Risks:** Uses `GST_BUFFER_PTS = rtp timestamp` (RTP clock units, not nanoseconds); adapter allocated but effectively unused in chain path.
- **Study notes:** Confirm downstream expects RTP-timestamp-like PTS or this is a timing mismatch.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstasteriskh263.h`
- **Purpose:** Type/class declaration for `GstAsteriskh263`.
- **Important symbols/config:** GObject type macros; struct fields `sinkpad`, `srcpad`, `adapter`, `lastts`.
- **Dependencies:** Gst core + adapter.
- **Integration role:** ABI boundary for the element implementation.
- **Risks:** Keeps `adapter` state though implementation does not really consume buffered assembly.
- **Study notes:** If refactoring, verify adapter necessity before removal.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstbuffermemory.c`
- **Purpose:** Helper to sequentially map/read across multi-memory `GstBuffer` blocks.
- **Important symbols/config:** `gst_buffer_memory_map`, `gst_buffer_memory_advance_bytes`, internal `buffer_memory_map_next`, `gst_buffer_memory_unmap`.
- **Dependencies:** GstBuffer/GstMemory API.
- **Integration role:** Shared parsing utility for elements that need linear consumption without copying.
- **Risks:** `advance_bytes` returns `FALSE` when exactly consuming buffer end because next block may not exist; callers must treat end-of-data carefully.
- **Study notes:** `offset` tracks global progress; good for parser state assertions.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstbuffermemory.h`
- **Purpose:** Struct and prototypes for segmented buffer mapping utility.
- **Important symbols/config:** `GstBufferMemoryMap` fields (`data`, `size`, `offset`, `total_size`, current mem index).
- **Dependencies:** Gst core.
- **Integration role:** Internal API (`G_GNUC_INTERNAL`) to avoid ad-hoc memory walking logic in multiple payloaders.
- **Risks:** Public struct with “private/public” comments invites misuse.
- **Study notes:** Respect lifecycle: map -> advance -> unmap.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtp.c`
- **Purpose:** RTP plugin entrypoint registering many RTP pay/depay elements.
- **Important symbols/config:** `plugin_init`, long `GST_ELEMENT_REGISTER(...)` list, `GST_PLUGIN_DEFINE`.
- **Dependencies:** `gstrtpelements.h`, GStreamer plugin framework.
- **Integration role:** Central module loader wiring all RTP element factories.
- **Risks:** Uses `ret |= ...`; if registration macro returns non-boolean status semantics change, aggregate can be misleading.
- **Study notes:** Registration list is authoritative inventory for this plugin build.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpL16depay.c`
- **Purpose:** RTP depayloader for L16 PCM audio (RFC 3551).
- **Important symbols/config:** `set_caps` parses `payload/clock-rate/encoding-params/channels/channel-order`; output `audio/x-raw S16BE`; `process_rtp_packet` validates `payload_len % bpf`, handles marker->`RESYNC`, channel reorder.
- **Dependencies:** RTP base depayload, `gstrtpchannels`, `gstrtputils`, GstAudio.
- **Integration role:** Converts RTP L16 packets into raw PCM while preserving channel semantics.
- **Risks:** Accepts numeric fields from strings via `atoi`; malformed values can degrade silently.
- **Study notes:** Good reference pattern for L8/L24 depayloaders.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpL16depay.h`
- **Purpose:** Type declaration for `GstRtpL16Depay`.
- **Important symbols/config:** Holds `GstAudioInfo info` and optional `order` mapping.
- **Dependencies:** RTP depayload base, audio, channel order helper.
- **Integration role:** Carries negotiated format state into packet processing.
- **Risks:** None notable.
- **Study notes:** Same structural pattern repeated across L8/L24 depayloaders.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpL16pay.c`
- **Purpose:** RTP payloader for L16 PCM audio.
- **Important symbols/config:** `set_caps` from `audio/x-raw S16BE`; advertises `encoding-params/channels/channel-order`; static PT mapping for mono/stereo 44.1k in caps; `handle_buffer` optional reorder then parent packetization.
- **Dependencies:** RTP base audio payload, `gstrtpchannels`.
- **Integration role:** Produces standards-compliant L16 RTP streams and useful SDP-facing caps.
- **Risks:** Channel reorder failure returns flow error; multi-channel custom orders need exact mapping.
- **Study notes:** `get_caps` consults downstream allowed caps to constrain upstream negotiation.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpL16pay.h`
- **Purpose:** Type declaration for `GstRtpL16Pay`.
- **Important symbols/config:** Stores parsed `GstAudioInfo` and RTP channel order pointer.
- **Dependencies:** RTP base audio payload + audio types.
- **Integration role:** Per-instance negotiation/runtime state holder.
- **Risks:** None significant.
- **Study notes:** Mirrors depay side for symmetric behavior.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpL24depay.c`
- **Purpose:** RTP depayloader for 24-bit PCM (RFC 3190 section 4).
- **Important symbols/config:** Similar to L16 depay but `S24BE`; `clock-rate` mandatory; marker -> `RESYNC`; optional channel reorder.
- **Dependencies:** RTP depayload base, GstAudio, channel utilities.
- **Integration role:** Bridges RTP L24 to raw audio.
- **Risks:** `payload` variable parsed but unused for mapping; warnings fallback to unpositioned channels if order unknown.
- **Study notes:** Slight ordering difference: drops non-audio meta before reorder attempt.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpL24depay.h`
- **Purpose:** Type declaration for L24 depayloader.
- **Important symbols/config:** `GstAudioInfo info`, `order`.
- **Dependencies:** Same as L16 depay header.
- **Integration role:** Negotiation/state carrier.
- **Risks:** None notable.
- **Study notes:** Parallel implementation family.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpL24pay.c`
- **Purpose:** RTP payloader for 24-bit PCM.
- **Important symbols/config:** `set_caps` sets RTP options (`audio`,`L24`,rate), `encoding-params/channels/channel-order`, sample options `3*channels`; reorder in `handle_buffer`.
- **Dependencies:** RTP base audio payload, channel helper.
- **Integration role:** Emits RFC 3190-style L24 packets.
- **Risks:** Same channel-order negotiation sensitivity as L16 pay.
- **Study notes:** `get_caps` narrows source `rate/channels` from downstream RTP caps.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpL24pay.h`
- **Purpose:** Type declaration for L24 payloader.
- **Important symbols/config:** `GstAudioInfo`, channel order pointer.
- **Dependencies:** RTP base audio payload.
- **Integration role:** Internal state definition.
- **Risks:** None.
- **Study notes:** Identical shape to L16/L8 pay headers.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpL8depay.c`
- **Purpose:** RTP depayloader for 8-bit PCM (RFC 3551).
- **Important symbols/config:** `set_caps` requires `clock-rate`, parses channels/order; output `audio/x-raw U8`; `process` maps RTP buffer manually and reorders channels if needed.
- **Dependencies:** RTP base depayload legacy `process` callback variant, GstAudio.
- **Integration role:** Raw U8 extraction path.
- **Risks:** Uses `process` (buffer-level) instead of newer `process_rtp_packet`; behavior consistency with other depayloaders should be verified.
- **Study notes:** Good comparison point for API migration differences inside same plugin.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpL8depay.h`
- **Purpose:** Type declaration for L8 depayloader.
- **Important symbols/config:** `info` + `order`.
- **Dependencies:** RTP depayload, audio headers.
- **Integration role:** Runtime config storage.
- **Risks:** None.
- **Study notes:** Standard boilerplate.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpL8pay.c`
- **Purpose:** RTP payloader for 8-bit PCM.
- **Important symbols/config:** Dynamic PT caps with `encoding-name=L8`; `set_caps` sets `encoding-params/channels`; sample option equals channel count; optional channel reorder.
- **Dependencies:** RTP base audio payload + channel helper.
- **Integration role:** Produces RTP L8.
- **Risks:** Same multi-channel order mapping pitfalls.
- **Study notes:** Uses non-quoted caps values (`media=audio`), functionally okay but stylistically mixed vs others.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpL8pay.h`
- **Purpose:** Type declaration for L8 payloader.
- **Important symbols/config:** Audio info + order.
- **Dependencies:** RTP base audio payload.
- **Integration role:** Runtime state.
- **Risks:** None.
- **Study notes:** Completes L8 pair.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpac3depay.c`
- **Purpose:** RTP depayloader for AC3 (RFC 4184).
- **Important symbols/config:** Accepts AC3 RTP caps; strips 2-byte AC3 RTP payload header (`FT`,`NF`) and outputs raw AC3 frame data.
- **Dependencies:** RTP base depayload, audio metadata helper.
- **Integration role:** RTP->`audio/x-ac3` decoding handoff.
- **Risks:** Explicitly does not handle fragmented packets beyond simple stripping (“don’t bother with fragmented packets yet”).
- **Study notes:** If interoperability issues appear, fragmentation support is first suspect.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpac3depay.h`
- **Purpose:** Type declaration for AC3 depayloader.
- **Important symbols/config:** No extra state beyond base class.
- **Dependencies:** RTP depayload base.
- **Integration role:** ABI declaration.
- **Risks:** None.
- **Study notes:** Very lean element.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpac3pay.c`
- **Purpose:** RTP payloader for AC3 with frame aggregation/fragmentation logic.
- **Important symbols/config:** `GstAdapter` queueing, AC3 frame scan via syncword `0x0b77`, `frmsizecod_tbl`, RTP AC3 header fields `FT/NF`, flush on EOS/discontinuity/MTU thresholds.
- **Dependencies:** RTP base payload, adapter, AC3 framing knowledge.
- **Integration role:** Converts AC3 access units into RFC 4184 packet stream.
- **Risks:** Complex parser/packetizer; malformed inputs or unusual bitstreams can desync scanning; timing aggregates from input durations.
- **Study notes:** `gst_rtp_ac3_pay_flush` is core path; good target for tests around MTU fragmentation and marker behavior.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpac3pay.h`
- **Purpose:** Type/state declaration for AC3 payloader.
- **Important symbols/config:** `adapter`, `first_ts`, cumulative `duration`, `NF` frame count.
- **Dependencies:** RTP base payload + adapter.
- **Integration role:** Stores packetization batch state across buffers/events.
- **Risks:** State reset correctness is critical on flush/state transitions.
- **Study notes:** Reset is called on `READY->PAUSED` and `PAUSED->READY`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpamrdepay.c`
- **Purpose:** RTP depayloader for AMR/AMR-WB (RFC 3267).
- **Important symbols/config:** Enforces constrained mode: mono, exact clock-rate (8k/16k), octet-aligned, no robust-sorting/interleaving; parses ToC list and reconstructs decoder input frame stream.
- **Dependencies:** RTP base depayload, frame-size tables (`nb_frame_size`/`wb_frame_size`), audio meta helpers.
- **Integration role:** Robust-ish AMR packet parser feeding `audio/AMR` or `audio/AMR-WB`.
- **Risks:** Rejects many valid RFC features (CRC, interleaving, robust sorting) by design; can fail interoperability with more advanced senders.
- **Study notes:** Duration is fixed at 20ms per AMR frame; marker mapped to `RESYNC`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpamrdepay.h`
- **Purpose:** Type/state declaration for AMR depayloader.
- **Important symbols/config:** Mode enum (NB/WB), feature flags (`octet_align`, `crc`, `robust_sorting`, `interleaving`), negotiated channel/timing params.
- **Dependencies:** RTP depayload base.
- **Integration role:** Stores SDP/caps-derived constraints consumed in parser.
- **Risks:** Several fields are parsed but currently unsupported combinations hard-fail.
- **Study notes:** Header reveals intended future extensibility not fully implemented in `.c`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpamrpay.c`
- **Purpose:** RTP payloader for AMR/AMR-WB.
- **Important symbols/config:** Builds CMR + ToC + speech payload layout, computes RTP time progression (`next_rtp_time`), validates frame sizes from TOC, enforces MTU fit, sets useful RTP caps defaults.
- **Dependencies:** RTP base payload, AMR frame-size tables, audio meta helper.
- **Integration role:** Encodes AMR access units into RFC 3267 RTP packets with timestamp continuity handling.
- **Risks:** Only supports octet-aligned/no-interleaving/no-CRC path; oversized input buffers error out.
- **Study notes:** `gst_rtp_amr_pay_recalc_rtp_time` avoids accumulated rounding error by using first timestamp delta.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpamrpay.h`
- **Purpose:** Type/state declaration for AMR payloader.
- **Important symbols/config:** Mode enum, `first_ts`, `first_rtp_time`, `next_rtp_time`.
- **Dependencies:** RTP base payload.
- **Integration role:** Holds timing state for RTP offset calculation.
- **Risks:** Timestamp discontinuity handling quality depends on state resets/recalculation path.
- **Study notes:** No adapter/queue; one input buffer maps to one RTP packet if MTU allows.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpbvdepay.c`
- **Purpose:** Depayload Broadcom Voice codecs BV16/BV32 (RFC 4298).
- **Important symbols/config:** `encoding-name` determines mode and expected clock-rate; marker maps to `RESYNC`; output `audio/x-bv, mode={16|32}`.
- **Dependencies:** RTP base depayload, audio helper.
- **Integration role:** Simple passthrough depacketization for BV codecs.
- **Risks:** Strict clock-rate checks may reject mislabeled but decodable streams.
- **Study notes:** Minimal logic; mostly caps validation and payload extraction.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpbvdepay.h`
- **Purpose:** Type declaration for BV depayloader.
- **Important symbols/config:** Stores selected `mode`.
- **Dependencies:** RTP base depayload.
- **Integration role:** Runtime mode persistence.
- **Risks:** None notable.
- **Study notes:** Straightforward.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpbvpay.c`
- **Purpose:** BV16/BV32 RTP payloader (RFC 4298).
- **Important symbols/config:** Sink requires `audio/x-bv mode=16|32`; mode selects RTP encoding name/clock-rate and frame payload options (`frame_size`, duration 10/20 ms).
- **Dependencies:** RTP base audio payload.
- **Integration role:** Packetizes fixed-size BV frames into RTP.
- **Risks:** Mode changes during stream are treated as fatal; renegotiation unsupported mid-stream.
- **Study notes:** `get_caps` maps downstream encoding-name back to sink `mode` for negotiation symmetry.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpbvpay.h`
- **Purpose:** Type declaration for BV payloader.
- **Important symbols/config:** `mode` field.
- **Dependencies:** RTP base audio payload.
- **Integration role:** Stores locked codec mode.
- **Risks:** None.
- **Study notes:** Small state footprint.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpceltdepay.c`
- **Purpose:** CELT RTP depayloader plus synthetic CELT header/comment emission.
- **Important symbols/config:** Defaults (`frame-size=480`, channels 1), parses optional `encoding-params`/`frame-size`, pushes generated ident/comment buffers before payload frames, parses variable-length size headers in packet payload.
- **Dependencies:** RTP base depayload, GstAudio, `gstrtputils`.
- **Integration role:** Adapts RTP CELT payload format into decoder-consumable CELT packet stream.
- **Risks:** Legacy codec path; custom header construction and multi-frame packet splitting are error-prone.
- **Study notes:** Produces multiple output buffers per RTP packet via `gst_rtp_base_depayload_push` and returns `NULL`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpceltdepay.h`
- **Purpose:** Type declaration for CELT depayloader.
- **Important symbols/config:** Keeps negotiated `frame_size`.
- **Dependencies:** RTP depayload base.
- **Integration role:** Runtime config for timestamp/duration assignment.
- **Risks:** Header comment truncated in license text (cosmetic source hygiene issue).
- **Study notes:** Simple state plus heavy logic in `.c`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpceltpay.c`
- **Purpose:** CELT RTP payloader with queueing/aggregation and CELT ident parsing.
- **Important symbols/config:** Ignores first packets as ident/comment (`packet` counter), parses ident to set RTP outcaps (`encoding-params`, `frame-size`), queues frames with per-frame length-prefix bytes, flushes when payload duration/size reaches limits.
- **Dependencies:** RTP base payload, `GQueue`, audio helper.
- **Integration role:** Encapsulates CELT packets into RTP format expected by matching depayloaders.
- **Risks:** Stateful packet index assumptions (ident first, comment second) can break with nonconforming upstream.
- **Study notes:** `qduration` can become unknown (`-1`) when any frame lacks duration.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpceltpay.h`
- **Purpose:** Type declaration for CELT payloader.
- **Important symbols/config:** `packet` index, queue, byte counters, queued duration.
- **Dependencies:** RTP base payload.
- **Integration role:** Accumulation state holder.
- **Risks:** Requires strict reset handling across state changes to avoid stale queue.
- **Study notes:** Header comment text also truncated (cosmetic).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpchannels.c`
- **Purpose:** RTP channel-order mapping utilities between RTP/DV naming and `GstAudioChannelPosition`.
- **Important symbols/config:** `gst_rtp_channel_orders[]` table, lookup helpers by position/name/index, default position creator.
- **Dependencies:** GstAudio channel enums.
- **Integration role:** Shared by many PCM/G722 payloaders/depayloaders for consistent channel-order caps negotiation and reorder operations.
- **Risks:** “Rough approximation” note means mappings are not exact to RFC semantics for all layouts.
- **Study notes:** `check_channels` tests set membership, not exact order; intentional for compatibility.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpchannels.h`
- **Purpose:** Public internal API for RTP channel order helpers.
- **Important symbols/config:** `GstRTPChannelOrder` struct, exported `gst_rtp_channel_orders`, lookup/create APIs.
- **Dependencies:** GstAudio.
- **Integration role:** Central contract for channel mapping helpers across RTP codecs.
- **Risks:** Includes `<string.h>/<stdlib.h>` in header unnecessarily (compile coupling).
- **Study notes:** Macro alias `channel_orders` -> `gst_rtp_channel_orders` used widely.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpdvdepay.c`
- **Purpose:** RTP DV depayloader (RFC 3189), reconstructing full DV frames from DIF blocks.
- **Important symbols/config:** `parse_encode` determines frame size/rate; accumulator buffer `acc`; `calculate_difblock_location`; header completeness mask (`header_mask`); marker/timestamp logic for frame boundaries.
- **Dependencies:** RTP base depayload, utils/meta copy.
- **Integration role:** Reassembles packetized DV into `video/x-dv` stream for DV demux/decoders.
- **Risks:** PAL/NTSC assumptions noted by author; unknown DIF block handling; partial-frame concealment by zero/init copy may hide loss artifacts.
- **Study notes:** Header mask `0x3f` gate before pushing marker-complete frame is key integrity check.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpdvdepay.h`
- **Purpose:** Type/state declaration for DV depayloader.
- **Important symbols/config:** Frame accumulator, frame format params (`width/height/rate`), `prev_ts`, `header_mask`.
- **Dependencies:** RTP depayload base.
- **Integration role:** Holds reconstruction state between packets.
- **Risks:** Macro bug: `GST_IS_RTP_DV_DEPAY_CLASS(obj)` uses undefined `klass` token (compile/maintainability defect).
- **Study notes:** Verify whether this macro is actually referenced; otherwise latent bug.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpdvpay.c`
- **Purpose:** RTP payloader for DV with mode selection (video-only, audio-only, bundled).
- **Important symbols/config:** `mode` enum property, `gst_dv_pay_negotiate` infers `encode` from DIF header bytes, `include_dif` filters DIF block types by mode, packetization in 80-byte DIF multiples, marker on last packet.
- **Dependencies:** RTP base payload, DV bitstream conventions.
- **Integration role:** Converts full DV frames into RFC 3189 RTP packet stream with negotiated caps.
- **Risks:** Heuristic format detection from raw DIF bytes; assumes integral DIF structure and valid frame content.
- **Study notes:** Negotiation is deferred until first frame (`negotiated` flag).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpdvpay.h`
- **Purpose:** Type declaration for DV payloader.
- **Important symbols/config:** `negotiated` flag + `GstDVPayMode`.
- **Dependencies:** RTP base payload.
- **Integration role:** Maintains one-time negotiation and payload mode state.
- **Risks:** Macro bug similar to depay header: `GST_IS_RTP_DV_PAY_CLASS(obj)` uses undefined `klass`.
- **Study notes:** Same latent macro hygiene issue.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpelement.c`
- **Purpose:** One-time RTP plugin subsystem init for shared metadata tags/quarks.
- **Important symbols/config:** `rtp_element_init`, `g_once_init_enter/leave`, quarks for video/audio meta tags.
- **Dependencies:** GST tag/video/audio type systems, `gstrtputils`.
- **Integration role:** Common init hook invoked by each element registration macro block.
- **Risks:** None significant; thread-safe one-time init pattern is correct.
- **Study notes:** This is glue, not codec logic.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpelements.h`
- **Purpose:** Central declaration header for all RTP element registration symbols and `rtp_element_init`.
- **Important symbols/config:** Long list of `GST_ELEMENT_REGISTER_DECLARE(...)`.
- **Dependencies:** GStreamer core headers and build config.
- **Integration role:** Shared registry contract between individual element translation units and `gstrtp.c`.
- **Risks:** Drift risk: declared elements must match implemented/registered set.
- **Study notes:** Good map of module scope; includes some elements not shown in this chunk.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpg722depay.c`
- **Purpose:** RTP depayloader for G.722.
- **Important symbols/config:** Handles static PT mapping nuance (`payload=G722` uses RTP clock 8000 but audio samplerate 16000), parses channel count from `encoding-params/channels`, marker->`RESYNC`.
- **Dependencies:** RTP base depayload, optional channel helper include (actual channel-order handling is disabled with `#if 0`).
- **Integration role:** Converts RTP G722 payload to `audio/G722` with corrected sample rate semantics.
- **Risks:** Channel-order support intentionally incomplete; potential confusion around RTP clock vs audio rate.
- **Study notes:** The 8k clock / 16k sample-rate handling is critical and standards-specific.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtp/gstrtpg722depay.h`
- **Purpose:** Type declaration for G722 depayloader.
- **Important symbols/config:** Stores negotiated `rate` and `channels`.
- **Dependencies:** RTP depayload base.
- **Integration role:** Runtime state for output caps and process behavior.
- **Risks:** None notable.
- **Study notes:** Minimal and consistent with other depayload headers.

