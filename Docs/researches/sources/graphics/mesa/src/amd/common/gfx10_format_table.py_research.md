# Research: sources/graphics/mesa/src/amd/common/gfx10_format_table.py

Source group: `group-020704-593aaa06a4d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/amd/common/ac_video.c`
- **Purpose:** Builds AMD video capability tables (`info->video_caps`) for decode/encode/process queues across UVD/VCE/VCN/VPE generations.
- **Important symbols/configuration:** Feature gates like `qvbr_supported`, `qp_map_supported`, `cu_qp_supported`, `write_memory_supported`; per-IP fillers `uvd_caps`, `vce_caps`, `vcn_dec_caps`, `vcn_enc_caps`, `vcn_jpeg_caps`, `vpe_caps`; runtime override via DRM `AMDGPU_INFO_VIDEO_CAPS_*`.
- **Dependencies:** `ac_video.h` data model, `ac_gpu_info.h` (`radeon_info`, family/IP/version fields), `ac_linux_drm.h` capability queries.
- **Integration role:** Central capability source used by higher layers to expose/limit codec features and queue behavior per detected hardware/firmware.
- **Risks:** Many hardcoded version thresholds and codec index mappings; firmware minor/revision checks can drift from kernel reality; dual path (static defaults + DRM override) can create subtle mismatches.
- **Study notes:** The DRM-minor>=41 path mutates support/max dimensions after static init; AV1/VP9 tier handling is version-sensitive and worth tracing for regressions.

## FILE: `sources/graphics/mesa/src/amd/common/ac_video.h`
- **Purpose:** Defines common video capability, format, queue, and surface structures for AMD common code.
- **Important symbols/configuration:** `enum ac_video_codec`, `enum ac_video_dec_tier`, `union ac_video_format_caps`, `ac_video_dec_codec_caps`, `ac_video_enc_codec_caps`, `ac_video_queue_caps`, `ac_video_caps`.
- **Dependencies:** Uses `ac_surface.h` (`radeon_surf`, `pipe_format`) and AMD IP types from shared headers.
- **Integration role:** ABI-like internal contract between capability detection (`ac_video.c`) and decoder/encoder/session logic.
- **Risks:** Bitfield unions and codec max enums must stay synchronized with all users; `AC_VIDEO_CODEC_ENC_MAX` intentionally excludes some decode-only codecs.
- **Study notes:** `formats` and `qp_map_formats` share one bitfield type, so interpret contextually (image format support vs QP-map buffer format support).

## FILE: `sources/graphics/mesa/src/amd/common/ac_video_dec.c`
- **Purpose:** Thin dispatcher choosing UVD vs VCN decoder backend and DPB calculations.
- **Important symbols/configuration:** `ac_video_dec_dpb_size`, `ac_video_dec_dpb_alignment`, `ac_create_video_decoder`; MJPEG special case to VCN JPEG path.
- **Dependencies:** `ac_vcn_dec.h`, `ac_uvd_dec.h`, `ac_video_dec.h`, `radeon_info` IP/version fields.
- **Integration role:** Single entry point for callers that should not care which decode engine generation is active.
- **Risks:** Selection is entirely capability/version driven; unexpected hybrid configurations could route to NULL if queue/version assumptions fail.
- **Study notes:** VCN path is preferred when `vcn_ip_version >= VCN_1_0_0`, even if UVD queues may exist.

## FILE: `sources/graphics/mesa/src/amd/common/ac_video_dec.h`
- **Purpose:** Defines decode session parameters, per-codec parameter payloads, and decoder vtable contract.
- **Important symbols/configuration:** Large codec structs (`ac_video_dec_avc/hevc/vp9/av1/...`), `ac_video_dec_decode_cmd`, `ac_video_dec` function pointers and buffer size limits.
- **Dependencies:** `ac_video.h`, `ac_gpu_info.h`; backend implementations consume these structs to build hardware command streams.
- **Integration role:** Shared wire-format-like schema between frontend parser/state tracking and backend command builders (UVD/VCN).
- **Risks:** Extremely state-dense structs with many bitfields/array bounds; any mismatch with firmware command expectations can cause decode failures or hangs.
- **Study notes:** `AC_VIDEO_DEC_MAX_REFS` and codec-specific max-ref constants are key for DPB sizing and ref-surface bookkeeping.

