# Research: sources/graphics/mesa/src/nouveau/drm/nvif/ioctl.h

Source group: `group-021665-857d2ad8ffa6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/nouveau/drm/nvif/cl0080.h`

**Purpose**
Defines NVIF class `0x80` (`NV_DEVICE`) wire-level payloads for device object creation/query, including device identity, hardware/platform metadata, and timestamp retrieval.

**Important symbols / configuration**
- `struct nv_device_v0`: creation/open payload with `device` selector (`~0` means client default device).
- Query selectors:
  - `NV_DEVICE_V0_INFO` (`0x00`)
  - `NV_DEVICE_V0_TIME` (`0x01`)
- `struct nv_device_info_v0`:
  - `platform` enum (`IGP/PCI/AGP/PCIE/SOC`)
  - `chipset`, `revision` (commented as from `NV_PMC_BOOT_0`)
  - `family` enum (`TNT` through `MAXWELL`)
  - memory sizing fields: `ram_size`, `ram_user`
  - string identifiers: `chip[16]`, `name[64]`
- `struct nv_device_time_v0`: returns `time` (64-bit).

**Dependencies**
- Linux fixed-width types (`__u8`, `__u16`, `__u64`).
- Tied to class ID mapping in `class.h` (`NV_DEVICE`).
- Implied dependency on method/ioctl transport definitions in `ioctl.h`.

**Integration role**
Acts as the per-class ABI contract used when user/kernel NVIF code instantiates or interrogates the device object. It is foundational metadata consumed before higher-level engine/channel setup.

**Risks**
- ABI fragility: field order/packing/version must remain stable.
- String buffers are fixed-size; consumers must handle truncation/no implicit terminator guarantees.
- `family` enum is capped at `MAXWELL` in this header snapshot; newer families would require versioned extension.

**Study notes**
- Track this as a versioned UAPI-style structure set (`*_v0`).
- Cross-read with call sites that issue `NV_DEVICE_V0_INFO` and `NV_DEVICE_V0_TIME` to see practical usage and fallback behavior.

---

## `sources/graphics/mesa/src/nouveau/drm/nvif/class.h`

**Purpose**
Central class-number registry for NVIF/Nouveau: maps symbolic object/engine/channel names to numeric class IDs used for object creation/method dispatch.

**Important symbols / configuration**
- Two class-number domains:
  - **NVIF-internal synthetic classes** (negative IDs): `NVIF_CLASS_CONTROL`, `PERFMON`, software classes, etc.
  - **NVIDIA-assigned IDs** (non-negative hex): e.g. `NV_DEVICE`, DMA classes, display/channel classes, compute/copy/video engines.
- Architecture-specific variants are explicit (`FERMI_*`, `KEPLER_*`, `MAXWELL_*`, etc.).
- Comments annotate corresponding class payload headers (e.g. `/* cl0080.h */`).

**Dependencies**
- Referenced by object-create paths (`nvif_ioctl_new_v0.oclass` in `ioctl.h`).
- Header comments indicate dependent per-class interface headers (`clxxxx.h`) for class-specific method/data layouts.

**Integration role**
Provides the lookup table for negotiated/selected object classes during NVIF object lifecycle (enumerate supported classes, then create correct class). It is the glue between generic ioctl framing and concrete engine ABIs.

**Risks**
- Misusing wrong class for chipset generation can lead to object creation failure or undefined behavior.
- Negative internal IDs must never collide with real hardware class handling assumptions.
- Static mapping can drift if newer classes are added elsewhere but not synchronized here.

**Study notes**
- Read alongside class-enumeration ioctl (`SCLASS`) usage to understand runtime compatibility logic.
- Group mentally by subsystem: channel, display, media decode, copy, compute; this improves traceability in call paths.

---

## `sources/graphics/mesa/src/nouveau/drm/nvif/ioctl.h`

**Purpose**
Defines the top-level NVIF ioctl message ABI and all typed sub-payloads for object lifecycle, MMIO read/write, mapping, notifications, and method invocation.

**Important symbols / configuration**
- `NVIF_VERSION_LATEST = 0`: sentinel for latest protocol version.
- `struct nvif_ioctl_v0`: common envelope:
  - `type` opcodes (`NOP`, `SCLASS`, `NEW`, `DEL`, `MTHD`, `RD`, `WR`, `MAP`, `UNMAP`, `NTFY_*`)
  - ownership/routing controls (`OWNER_NVIF/ANY`, `ROUTE_NVIF/HIDDEN`)
  - `token`, `object`, trailing `data[]`.
- Key sub-requests:
  - `nvif_ioctl_sclass_v0`: returns supported classes + version ranges.
  - `nvif_ioctl_new_v0`: create object (`handle`, `oclass`, class-specific `data[]`).
  - `nvif_ioctl_mthd_v0`: class method calls with method-specific payload.
  - `nvif_ioctl_rd_v0` / `wr_v0`: sized register/memory access with `addr`.
  - `map_v0` / `unmap`: mapping lifecycle.
  - `ntfy_new/get/put/del`: event/notification queue management.

**Dependencies**
- Linux integer types (`__u8`, `__u32`, `__u64`, `__s32`).
- Class IDs from `class.h` (`NEW`, `MTHD` payload semantics).
- Event payload contracts from `event.h` (per comments).

**Integration role**
This is the transport contract between userspace NVIF client and kernel-side Nouveau: all higher-level object and engine interactions are serialized through this envelope + typed payload family.

**Risks**
- Variable-length `data[]` fields require strict length validation and version checks.
- `size` in `RD/WR` must be constrained (alignment/allowed widths) by both caller and receiver.
- Routing/ownership fields can affect visibility/security boundaries if misapplied.
- Empty structs (`del`, `unmap`) still rely on envelope correctness; easy to mishandle in generic marshalling code.

**Study notes**
- Model this as: `envelope(type, object, token) + type-specific body`.
- Follow one end-to-end flow (`SCLASS -> NEW -> MTHD -> DEL`) in code to internalize lifecycle and error handling.


