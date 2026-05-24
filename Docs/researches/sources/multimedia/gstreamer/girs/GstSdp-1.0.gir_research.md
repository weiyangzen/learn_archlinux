# Research: sources/multimedia/gstreamer/girs/GstSdp-1.0.gir

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/multimedia/gstreamer/girs/GstSdp-1.0.gir`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/multimedia/gstreamer/girs/GstSdp-1.0.gir/chunk-1b02f553de13-00001-of-00002_research.md` |
| 2 | 262144-300603 | `Docs/researches/chunks/sources/multimedia/gstreamer/girs/GstSdp-1.0.gir/chunk-1b02f553de13-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-1b02f553de13-00001-of-00002`

### `sources/multimedia/gstreamer/girs/GstSdp-1.0.gir` (CHUNK `chunk-1b02f553de13-00001-of-00002`)

**Purpose**
- Auto-generated GObject Introspection Repository (GIR) metadata for `GstSdp` namespace (`libgstsdp-1.0.so.0`), exposing C APIs to language bindings.
- This chunk covers two major domains:
1. MIKEY key-management model/types and message/payload APIs (for SRTP key exchange).
2. SDP message/media data model and builder/parser APIs.

**Important symbols / configuration**
- Namespace/package wiring:
  - `<include name="Gst" version="1.0"/>`
  - `<package name="gstreamer-sdp-1.0"/>`
  - C header: `gst/sdp/sdp.h`
- MIKEY core types:
  - `MIKEYMessage`, `MIKEYPayload` plus specialized payload records (`KEMAC`, `PKE`, `RAND`, `SP`, `T`, `KeyData`).
  - Enums for protocol behavior: `MIKEYType`, `MIKEYPayloadType`, `MIKEYEncAlg`, `MIKEYMacAlg`, `MIKEYPRFFunc`, `MIKEYSecProto`, `MIKEYSecSRTP`, `MIKEYKVType`, `MIKEYCacheType`, `MIKEYTSType`.
  - Constant: `MIKEY_VERSION = 1`.
- SDP core types:
  - `SDPMessage`, `SDPMedia`, `SDPConnection`, `SDPBandwidth`, `SDPAttribute`, `SDPKey` (and references to `SDPOrigin/SDPTime/SDPZone`).
  - Rich CRUD/index APIs: add/insert/remove/replace/get/len/copy/as_text/free/uninit.
- Caps/SDP/MIKEY bridge methods:
  - `gst_sdp_media_get_caps_from_media`, `gst_sdp_media_set_media_from_caps`, `gst_sdp_media_add_media_from_structure`.
  - `attributes_to_caps` at media/message levels.
  - `parse_keymgmt` on media/message returns `GstMIKEYMessage`.
  - `MIKEYMessage` `new_from_caps`, `to_caps`, `base64_encode`, `to_bytes/new_from_bytes`.

**Dependencies**
- GStreamer core (`GstMiniObject`, `GstCaps`, `GstStructure`).
- GLib/GObject types (`GArray`, `GBytes`, `gchar*`, `guint*`, transfer annotations, nullable/allow-none semantics).
- Underlying C implementations in `gstmikey.{h,c}` and `gstsdpmessage.{h,c}`.

**Integration role**
- Defines ABI-visible introspection contract used by bindings (Python/JS/Rust via GI) for SDP signaling and MIKEY SRTP key-management interoperability.
- Acts as translation layer between RTP capability negotiation (`GstCaps`) and standards-oriented wire formats (SDP text and MIKEY payload structures).
- Supports both parsing inbound signaling (`new_from_data`, `parse_keymgmt`) and authoring outbound signaling (`set_*`, `add_*`, `as_text`, `to_bytes`).

**Risks / sharp edges**
- Ownership/lifetime complexity:
  - Extensive `transfer-ownership` differences (full/none), plus stack-vs-heap lifecycle pairs (`init/uninit` vs `new/free`).
- Index-based mutation APIs are error-prone (out-of-range or stale indices after removals).
- Cryptographic policy pitfalls:
  - Presence of weak/legacy options (`ENC_NULL`, `MAC_NULL`, HMAC-SHA1, cache semantics) can enable insecure configs if not constrained.
