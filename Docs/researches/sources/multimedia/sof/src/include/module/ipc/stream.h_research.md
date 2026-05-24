# Research: sources/multimedia/sof/src/include/module/ipc/stream.h

Source group: `group-025862-49e975b614bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/include/module/ipc/stream.h`

### Purpose
Defines shared IPC-level stream format constants for SOF modules, specifically:
- Max supported channel count constant.
- Enum values for PCM/audio frame sample formats used across module boundaries.

### Important Symbols / Configuration
- `SOF_IPC_MAX_CHANNELS = 8`
  - Compile-time cap for channel-related IPC structures/logic that include this header.
- `enum sof_ipc_frame`
  - Encodes frame/sample formats:
  - `SOF_IPC_FRAME_S16_LE`, `SOF_IPC_FRAME_S24_4LE`, `SOF_IPC_FRAME_S32_LE`, `SOF_IPC_FRAME_FLOAT`
  - Additional formats: `S24_3LE`, `S24_4LE_MSB`, `U8`, `S16_4LE` (16-bit data in 32-bit container), `A_LAW`, `MU_LAW`
  - Sentinel: `SOF_IPC_FRAME_INVALID` (explicitly “keep last”)

### Dependencies
- Self-contained header (no includes).
- Relies on consumers preserving enum numeric stability when serialized or interpreted via IPC.

### Integration Role
- Acts as a contract type definition for stream format negotiation/description between firmware components (and potentially host-facing IPC translation layers).
- Centralizes format IDs so modules can match data layout/packing expectations consistently.

### Risks / Caveats
- Enum ordering is ABI-sensitive if values are exchanged over IPC; inserting/reordering existing entries can break compatibility.
- `SOF_IPC_MAX_CHANNELS` hard-cap (8) may constrain future multichannel use unless all dependent IPC structs/code are updated coherently.
- Multiple 24-bit/packed/containerized variants (`S24_3LE`, `S24_4LE`, `S24_4LE_MSB`) are easy to mishandle in conversion code.

### Study Notes
- Verify where `enum sof_ipc_frame` is serialized/deserialized and whether versioning guards exist.
- Trace all uses of `SOF_IPC_MAX_CHANNELS` to identify fixed-size arrays or validation paths.
- Check mapping tables between this enum and ALSA/kernel/user-space format identifiers to confirm one-to-one coverage and error handling for `INVALID`.

