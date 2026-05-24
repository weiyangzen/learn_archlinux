# Research: sources/multimedia/sof/src/include/kernel/ext_manifest.h

Source group: `group-025858-368dd24bb430`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/include/kernel/abi.h`

- **Purpose**: Defines SOF ABI semantic versioning constants and packing/unpacking helpers used to encode ABI version into a 32-bit value.
- **Important symbols/config**:  
  `SOF_ABI_MAJOR=3`, `SOF_ABI_MINOR=29`, `SOF_ABI_PATCH=1`; bit layout macros (`*_SHIFT`, `*_MASK`); `SOF_ABI_VER()` builder; extractors `SOF_ABI_VERSION_MAJOR/MINOR/PATCH`; compatibility gate `SOF_ABI_VERSION_INCOMPATIBLE()` (major-only check); magic constants `SOF_ABI_MAGIC` (`"SOF\0"`) and `SOF_IPC4_ABI_MAGIC` (`"SOF4"`).
- **Dependencies**: Self-contained header (no includes); consumers must provide integer types and use these macros consistently.
- **Integration role**: Core contract for firmware/host/user-space ABI checks; reused by IPC-facing and metadata structures to validate blob compatibility.
- **Risks**: Major-only incompatibility check can hide minor/patch behavior changes if callers assume stricter gating; incorrect bit-field usage would silently misreport version.
- **Study notes**: Track where `SOF_ABI_VERSION` is embedded in IPC headers/blobs to understand negotiation paths.

### FILE: `sources/multimedia/sof/src/include/kernel/ext_manifest.h`

- **Purpose**: Declares the extended firmware manifest format (header + typed elements) read by host before firmware startup.
- **Important symbols/config**:  
  `EXT_MAN_MAGIC_NUMBER` (`'XMan'`), `EXT_MAN_VERSION` (`1.0.0` packed), `EXT_MAN_ALIGN=16`; `EXT_MAN_VERSION_INCOMPATIBLE()` compares major bits only; core structs `ext_man_header`, `ext_man_elem_header`; element type enum `ext_man_elem_type`; config token enum `config_elem_type`; payload structs for FW version/window/compiler/probe/debug-ABI/config data.
- **Dependencies**: Includes `ipc/info.h`, `sof/compiler_attributes.h`, `stdint.h`; depends on IPC extension IDs (`SOF_IPC_EXT_*`) and IPC payload structs (`sof_ipc_*`); uses `GENMASK` macro (must be defined via included headers/toolchain context).
- **Integration role**: Shared ABI surface across SOF firmware, Linux kernel copy, and rimage tooling; enables forward-compatible manifest parsing by size-skipping unknown elements.
- **Risks**: Header comments explicitly note deletions break backward compatibility; unsafely changing packed struct layout or enum IDs can desync firmware/kernel/rimage; manifest is not signed, so integrity trust model is limited.
- **Study notes**: Verify producer/consumer code honors `elem_size` skipping and `header_size` extension behavior; check alignment/padding handling against `EXT_MAN_ALIGN`.

### FILE: `sources/multimedia/sof/src/include/kernel/header.h`

- **Purpose**: Defines `struct sof_abi_hdr`, the common non-IPC ABI data header for runtime blobs/parameters.
- **Important symbols/config**:  
  Fields: `magic`, `type`, `size`, `abi`, `reserved[4]`, flexible `data[]`; comments distinguish IPC3 (`type` as component type) vs IPC4 (`type` as `param_id`), and separate ABI namespaces by magic.
- **Dependencies**: Includes `stdint.h`; relies on magic/version definitions from ABI domain (`SOF_ABI_MAGIC`/`SOF_IPC4_ABI_MAGIC`) in callers.
- **Integration role**: Boundary structure between user space, OS kernel transport, and firmware validation/parsing of control blobs.
- **Risks**: `size` excludes header; mismatch handling bugs can cause truncation/overread; packed flexible-array struct requires careful alignment and bounds checks.
- **Study notes**: Audit all serializers/deserializers for strict `magic`, `abi`, and `size` validation before payload access.

### FILE: `sources/multimedia/sof/src/include/kernel/mailbox.h`

- **Purpose**: Provides mailbox/SRAM register offsets for firmware status exposure, with separate IPC4 and non-IPC4 layouts.
- **Important symbols/config**:  
  `CONFIG_IPC_MAJOR_4` switch; IPC4 path uses `offsetof(struct ipc4_fw_registers, ...)` for registers like `FSR`, `LEC`, `ABI_VER`, pipeline/peak-vol/LLP slots, and `SRAM_REG_FW_END`; IPC3-style path uses fixed numeric offsets for ROM/FW status, trace pointers, IPC counters, per-core trace bases, and `SRAM_REG_FW_END`.
- **Dependencies**: IPC4 mode includes `<ipc4/fw_reg.h>` and requires `struct ipc4_fw_registers`; needs `offsetof` availability from compilation context.
- **Integration role**: Canonical mapping used by firmware and host/diagnostic readers to locate live status fields in shared SRAM window 0.
- **Risks**: Any struct layout drift in `ipc4_fw_registers` changes offsets; hardcoded non-IPC4 offsets must match platform memory map exactly; typo-prone register naming differences across branches.
- **Study notes**: Cross-check with platform SRAM window definitions and host drivers that consume these offsets.

### FILE: `sources/multimedia/sof/src/include/kernel/tokens.h`

- **Purpose**: Central registry of topology token IDs and kcontrol IDs; comments emphasize strict alignment with topology configuration values.
- **Important symbols/config**:  
  Kcontrol IDs (`SOF_TPLG_KCTL_*`); large token ID space grouped by subsystem (buffer, DAI, scheduler, volume/gain, SRC/ASRC, PCM, generic components, SSP, DMIC/PDM, tone, process/effect, i.MX SAI/ESAI, stream power compatibility, mute LED, ALH, HDA, Mediatek AFE, mixer, CAVS audio formats). Includes retired-token notes and intentional numbering gaps.
- **Dependencies**: No includes; this header is a shared numeric contract with topology generator/configuration and firmware parsers.
- **Integration role**: Decouples textual topology definitions from firmware parsing logic via stable integer IDs.
- **Risks**: ID collisions or renumbering break backward compatibility; retired tokens accidentally reused would corrupt parsing semantics; gaps must stay reserved if consumers rely on future expansion.
- **Study notes**: For any parser/component work, map token ranges to their specific decode paths and verify unsupported tokens fail safely.

