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
