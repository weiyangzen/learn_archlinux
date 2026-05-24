### `sources/multimedia/gstreamer/girs/GstRtp-1.0.gir` (chunk `00002/00002`)

**Purpose**
- This chunk describes the introspection surface for RTP/RTCP support in GStreamer: RTP packet buffer access/mutation, RTP header-extension plugin model, payload/profile metadata, and RTP source meta attachment.
- It is GIR metadata (API contract for bindings), not implementation.

**Important symbols and configuration**
- `RTPBuffer` API (methods + equivalent legacy `rtp_buffer_*` functions): header field getters/setters (`seq`, `ssrc`, `timestamp`, `payload_type`, bits), payload extraction (`get_payload_bytes`, subbuffers), allocation/length math, map/unmap, sequence/timestamp helpers.
- Explicit caveat: `RTPBuffer.pad_to()` doc says it “does not work correctly.”
- `RTPBufferFlags`: retransmission/redundant packet marking; `RTPBufferMapFlags`: `skip_padding` for encrypted-padding cases.
- `RTPHeaderExtension` (since 1.20): abstract class + vfuncs (`get_max_size`, `write`, `read`, caps/attributes bridging, non-RTP caps propagation, direction/id/URI handling).
- `RTPHeaderExtensionDirection` and `RTPHeaderExtensionFlags` (`one_byte` vs `two_byte` RFC5285 header styles).
- `RTPPayload` static PT enum + `RTPPayloadInfo` lookup helpers (`for_pt`, `for_name`), plus `RTPProfile` enum (`AVP`, `SAVP`, `AVPF`, `SAVPF`).
- `RTPSourceMeta`: SSRC/CSRC metadata with max CSRC constant (`15`) and buffer attach/get helpers.
- RTCP helpers included here: buffer validation/map/new, SDES name/type conversion, NTP<->UNIX conversions.
- Many old free functions are marked `moved-to=...` (OO/introspected method form preferred).

**Dependencies**
- Heavy use of `GstBuffer`, `GstCaps`, `GstMeta`, `GstElement`/`GstElementFactory`, `GstMapFlags`, `GBytes`, `GList`, GLib scalar/pointer ownership semantics.
- Protocol references implied in docs: RFC3550/3551, RFC4585/4588, RFC5285, RFC5506, RFC3711/5124.

**Integration role**
- Central API layer used by RTP payloaders/depayloaders, RTP session/control paths, and language bindings.
- Header-extension class is the extension point for SDP/caps-driven RTP extension negotiation and per-packet read/write behavior.

**Risks / footguns**
- Ownership/lifetime traps: many `transfer-ownership=full` outputs and raw pointer returns valid only while buffer refs are held.
- Mutating APIs require writable buffers and strict mapping rules (notably extension-data removal notes READWRITE single-map constraints).
- `skip_padding` can bypass validation; safe only when caller understands encrypted/opaque padding.
- One-byte extension parsing constraints (`0xBEDE`, id 1..14) and fixed-size assumptions are easy to violate.
- API duplication (`moved-to`) can cause mixed-style usage in bindings.

**Study notes**
- For implementation behavior, pair this GIR with `gstrtpbuffer.c/.h`, `gstrtphdrext.c/.h`, `gstrtppayloads.c/.h`, `gstrtpmeta.c/.h`.
- Prioritize verifying:
  1. exact writable/map preconditions,
  2. header-extension caps/SDP round-trip semantics,
  3. binding-safe replacements for non-introspectable/raw-pointer methods.