## FILE: `sources/graphics/mesa/src/amd/common/amd_family.c`
- **Purpose:** Converts AMD family/IP enums into names, gfx levels, and LLVM processor strings.
- **Important symbols/configuration:** `ac_get_family_name`, `ac_get_gfx_level`, `ac_get_llvm_processor_name`, `ac_get_ip_type_string`.
- **Dependencies:** `amd_family.h`, `ac_gpu_info.h`, `util/macros.h` (`UNREACHABLE`).
- **Integration role:** Used by logging, compiler target selection, and user/debug-visible GPU identity formatting.
- **Risks:** Enum-order assumptions in `ac_get_gfx_level`; missing new family entries can yield empty LLVM name or `UNREACHABLE` paths.
- **Study notes:** `AMD_IP_VCN_ENC` string is conditional: reported as `"VCN"` for unified VCN>=4.

## FILE: `sources/graphics/mesa/src/amd/common/amd_family.h`
- **Purpose:** Master enum definitions for Radeon families, gfx levels, IP blocks, VCN/VPE/SDMA/RT versions.
- **Important symbols/configuration:** `enum radeon_family`, `enum amd_gfx_level`, `enum amd_ip_type`, `enum vcn_version`, helper version macros.
- **Dependencies:** Publicly included by broad AMD common code; C/C++ compatible wrapper.
- **Integration role:** Canonical taxonomy that many capability and backend selection decisions depend on.
- **Risks:** Ordering is semantically significant in multiple call sites (range checks with `>=`); inserting values incorrectly can break generation gating.
- **Study notes:** `AMD_IP_VCN_UNIFIED` aliases `AMD_IP_VCN_ENC`, which explains some VCN queue/cap handling patterns.

## FILE: `sources/graphics/mesa/src/amd/common/amdgpu_devices.c`
- **Purpose:** Static table of mocked/known AMDGPU device descriptors (IP, firmware, registers, memory) for tools/tests.
- **Important symbols/configuration:** `amdgpu_devices[]` entries keyed by `.name`; includes `radeon_family`, `drm_amdgpu_info_*` snapshots, MMR triplets, memory heaps.
- **Dependencies:** `amdgpu_devices.h`, `util/macros.h` (`ARRAY_SIZE`).
- **Integration role:** Feeds offline utilities/tests (for example tiling/layout and surface tests) without requiring live kernel queries.
- **Risks:** Snapshot staleness vs kernel/UAPI evolution; large manually maintained structs are error-prone and can hide invalid combinations.
- **Study notes:** File is data-heavy rather than algorithmic; verify consumers before editing field semantics.

## FILE: `sources/graphics/mesa/src/amd/common/amdgpu_devices.h`
- **Purpose:** Declares `struct amdgpu_device` schema and exported static table symbols.
- **Important symbols/configuration:** Embedded DRM UAPI structs for HW IP, firmware, device info, memory info; fixed-size `mmr_regs` storage.
- **Dependencies:** `common/amd_family.h`, `drm-uapi/amdgpu_drm.h`, stdint/stddef.
- **Integration role:** Shared contract between static device dataset and test/tool consumers.
- **Risks:** Tight coupling to DRM UAPI struct layout; any upstream UAPI changes can require synchronized updates.
- **Study notes:** `mmr_regs` uses packed triples (`reg, mask, value`) with `mmr_reg_count` controlling valid entries.

## FILE: `sources/graphics/mesa/src/amd/common/gfx10_format_table.h`
- **Purpose:** Declares generated format-translation tables for GFX10/GFX11 and helper selector by gfx level.
- **Important symbols/configuration:** `struct gfx10_format { img_format, buffers_only }`, `gfx10_format_table`, `gfx11_format_table`, `ac_get_gfx10_format_table`.
- **Dependencies:** `u_formats.h` (`PIPE_FORMAT_COUNT`), `amd_family.h` (`amd_gfx_level`).
- **Integration role:** Runtime bridge from Gallium `PIPE_FORMAT_*` to hardware image-format enums.
- **Risks:** Depends on generated table correctness; `gfx_level >= GFX11` routing assumes only two relevant table families.
- **Study notes:** `buffers_only` explicitly marks formats requiring non-image workaround paths.

