# Research: sources/graphics/mesa/src/virtio/vtest/vtest_protocol.h

Source group: `group-021815-9e7c91b8ec5a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/virtio/vtest/vtest_protocol.h`

**Purpose**
- Defines the wire-format contract for the virgl/vtest control protocol (command IDs, fixed field indices, payload sizing rules, and related enums/flags).
- Serves as a shared ABI header between vtest client and server; it is not implementation logic, but protocol layout metadata.

**Important symbols and configuration**
- Protocol identity:
  - `VTEST_DEFAULT_SOCKET_NAME` (`/tmp/.virgl_test`)
  - `VTEST_PROTOCOL_VERSION` (`4`)
  - Common header layout: `VTEST_HDR_SIZE`, `VTEST_CMD_LEN`, `VTEST_CMD_ID`, `VTEST_CMD_DATA_START`
- Command namespace:
  - Core resource/transfer commands: `VCMD_RESOURCE_CREATE*`, `VCMD_TRANSFER_*`, `VCMD_SUBMIT_CMD*`
  - Capability/query flow: `VCMD_GET_CAPS`, `VCMD_GET_CAPS2`, `VCMD_GET_PARAM`, `VCMD_GET_CAPSET`
  - Sync/fence flow: legacy sync (`VCMD_SYNC_*`) and DRM syncobj/timeline (`VCMD_DRM_SYNC_*`)
  - FD export/import paths: e.g., `VCMD_RESOURCE_EXPORT_FD`, handle<->fd sync conversions
- Field indexing pattern:
  - Every request shape has `*_SIZE` and per-field numeric offsets (`*_FOO 0`, `1`, …), implying packed 32-bit word arrays.
  - Variable-length helpers use macros (`VCMD_SYNC_WAIT_SIZE(count)`, `VCMD_*_ID(n)`).
- Structured batch submit:
  - `struct vcmd_submit_cmd2_batch` plus matching index macros (`VCMD_SUBMIT_CMD2_BATCH_*`) define multi-batch command submission metadata.
- Versioning comments:
  - Explicit “since protocol version N” markers for compatibility boundaries.

**Dependencies**
- Uses `uint32_t`, so consumers must include `<stdint.h>` (directly or indirectly) before/with this header.
- Protocol semantics assume Linux/DRM syncobj ecosystem for `VCMD_DRM_SYNC_*` and wait/signal flags.
- FD-passing behavior is implied by comments; actual transport must support ancillary FD transfer (typically UNIX domain sockets).

**Integration role**
- Central schema layer for:
  - Client-side packet encoding and response decoding.
  - Server-side dispatcher decoding and validation.
  - Cross-version negotiation (`VCMD_PING_PROTOCOL_VERSION`, `VCMD_PROTOCOL_VERSION`) and feature gating.
- Enables interop across guest/host virtual GPU testing paths by pinning exact command numbers and field positions.

**Risks / sharp edges**
- ABI fragility: changing numeric IDs or offsets breaks compatibility immediately.
- Macro-index arithmetic can cause subtle bugs (off-by-one, wrong count assumptions) in callers.
- Mixed sync models (legacy sync IDs vs DRM syncobj handles/FDs) increase misuse risk.
- Several commands rely on comments for payload ordering/response shape; weak runtime validation can lead to desync.
- `VTEST_DEFAULT_SOCKET_NAME` in `/tmp` can be collision/security-sensitive if deployment hardening is weak.

**Study notes**
- Treat this file as authoritative protocol spec; map each `VCMD_*` to actual encoder/decoder call sites when tracing behavior.
- Focus first on version-gated blocks (v2/v3/v4 additions) to understand fallback logic.
- For debugging packet issues, verify three things first: command ID, declared word length, and field index alignment with `*_SIZE` macros.

