# Research: sources/multimedia/sof/tools/rimage/src/include/rimage/sof/kernel/ext_manifest.h

Source group: `group-026163-07c4767fefbc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/tools/rimage/src/include/rimage/sof/kernel/ext_manifest.h`

### Purpose
Defines the binary layout and versioning helpers for SOF “extended manifest” metadata (`ext_man`) embedded in firmware artifacts. This metadata is intended for host-side parsing before DSP firmware startup and is explicitly unsigned.

### Important symbols / configuration
- `EXT_MAN_MAGIC_NUMBER` (`0x6e614d58`, ASCII `XMan`): top-level identifier for ext manifest detection.
- `EXT_MAN_BUILD_VERSION(MAJOR, MINOR, PATH)`: packs version into `u32` (`MMmmmppp` bit layout via shifts 24/12/0).
- `EXT_MAN_VERSION_INCOMPATIBLE(host_ver, cli_ver)`: major-version compatibility gate (uses high 8 bits).
- `EXT_MAN_VERSION`: current header version (`1.0.0` packed).
- `EXT_MAN_ALIGN` (`16`): required alignment for ext-man elements.
- `struct ext_man_header` (packed):
  - `magic`, `full_size`, `header_size`, `header_version`.
  - `header_size` is the forward-compat mechanism for extending header fields.
- `struct ext_man_elem_header` (packed):
  - `type`, `elem_size`.
  - Enables skipping unknown element types by size.

### Dependencies
- Direct: `<stdint.h>`.
- Implicit: `GENMASK(31, 24)` must be available where `EXT_MAN_VERSION_INCOMPATIBLE` is used (not defined in this header).
- Compiler attribute usage: `__packed` fallback macro maps to `__attribute__((packed))`.

### Integration role
Acts as the contract between firmware build-time metadata emitters (placing element structs in `fw_metadata` section) and host/kernel parsers that walk element records and selectively decode known types.

### Risks / gotchas
- Backward compatibility is fragile if fields are removed/reordered in `ext_man_header`.
- Unsigned metadata means integrity/authenticity is not guaranteed by firmware signature path.
- If `elem_size` or `full_size` are malformed, parsers can mis-walk buffer boundaries.
- `GENMASK` dependency can break compilation if include order is wrong in consumers.

### Study notes
- Focus on binary parsing flow: validate `magic`/sizes/version first, then iterate element headers with bounds checks and 16-byte alignment handling.
- Track where element `type` IDs are defined/consumed; this file only defines generic element header, not concrete element payloads.


## FILE: `sources/multimedia/sof/tools/rimage/src/include/rimage/sof/kernel/fw.h`

### Purpose
Defines the core SOF firmware container format (`Reef` signature), including file header, module headers, and block headers used to describe how firmware data is laid out and loaded into DSP/host memory regions.

### Important symbols / configuration
- File identity/version:
  - `SND_SOF_FW_SIG` = `"Reef"`, `SND_SOF_FW_SIG_SIZE` = `4`.
  - `SND_SOF_FW_ABI` = `1`.
- `enum snd_sof_fw_blk_type`:
  - Load targets like `IRAM`, `DRAM`, `SRAM`, `ROM`, `IMR`, `HPSRAM`, `LPSRAM`.
  - Reserved slots (`RSRVD*`) indicate extensibility policy for new block types.
- `struct snd_sof_blk_hdr` (packed):
  - `type`, `size` (payload bytes excluding header), `offset` (from memory base).
- `enum snd_sof_fw_mod_type`:
  - `SOF_FW_BASE` and `SOF_FW_MODULE`.
- `struct snd_sof_mod_hdr` (packed):
  - `type`, `size` (excluding header), `num_blocks`.
- `struct snd_sof_fw_header` (packed):
  - `sig[4]`, `file_size` (excluding header), `num_modules`, `abi`.

### Dependencies
- Direct: `<stdint.h>`.
- ABI relies on consistent enum size/layout across producer/consumer toolchains (structs are packed but enums remain C enum type).

### Integration role
Provides the low-level serialization contract shared by image-building tools (e.g., `rimage`) and runtime loaders/parsers that validate firmware, enumerate modules, and copy blocks into target memory regions.

### Risks / gotchas
- Enum representation in packed structs can be compiler/ABI-sensitive; safer fixed-width integer fields are not used here.
- `size` fields are “minus this header”; parser mistakes around inclusive vs exclusive lengths can corrupt iteration.
- Signature is short (4 bytes), so parsers must also validate size/ABI/module counts robustly.
- Reserved block IDs require coordinated updates across producers and consumers to avoid unknown-type handling failures.

### Study notes
- When tracing load logic, map parse order: file header → module headers → block headers → payload copies.
- Verify all bounds checks are against full blob length using `file_size` plus header size; this prevents overread on malformed images.

