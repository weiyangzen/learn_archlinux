# Research: sources/multimedia/pipewire/src/modules/module-avb/aecp-vendor-unique-milan-v12-cmds-resps/cmd-get-milan-info.h

Source group: `group-025630-20c2870ccab6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/pipewire/src/modules/module-avb/aecp-vendor-unique-milan-v12-cmds-resps/cmd-get-milan-info.c`

**Purpose**
Implements Milan v1.2 AECP Vendor Unique command handling for `GET_MILAN_INFO`, constructing and sending a compliant response payload.

**Important symbols / configuration**
- `struct avb_packet_aecp_mvu_get_milan_info_rsp` (packed):
  - `protocol_version`
  - `features_flags`
  - `certification_version`
- Constants:
  - `MILAN_MVU_PROTOCOL_VERSION = 0x00000001u` (fixed per comment/spec reference)
  - `MILAN_MVU_FEATURES_FLAGS = 0x00000000u` (redundancy bit not implemented)
  - `MILAN_MVU_CERTIFICATION_VERSION = 0x00000000u` (intentionally zeroed due to certification caveat)
- Function:
  - `handle_cmd_mvu_get_milan_info_milan_v12(struct aecp *aecp, int64_t now, const void *m, int len)`

**Dependencies**
- Network/byte order: `arpa/inet.h` (`htonl`)
- PipeWire/SPA: `pipewire/pipewire.h`, `spa/utils/defs.h` (`SPA_PTROFF`)
- Local AVB/AECP stack: `aecp.h`, `aecp-vendor-unique-milan-v12.h`, `internal.h`
- Shared helpers include: `cmd-resp-helpers.h` (not directly used in this function’s body)

**Integration role**
- Fits into the Milan v1.2 vendor-unique command dispatch path.
- Reuses inbound frame (`memcpy(buf, m, len)`), mutates it into response:
  - sets AECP message type to vendor unique response
  - sets AECP status success
  - clears VU command `r` bit (`command_type` high bit masking)
  - writes command payload fields in network byte order
- Computes AECP/CDL length per spec note and enforces minimum Ethernet frame size (60 bytes).
- Sends via `avb_server_send_packet(server, h_reply->src, AVB_TSN_ETH, buf, wire)`.

**Risks / edge cases**
- No explicit validation that incoming `len` is large enough for all header accesses before pointer arithmetic; relies on caller/path correctness.
- `memcpy(buf, m, len)` trusts `len` for source readability.
- Certification version hardcoded to `0`, which is safe from compliance-claim perspective but may limit interoperability expectations if peers assume certified encoding.
- Fixed buffer `2048`; guarded by `wire` check, but logic assumes command sizes remain within bound.

**Study notes**
- Pattern is “transform incoming packet into response in-place clone,” common in low-level protocol handlers.
- CDL length calculation excludes AVTPDU common header bytes; comment anchors exact spec intent.
- Clear separation between protocol constants (spec-driven) and runtime transport mechanics (padding, send path).

---

### FILE: `sources/multimedia/pipewire/src/modules/module-avb/aecp-vendor-unique-milan-v12-cmds-resps/cmd-get-milan-info.h`

**Purpose**
Declares the handler interface for Milan v1.2 `GET_MILAN_INFO` command response logic.

**Important symbols / configuration**
- Include guard: `__AVB_AECP_MVU_CMD_GET_MILAN_INFO_H__`
- API:
  - `int handle_cmd_mvu_get_milan_info_milan_v12(struct aecp *aecp, int64_t now, const void *m, int len);`

**Dependencies**
- Includes `../aecp-vendor-unique-milan-v12.h` for `struct aecp` context/types expected by implementation contract.

**Integration role**
- Public entry point for command-dispatch code in this module family.
- Keeps per-command implementation decoupled from dispatcher by exposing one focused handler signature.

**Risks / edge cases**
- Minimal header; risk surface mostly in consistency:
  - Signature must stay aligned with dispatcher callback expectations.
  - Include path coupling to module-local hierarchy.

**Study notes**
- Naming scheme (`handle_cmd_mvu_*_milan_v12`) suggests version-scoped command handlers, enabling future spec-version branching.

---

### FILE: `sources/multimedia/pipewire/src/modules/module-avb/aecp-vendor-unique-milan-v12-cmds-resps/cmd-resp-helpers.h`

**Purpose**
Provides inline helper routines for standardized AECP Milan Vendor Unique reply generation (status-only replies and convenience wrappers).

**Important symbols / configuration**
- Core helper:
  - `reply_mvu_status(struct aecp *aecp, int status, const void *m, int len)`
- Convenience wrappers:
  - `reply_mvu_not_implemented(...)`
  - `direct_reply_mvu_not_implemented(..., int64_t now, ...)` (adapts callback signatures that include `now`)
  - `reply_mvu_success(...)`
- Protocol behavior encoded:
  - force AECP message type to `VENDOR_UNIQUE_RESPONSE`
  - set AECP status
  - clear vendor-unique `r` bit in `command_type` when header space permits
  - enforce min Ethernet frame length 60

**Dependencies**
- C runtime: `errno.h`, `stdint.h`, `string.h`
- PipeWire logging: `pipewire/log.h` (`pw_log_warn`)
- SPA pointer helpers: `spa/utils/defs.h`
- Local AVB/AECP/server definitions: `aecp.h`, `aecp-vendor-unique-milan-v12.h`, `internal.h`

**Integration role**
- Centralizes repeated response mechanics to reduce duplicated packet mutation logic across many command handlers.
- Supports both direct command handlers and adapter-style callbacks (`direct_reply_*`).

**Risks / edge cases**
- Validates `len < 0` and `wire` size against local buffer, but still assumes source buffer `m` is valid for `len` bytes.
- Uses stack buffer `uint8_t buf[2048]`; safe under current guard but tied to expected frame size ceilings.
- Inline-in-header design can increase compile coupling and duplicate codegen across translation units.

**Study notes**
- Good example of protocol hygiene enforcement in one place (message type/status/bit clearing).
- `if ((size_t)wire >= sizeof(*h) + sizeof(*vu_reply))` guard is a defensive check before touching VU fields; this is stronger than many handlers that assume full-size packets.