- Version-gated APIs (`Since: 1.8`, `1.8.1`, `1.16`, `1.24`, `1.28`) may break consumers on older runtime stacks.
- File is generated; direct edits are non-authoritative and will be overwritten.

**Study notes**
- Treat this GIR as interface metadata, not behavior source; validate edge behavior in referenced C files.
- For safe usage patterns, map each API call to ownership rules first, then protocol rules (MIKEY payload ordering, SDP attribute mapping).
- This chunk ends mid-symbol (`function name="as_uri" c:ide...`), so full `SDPMessage` surface and trailing declarations require chunk 2 for complete coverage.

### Chunk 2: `chunk-1b02f553de13-00002-of-00002`

### CHUNK Notes: `sources/multimedia/gstreamer/girs/GstSdp-1.0.gir` (bytes `262144-300603`)

**Purpose**
- This chunk captures the SDP/MIKEY part of GStreamer GIR metadata, defining introspection-visible API for SDP message/media/time/zone handling and some legacy-to-method migration mappings.
- It describes how bindings should call constructors, parsers, URI conversion, and helper utilities for SDP in `gst-plugins-base`.

**Important Symbols / Configuration**
- Core result enum: `GstSDPResult` with `GST_SDP_OK` and `GST_SDP_EINVAL` as common success/error contract.
- Message lifecycle and parsing: `gst_sdp_message_init/new/new_from_text/parse_buffer/parse_uri/as_uri`.
- Struct records:
  - `GstSDPOrigin` (`username`, `sess_id`, `sess_version`, `nettype`, `addrtype`, `addr`).
  - `GstSDPTime` (`start`, `stop`, `repeat`) plus `clear`/`set`.
  - `GstSDPZone` (`time`, `typed_time`) plus `clear`/`set`.
- Bandwidth constants exposed for SDP `b=` fields: `AS`, `CT`, `RR`, `RS`, `TIAS`, `X-` prefix.
- Utility functions: `gst_sdp_address_is_multicast`, `gst_sdp_make_keymgmt`.
- Caps/structure mapping APIs for media attributes:
  - `gst_sdp_media_set_media_from_caps`
  - `gst_sdp_media_add_media_from_structure`
  - Documented mappings include `rtpmap`, `framesize`, `fmtp`, `rtcp-fb`, `extmap`.
- Many free functions are duplicated with `moved-to="Type.method"` metadata, signaling modern method-style binding targets (`SDPMessage.*`, `SDPMedia.*`).

**Dependencies**
- GLib/GObject/GIR types: `gchar*`, `guint8`, `gboolean`, `GArray`.
- GStreamer core types: `GstStructure`, `GstCaps`.
- Backend source linkage points to `gst-libs/gst/sdp/gstsdpmessage.[ch]`, `gstsdp.h`, `gstmikey.c`.

**Integration Role**
- Serves as the language-binding contract layer for SDP operations used by RTP/RTSP/WebRTC pipelines.
- Bridges raw SDP text/URI/buffer inputs into typed structures and maps media caps into SDP attributes for signaling negotiation.
- Migration metadata (`moved-to`) helps bindings prefer object-style APIs while keeping compatibility symbols.

**Risks / Gotchas**
- Ownership/alloc semantics vary (`transfer-ownership=full` vs `none`, stack-init vs heap-new); binding mistakes can leak or double-free.
- `new_from_text` doc says “dynamically allocated string” for `const gchar*`; wording may confuse ownership expectations.
- URI parser/formatter relies on URL encoding; malformed encoding or noncanonical URI forms can cause parse failures.
- Caps-to-SDP mapping only uses the first `GstStructure`; multi-structure caps may silently lose detail.
- Presence of both legacy free functions and moved-to methods can cause duplicate API surfacing/confusion in consumers.

**Study Notes**
- Track these APIs by category: lifecycle, parse/serialize, SDP field structs, caps mapping, helpers.
- For binding/runtime debugging, start from `GstSDPResult` handling paths and verify ownership flags in GIR against generated binding code.
- If reviewing compatibility, check whether downstream code calls deprecated free-function names vs method-target names in this GIR.
