# Research: sources/multimedia/sof/tools/rimage/src/include/rimage/sof/user/manifest.h

Source group: `group-026164-19397f47f047`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/tools/rimage/src/include/rimage/sof/user/manifest.h`

**Purpose**
Defines on-disk/on-image firmware manifest layout and constants for SOF `rimage` tooling and ROM-facing metadata. It is a schema header for constructing/parsing firmware/module manifests, including versioned extended metadata (v1.8, v2.5).

**Important symbols and configuration**
- Core offsets/magic:
  - `SOF_MAN_ELF_TEXT_OFFSET` (`0x2000`) base FW module start offset.
  - `SOF_MAN_EXT_HEADER_MAGIC` (`$AE1` as `0x31454124`).
  - `MAN_MAX_SIZE_V1_8` (`38 KiB`).
- Module typing/init:
  - `SOF_MAN_MOD_TYPE_*` (`BUILTIN`, `MODULE`, `LLEXT`, `LLEXT_AUX`).
  - `SOF_MAN_MOD_INIT_CONFIG_*` for base vs extended init config.
  - `struct sof_man_module_type` bitfield packs load/runtime behavior flags (`auto_start`, domains, `core_type`, `user_mode`, etc.); includes explicit note about field overlap and trimmed `core_type`.
- Segment modeling:
  - `union sof_man_segment_flags` bitfield (`contents/alloc/load/readonly/code/data/type/length`).
  - `struct sof_man_segment_desc` = flags + virtual base + file offset.
- Module/header structs:
  - `struct sof_man_module` (ID/runtime union, name, UUID, type, SHA-256 hash, entry/config/affinity/instances, 3 segment descriptors).
  - `struct sof_man_mod_config` runtime tuning/config params.
  - `struct sof_man_fw_header` ROM-validated firmware header, with image flags (`tp`, `image_type`, `relocatable_lib`), versioning, module count, compatibility, load offset.
  - `struct sof_man_fw_desc` wrapper with warning that module/config arrays are layout-hacked (separate variable arrays, not merged records).
- Versioned component metadata:
  - v1.8 uses SHA-256 (`sof_man_component_desc_v1_8`, `sof_man_adsp_meta_file_ext_v1_8`).
  - v2.5 uses SHA-384 (`sof_man_component_desc_v2_5`, `sof_man_adsp_meta_file_ext_v2_5`).
- Utility/macros:
  - `SOF_MAN_MODULE_OFFSET(index)` computes module offset from FW header size.
  - LLEXT detached section link window: `SOF_MODULE_DRAM_LINK_START` to `SOF_MODULE_DRAM_LINK_END` (`0x08000000`).

**Dependencies**
- Direct: `<stdint.h>`.
- Implicit ABI dependencies:
  - Packed structs (`__attribute__((packed))`) and C bitfield layout assumptions.
  - ROM/bootloader expectations for immutable fields and exact binary layout.
  - Hash-length coupling to manifest version (SHA-256 vs SHA-384).

**Integration role**
- Serves as authoritative manifest ABI contract between:
  - `rimage` build/signing/packaging logic,
  - firmware image consumers/loaders,
  - ROM parsing logic (for marked immutable structures).
- Bridges legacy/main FW and modular/LLEXT module representations, including module-level metadata not consumed by ROM (`sof_man_module_manifest`).

**Risks / sharp edges**
- Bitfield portability risk: compiler/endianness/packing differences can break binary compatibility.
- Documented layout hack in `sof_man_fw_desc` increases parser complexity and error risk.
- `SOF_MAN_SEGMENT_RODATA` and `SOF_MAN_SEGMENT_DATA` both set to `1`; relies on other flags for distinction, easy to misuse.
- Multiple manifest versions and hash sizes increase compatibility/testing surface.
- ROM-immutable structures mean even small field/layout changes are high risk.

**Study notes**
- Verify all producers/consumers compile with consistent ABI assumptions (packing, bitfield ordering).
- Trace where `SOF_MAN_MODULE_OFFSET` and variable-array hack are consumed to understand bounds checks.
- Map version-selection logic (v1.8 vs v2.5) to signing/hash pipelines.
- Review LLEXT handling paths for detached-section address range enforcement.

