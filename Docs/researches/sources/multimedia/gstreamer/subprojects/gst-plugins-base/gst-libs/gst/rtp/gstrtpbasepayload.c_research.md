# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/rtp/gstrtpbasepayload.c

Source group: `group-024770-bee7797f680f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/rtp/gstrtpbasepayload.c`
- **Purpose:** Core abstract `GstElement` base for RTP payloaders; handles caps negotiation, RTP header field population (SSRC/PT/seq/timestamp), packet push, and header-extension/meta plumbing.
- **Important symbols/config:** `GstRTPBasePayloadPrivate`; defaults (`DEFAULT_MTU`, `DEFAULT_PT`, random offsets); properties like `perfect-rtptime`, `scale-rtptime`, `onvif-no-rate-control`, `auto-header-extension`; signals `request-extension`, `add-extension`, `clear-extensions`.
- **Dependencies:** `gstrtpbuffer` for RTP header mutation, `gstrtpmeta` for source meta/CSRC, `gstrtphdrext` for extension objects and caps attributes, GStreamer pad/event/query/state APIs.
- **Integration role:** Subclasses implement `set_caps`/`handle_buffer`; base class enforces negotiation and then normalizes outgoing RTP packets via `gst_rtp_base_payload_prepare_push()` and `gst_rtp_base_payload_push(_list)`.
- **Risks:** Negotiation failure leads to `GST_FLOW_NOT_NEGOTIATED`; extension size contract violations can trigger fatal `g_error` (memory-corruption guard); mixed one-byte/two-byte RTP ext writing is rejected; timestamp behavior depends heavily on `PTS/OFFSET/segment` correctness.
- **Study notes:** Follow lifecycle: `READY->PAUSED` seeds seq/ssrc/ts bases, `CAPS` triggers negotiation, `chain` stores input metadata copy for extension writers, `prepare_push` computes RTP time (perfect-offset mode vs running-time mode).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/rtp/gstrtpbasepayload.h`
- **Purpose:** Public API and class contract for RTP payload base class.
- **Important symbols/config:** `GstRTPBasePayload` struct fields (timing, seq/PT/SSRC, pads, segment); class vfuncs `get_caps`, `set_caps`, `handle_buffer`, event/query hooks.
- **Dependencies:** GStreamer core + RTP prelude export macros.
- **Integration role:** Subclass authors use helpers (`set_options`, `set_outcaps(_structure)`, `allocate_output_buffer`, `push`, `is_filled`), and override vfuncs.
- **Risks:** Several struct members are public for ABI/history; misuse outside expected subclass flow can desync negotiation/state.
- **Study notes:** Treat it as a framework contract: set media/encoding/clock-rate before pushing, then let base class stamp headers.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/rtp/gstrtpbuffer.c`
- **Purpose:** Low-level RTP packet utility layer for allocation, mapping/validation, field accessors, payload extraction, and RFC 5285 extension parsing/writing.
- **Important symbols/config:** Internal `GstRTPHeader` bitfield layout; `gst_rtp_buffer_map/unmap`; extension APIs (`get/set/remove_extension_data`, one-byte/two-byte add/get helpers); timestamp extension helper `gst_rtp_buffer_ext_timestamp`.
- **Dependencies:** GStreamer buffer/memory mapping, byte-order macros, payload info lookup (`gst_rtp_payload_info_for_pt`).
- **Integration role:** Used by payloaders/depayloaders to safely manipulate RTP packets without manual byte arithmetic.
- **Risks:** `gst_rtp_buffer_set_packet_len` and `gst_rtp_buffer_pad_to` are marked incomplete (`FIXME`); strict validation rejects reserved PT values and malformed CSRC/ext/padding; extension append assumes homogeneous RFC5285 header mode.
- **Study notes:** Mapping model splits packet into header/ext/payload/padding regions (`data[0..3]`), with lazy payload mapping and `ensure_buffers()` when rewriting extension memory layout.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/rtp/gstrtpbuffer.h`
- **Purpose:** Public declarations for RTP buffer manipulation API.
- **Important symbols/config:** `GstRTPBuffer` struct and `GST_RTP_BUFFER_INIT`; packet/header/payload functions; extension helper APIs; flags enums (`GstRTPBufferFlags`, `GstRTPBufferMapFlags`).
- **Dependencies:** `gstrtppayloads.h`, GStreamer core.
- **Integration role:** Stable header for plugins/apps handling `application/x-rtp`.
- **Risks:** API exposes operations requiring writability/map discipline; callers must honor constraints (e.g., extension IDs, CSRC count <= 15).
- **Study notes:** Useful entry points for packet inspectors, jitter/storage components, and custom RTP tooling.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/rtp/gstrtpdefs.h`
- **Purpose:** Shared RTP-level enum definitions.
- **Important symbols/config:** `GstRTPProfile` (`AVP`, `SAVP`, `AVPF`, `SAVPF`).
- **Dependencies:** RTP prelude export layer.
- **Integration role:** Common type used across RTP stack configuration/signaling.
- **Risks:** Minimal; enum expansion requires ABI care.
- **Study notes:** Conceptual glue for profile selection in higher-level session logic.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/rtp/gstrtphdrext.c`
- **Purpose:** Abstract framework for RTP header extensions: creation, identification, caps attribute translation, read/write dispatch, and registry discovery by URI.
- **Important symbols/config:** `GstRTPHeaderExtensionPrivate` (`ext_id`, direction, wants-update flag); NTP-64/NTP-56 helpers; `gst_rtp_header_extension_set_attributes_from_caps`; factory filter by metadata class/URI/rank.
- **Dependencies:** GStreamer element factory/registry, caps/structure APIs, RTP buffer extension conventions.
- **Integration role:** Bridges SDP-like extmap caps fields (`extmap-N`) with concrete extension element instances used by payloaders/depayloaders.
- **Risks:** Strict caps format validation (string vs array-of-3-strings) can reject malformed signaling; `ext_id` must be set and <256; discovery depends on proper factory metadata/rank.
- **Study notes:** Direction handling has “inherited” semantics; helper function can emit compact string form or full `[direction,uri,attributes]` array.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/rtp/gstrtphdrext.h`
- **Purpose:** Public type system and subclass API for RTP header extensions.
- **Important symbols/config:** Flags (`ONE_BYTE`, `TWO_BYTE`), direction enum, vfunc contract (`get_max_size`, `write`, `read`, caps/attrs hooks), URI metadata key, creation/list APIs.
- **Dependencies:** `gstrtpbuffer.h` and GStreamer element base.
- **Integration role:** Contract that extension plugins implement; consumed by base payload/depayload classes.
- **Risks:** Incorrect `get_max_size`/`write` implementations can cause write overflows or negotiation failures upstream.
- **Study notes:** Subclasses should set URI metadata and support consistent caps<->attribute roundtrip.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/rtp/gstrtpmeta.c`
- **Purpose:** Defines `GstRTPSourceMeta` for carrying SSRC/CSRC provenance through buffers.
- **Important symbols/config:** `gst_buffer_add/get_rtp_source_meta`; source count helper caps at 15; meta transform only supports copy.
- **Dependencies:** GStreamer meta API; consumed by RTP base payload.
- **Integration role:** Enables payloader to write CSRC list/extra source context into outgoing RTP headers.
- **Risks:** CSRC append bounded by `GST_RTP_SOURCE_META_MAX_CSRC_COUNT`; non-copy transforms drop meta.
- **Study notes:** Metadata is intentionally lightweight and designed to match RTP header CSRC constraints.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/rtp/gstrtpmeta.h`
- **Purpose:** Public declaration of `GstRTPSourceMeta` and helper APIs.
- **Important symbols/config:** struct fields (`ssrc_valid`, `csrc[]`, `csrc_count`), max CSRC constant (15), API type/info macros.
- **Dependencies:** RTP prelude + GStreamer meta interfaces.
- **Integration role:** Public contract for producers/consumers of source provenance metadata.
- **Risks:** Direct struct mutation by callers can bypass validation helpers.
- **Study notes:** Use helper functions for safe set/append semantics.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/rtp/gstrtppayloads.c`
- **Purpose:** Static registry of RTP payload definitions and lookup helpers.
- **Important symbols/config:** `info[]` table (PT/media/encoding/rate/params/bitrate), lookup by PT and by `(media, encoding_name)`.
- **Dependencies:** `gstrtppayloads.h`, GLib string utilities.
- **Integration role:** Used by RTP helpers (e.g., default clock-rate resolution) and negotiation logic for known payload formats.
- **Risks:** Table staleness or missing entries for newer encodings; dynamic entries use `G_MAXUINT8` sentinel and rely on name-based lookup.
- **Study notes:** Case-insensitive encoding-name lookup is intentional for SDP interoperability.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/rtp/gstrtppayloads.h`
- **Purpose:** Public RTP payload enums/constants and lookup API.
- **Important symbols/config:** `GstRTPPayload` fixed PT enum; string macros for pad templates; dynamic PT range macro; `GstRTPPayloadInfo` schema.
- **Dependencies:** RTP prelude and GStreamer.
- **Integration role:** Shared vocabulary for RTP elements and template caps declarations.
- **Risks:** Legacy compatibility macros can confuse if mixed with modern dynamic payload signaling.
- **Study notes:** Prefer lookup APIs over hardcoded tables in downstream code.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/rtp/meson.build`
- **Purpose:** Build/install definition for `gstreamer-rtp-1.0` library.
- **Important symbols/config:** `rtp_sources/rtp_headers`; generated enum types (`gnome.mkenums_simple`); shared library `gst_rtp`; pkg-config + GIR generation; dependency declaration/override.
- **Dependencies:** `audio_dep`, `gst_base_dep`, Meson GNOME module, introspection toggles.
- **Integration role:** Connects RTP library into gst-plugins-base build graph, headers install path, introspection artifacts, and dependency export.
- **Risks:** Source/header list drift can break docs/GIR/enums generation; static vs shared GIR path differences require CI coverage.
- **Study notes:** `BUILDING_GST_RTP` define controls symbol visibility via prelude header.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/rtp/rtp-prelude.h`
- **Purpose:** Symbol visibility prelude for RTP library API macros.
- **Important symbols/config:** `GST_RTP_API` resolves to `GST_API_EXPORT` when building library, else `GST_API_IMPORT`.
- **Dependencies:** GStreamer base export macros.
- **Integration role:** Included by public RTP headers to keep ABI/export annotations consistent.
- **Risks:** Mis-set `BUILDING_GST_RTP` can cause wrong symbol visibility on shared builds.
- **Study notes:** Standard GStreamer prelude pattern.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/rtp/rtp.h`
- **Purpose:** Umbrella include for the RTP library public surface.
- **Important symbols/config:** Aggregates defs, RTP/RTCP buffer APIs, payload tables, header extension APIs, base payload/depayload classes, meta, generated enum types.
- **Dependencies:** All RTP public headers and generated `gstrtp-enumtypes.h`.
- **Integration role:** Single include point for consumers (`#include <gst/rtp/rtp.h>`).
- **Risks:** Include-order or generated-header availability issues can surface during partial builds.
- **Study notes:** Good starting point when tracing public API boundaries versus internal implementation files.

