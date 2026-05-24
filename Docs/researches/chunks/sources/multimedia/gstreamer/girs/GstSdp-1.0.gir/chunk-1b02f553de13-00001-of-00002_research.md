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