## FILE: `sources/graphics/mesa/src/amd/common/gfx10_format_table.py`
- **Purpose:** Generates C tables mapping `PIPE_FORMAT_*` to `GFX10_FORMAT`/`GFX11_FORMAT` enums.
- **Important symbols/configuration:** `HARDCODED` overrides, `Gfx10FormatMapping.map`, `buffers_only` fallback logic, Mako template output.
- **Dependencies:** `regdb.py` register DB, `u_format_parse.py`, JSON register files (`gfx10-rsrc.json`, `gfx11-rsrc.json`), `u_format.yaml`.
- **Integration role:** Build-time codegen feeding `gfx10_format_table.c`, later compiled into `libamd_common`.
- **Risks:** Heuristic mapping for mixed/unsupported channel types can silently drop formats (`None`); assumptions about enum naming/layout are brittle.
- **Study notes:** Script intentionally excludes some SRGB/buffer-only combinations and uses shader-load workarounds for certain 32-bit/64-bit cases.

## FILE: `sources/graphics/mesa/src/amd/common/meson.build`
- **Purpose:** Build orchestration for `amd/common`, including generated headers/tables, library, tools, and tests.
- **Important symbols/configuration:** Custom targets for packet parsers, `sid_tables.h`, `amdgfxregs.h`, `gfx10_format_table.c`; `amd_common_files`; feature gates (`with_gfx_compute`, `with_amdgpu_virtio`, `with_tests`).
- **Dependencies:** Python generators, register/packet JSON inputs, libdrm/amdgpu, LLVM, addrlib, optional virtio/ELF/OpenMP/gtest.
- **Integration role:** Defines composition of `libamd_common` and related executables/tests; wires generated artifacts into compile graph.
- **Risks:** Generator input ordering is significant in some scripts; feature-flag combinations can alter source sets and expose missing deps.
- **Study notes:** `gfx10_format_table.py` and `sid_tables.py` are first-class build products, not optional developer tooling.

## FILE: `sources/graphics/mesa/src/amd/common/sid.h`
- **Purpose:** Central AMD packet/register macro header used for command stream construction and decode.
- **Important symbols/configuration:** PKT3 opcode constants, bitfield helpers (`S_*`, `*_SEL`), SDMA packet macros, register space offsets, DCC metadata helpers.
- **Dependencies:** Generated `amdgfxregs.h`, generated packet headers `amd_cp_packets_gfx11.h`/`gfx12.h`.
- **Integration role:** Shared low-level protocol definitions for PM4/SDMA command emission and packet parsing.
- **Risks:** Macro-heavy API is easy to misuse; duplicated or generation-specific opcode definitions require care across gfx generations.
- **Study notes:** Comments encode generation/firmware constraints (for example packed SET packets on specific GFX11 firmware), which are operationally important.

## FILE: `sources/graphics/mesa/src/amd/common/sid_tables.py`
- **Purpose:** Generates `sid_tables.h` from `sid.h` packet defines plus register JSON DBs, with deduplicated string/int/field tables.
- **Important symbols/configuration:** `StringTable`, `IntTable`, `FieldTable`, `parse_packet3`, `TableWriter.write`; merges chips (`gfx8/fiji/stoney`) before emit.
- **Dependencies:** `regdb.py`, register JSON files from `meson.build`, PKT3 defines parsed from `sid.h`.
- **Integration role:** Produces compact metadata tables likely used by debug/IB parsing code for human-readable register/packet decoding.
- **Risks:** Parsing relies on C macro formatting conventions; aggressive dedup/index reuse can be hard to debug if generation logic changes.
- **Study notes:** Output is deterministic by sorted chip iteration and dedup tables, reducing binary relocations and improving reproducibility.

