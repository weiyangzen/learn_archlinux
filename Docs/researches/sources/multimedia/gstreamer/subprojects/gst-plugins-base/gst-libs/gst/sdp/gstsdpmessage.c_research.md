# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/sdp/gstsdpmessage.c

Source group: `group-024773-d354dfa3e89c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/sdp/gstmikey.c`

- **Purpose**: Implements MIKEY message/payload lifecycle, serialization (`*_to_bytes`), parsing (`*_from_data`), SRTP caps bridge (`new_from_caps` / `to_caps`), and base64 export.
- **Important symbols/config**:
  - Miniobject types: `GstMIKEYPayload`, `GstMIKEYMessage` (`GST_DEFINE_MINI_OBJECT_TYPE`).
  - Core setters for payload families: `*_kemac_set`, `*_sp_set`, `*_key_data_set_*`, `*_rand_set`, `*_t_set`, `*_pke_set`.
  - Wire conversion: `payloads_to_bytes()` / `payloads_from_bytes()` with `ParseState` (`STATE_PSK`, `STATE_PK`, `STATE_KEMAC`, `STATE_OTHER`).
  - SRTP mapping helpers: cipher/auth mapping functions (`enc_alg_from_cipher_name`, etc.).
- **Dependencies**: GLib (`GArray`, `GBytes`, `g_memdup2`, random/time), GStreamer core (`GstMiniObject`, `GstCaps`, `GstBuffer`, endian macros, util scale), SDP/MIKEY enums from `gstmikey.h`.
- **Integration role**:
  - Producer side: builds MIKEY from SRTP caps (`srtp-key`, cipher/auth fields, optional `mki`), typically for SDP `a=key-mgmt`.
  - Consumer side: decodes MIKEY and projects back to caps (sets `srtp-key`, `roc`, cipher/auth, optional `mki`).
  - Used by SDP layer (`gstsdpmessage.c`) for key management attribute parsing/mapping.
- **Risks / correctness notes**:
  - `clen = (p->C << 14) || (p->data_len & 0x3fff);` uses logical `||` instead of bitwise `|` in PKE serialization; likely corrupts encoded length/cache bits.
  - Many payload types are explicitly unsupported in parser (`DH`, `SIGN`, `ID/CERT`, `CHASH`, `V`, `ERR`, `GEN_EXT`) with `GST_FIXME`; interoperability is partial.
  - KEMAC encryption/MAC is stubbed (`FIXME` comments), so cryptographic protection is not implemented here.
  - Parser uses tolerant flow; invalid/short data often just returns `FALSE` without detailed `GError`.
- **Study notes**:
  - Validate round-trip tests for `SP`, `KEMAC+KEY_DATA`, and `RAND`.
  - Add targeted tests for PKE bit packing and KV variants (`SPI` vs `INTERVAL`).
  - Review security expectations: this code often assumes transport security (TLS) instead of MIKEY payload crypto.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/sdp/gstmikey.h`

- **Purpose**: Public MIKEY API and data model for GStreamer SDP library.
- **Important symbols/config**:
  - Message/payload enums: `GstMIKEYType`, `GstMIKEYPayloadType`, `GstMIKEYEncAlg`, `GstMIKEYMacAlg`, `GstMIKEYKVType`, SRTP policy enums.
  - Core structs: `GstMIKEYMessage`, `GstMIKEYPayload` and typed payload structs (`KEMAC`, `PKE`, `T`, `SP`, `RAND`, `KeyData`).
  - API surface: constructors, parse/serialize (`*_from_data`, `*_to_bytes`), caps conversion, payload/message mutation/accessors.
  - Version constant: `GST_MIKEY_VERSION` (1).
- **Dependencies**: `gst/gst.h`, `gst/sdp/sdp-prelude.h`; uses `GstMiniObject` and GLib types.
- **Integration role**:
  - Defines ABI contract consumed by both MIKEY implementation (`gstmikey.c`) and SDP conversion logic (`gstsdpmessage.c`).
  - Provides autoptr cleanup hooks for safer ownership in callers.
- **Risks / caveats**:
  - API is broader than implementation support; several payload types exist in enums but are only partially handled in `.c`.
  - Caller must respect ownership/transfer annotations; misuse can leak or double-unref.
- **Study notes**:
  - Treat this as canonical schema when auditing parser/serializer coverage.
  - Cross-check enum values with RFC 3830 when extending payload support.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/sdp/gstsdp.h`

- **Purpose**: Minimal shared SDP result code definitions.
- **Important symbols/config**:
  - `GstSDPResult` with `GST_SDP_OK` and `GST_SDP_EINVAL`.
- **Dependencies**: None beyond basic C headers included elsewhere.
- **Integration role**: Common return type across SDP message/media APIs in `gstsdpmessage.c` and related headers.
- **Risks / study notes**:
  - Very coarse error model (mostly success vs invalid args) limits diagnostics; deeper parse failures are often not distinguishable.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/sdp/gstsdpmessage.c`

- **Purpose**: Full SDP message/media manipulation layer: allocation/copy/free, text parse/emit, URI form parse/emit, RTP caps↔SDP mapping, and MIKEY/key-mgmt bridging.
- **Important symbols/config**:
  - Macro-generated CRUD API (`DEFINE_*` macros) for repeated field/array patterns.
  - Core parsers/serializers: `gst_sdp_message_parse_buffer`, `gst_sdp_message_as_text`, `gst_sdp_media_as_text`.
  - RTP mapping: `gst_sdp_media_get_caps_from_media`, `_add_media_format_from_structure`, `gst_sdp_media_add_rtcp_fb_attributes_from_media`, H264 profile adjustments.
  - Attribute mappers: extmap/ssrc/rid parsing into caps; generic `a-*` mapping.
  - MIKEY hooks: `gst_sdp_make_keymgmt`, `gst_sdp_message_parse_keymgmt`, `gst_sdp_media_parse_keymgmt`, `*_attributes_to_caps`.
- **Dependencies**: GLib/GIO (`GArray`, strings, `GInetAddress`), GStreamer RTP (`gstrtppayloads.h`), pbutils codec helpers, MIKEY API.
- **Integration role**:
  - Central translator between SDP wire text and internal structured objects.
  - Bridges SDP attributes to runtime negotiation caps for RTP pipelines.
  - Connects secure key negotiation via MIKEY carried in SDP `key-mgmt`.
- **Risks / correctness notes**:
  - `gst_sdp_message_attributes_to_caps()` appears to invert MIKEY conversion success check (`if (gst_mikey_message_to_caps(...)) res = EINVAL;`), unlike media-level function; likely logic bug.
  - Bounds check bug: `gst_sdp_message_remove_media()` allows `idx <= len`; `idx == len` is out-of-range.
  - `DEFINE_ARRAY_GETTER` variants often don’t validate `idx`; API relies on caller discipline.
  - Parser is permissive; `gst_sdp_message_parse_buffer()` returns `GST_SDP_OK` even with unknown lines and limited structural validation.
  - In `gst_sdp_media_as_text()`, `i=` media information line is emitted without CRLF, which can merge with following lines.
- **Study notes**:
  - Add fuzz/property tests around `parse_buffer` and URI encode/decode.
  - Add round-trip tests for extmap/ssrc/rid and H264 profile-level handling.
  - Audit all index checks in remove/get helpers for off-by-one and OOB behavior.

