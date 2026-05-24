# Research: sources/multimedia/sof/src/include/ipc3/header.h

Source group: `group-025856-c969729f9207`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/include/ipc3/header.h`

**Purpose**
Defines the minimal IPC3 command header ABI surface used as a base envelope for IPC messages, while preserving Intel middleware ABI compatibility.

**Important symbols / configuration**
- `#define ipc_from_hdr(x) ((struct sof_ipc_cmd_hdr *)x)`
  - Convenience cast macro from raw pointer to IPC command header type.
- `struct ipc_cmd_hdr { uint32_t dat[2]; };`
  - 64-bit raw header payload (`2 x u32`) for IPC3 messages.
- File-level contract notes:
  - ABI is copied from existing Intel/IOT middleware interfaces.
  - Explicit warning that ABI uses non-portable constructs (bitfields in broader ABI family).

**Dependencies**
- `<stdint.h>` for fixed-width integer types.
- Implicit dependency on `struct sof_ipc_cmd_hdr` definition elsewhere (macro references it, but this file defines `struct ipc_cmd_hdr`).

**Integration role**
Acts as foundational header plumbing for IPC3 message structs in other headers (for example probe/control payload structs embedding command headers).

**Risks**
- Potential naming mismatch/confusion: `ipc_from_hdr` casts to `sof_ipc_cmd_hdr`, while this file declares `ipc_cmd_hdr`.
- ABI fragility: layout is contract-critical; any packing/alignment/name drift across host/firmware breaks interoperability.
- Portability warning is easy to ignore; consumers may incorrectly assume compiler-agnostic behavior.

**Study notes**
- Trace where `sof_ipc_cmd_hdr` is actually declared and whether it aliases/wraps `ipc_cmd_hdr`.
- Verify include-path layering (`ipc` vs `ipc3`) to understand how this header is selected in builds.
- Confirm host-side parsing of `dat[2]` bit layout in paired IPC definitions.

---

### `sources/multimedia/sof/src/include/ipc3/probe.h`

**Purpose**
Declares IPC3 ABI payload structs for probe feature control: DMA registration/removal, probe point add/remove, and probe info queries (extraction/injection/logging/tracing flows).

**Important symbols / configuration**
- Buffer/purpose constants:
  - `PROBE_LOGGING_BUFFER_ID`
  - `PROBE_PURPOSE_EXTRACTION`, `...INJECTION`, `...LOGGING`, `...TRACING`
- Core data types:
  - `struct probe_dma { stream_tag, dma_buffer_size }`
  - `probe_point_id_t { full_id }`
  - `struct probe_point { buffer_id, purpose, stream_tag }`
- IPC payload structs (all packed/aligned):
  - `sof_ipc_probe_dma_add_params`
  - `sof_ipc_probe_info_params` (reply + tagged union of DMA/probe-point arrays)
  - `sof_ipc_probe_dma_remove_params`
  - `sof_ipc_probe_point_add_params`
  - `sof_ipc_probe_point_remove_params`
- Uses flexible/zero-length trailing arrays to encode variable-length payloads.

**Dependencies**
- `<ipc/header.h>` for IPC command/reply headers (`sof_ipc_cmd_hdr`, `sof_ipc_reply`).
- `<rtos/bit.h>` (not directly used in shown snippet; likely for related bit helpers elsewhere or historical include).
- `<stdint.h>`.

**Integration role**
Defines host<->firmware wire-format contracts for runtime probe management. Higher-level IPC command IDs (not in this file) select these payloads, and probe infrastructure consumes them to route captured/injected data via DMA stream tags.

**Risks**
- Packed ABI structs are sensitive to compiler/arch differences; strict layout compatibility is mandatory.
- Zero-length arrays and flexible arrays require careful size calculation and bounds validation at runtime.
- `purpose` and `stream_tag` semantics differ by mode (e.g., extraction ignores received `stream_tag`), which can cause misuse if caller logic is simplistic.
- `probe_info` union requires out-of-band command context to interpret element type correctly.

**Study notes**
- Map each struct to its IPC command enum values and handlers (`SOF_IPC_PROBE_*`) in implementation files.
- Verify how `full_id` is encoded/decoded and whether bit partitions are documented elsewhere.
- Check parser-side validation for `num_elems`, payload length, and integer overflow before iterating arrays.
- Confirm why `<rtos/bit.h>` is included and whether it is still required.

