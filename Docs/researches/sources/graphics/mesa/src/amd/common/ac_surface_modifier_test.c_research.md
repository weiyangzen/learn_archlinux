# Research: sources/graphics/mesa/src/amd/common/ac_surface_modifier_test.c

Source group: `group-020701-38d02ba44de5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/amd/common/ac_surface_modifier_test.c`

**Purpose**
- Regression test to ensure DRM format modifier semantics stay stable across AMD fake device profiles and formats.
- Verifies computed surface layout fields and address mapping behavior, then fingerprints results to detect silent behavior drift.

**Important symbols / configuration**
- `struct test_entry`: key (`modifier,w,h,format`) + debug identity (`pipes/rb/se/banks_or_pkrs/name`) + `hash` value.
- `block_count(...)`: canonical block-aligned element counting for surface/meta sizing checks.
- `gfx9_generate_hash(...)` / `gfx12_generate_hash(...)`: deterministic BLAKE3 hash over layout metadata and 1000 pseudo-random coord->addr samples.
- `test_modifier(...)`: core validator for pitch/height/size/meta/display-DCC offsets and alignments; switches logic by `gfx_level` and swizzle mode.
- `run_modifier_test(...)`: enumerates supported modifiers per format via `ac_get_supported_modifiers(...)`.
- `main()`: runs all fake devices, sorts entries, detects duplicate keys with mismatched hashes, asserts none.

**Dependencies**
- AMD surface/address stack: `ac_surface.h`, `addrlib/inc/addrinterface.h`, `ac_addrlib_*`, `ac_compute_surface`.
- Format/math/util helpers: `u_format`, `u_math`, `u_vector`, `mesa-blake3`.
- DRM modifier definitions: `drm_fourcc.h`.
- Fake HW info feed from `ac_surface_test.h`.

**Integration role**
- Cross-generation invariant test gate for modifier ABI-like behavior.
- Couples frontend modifier enumeration with backend AddrLib coordinate mapping and DCC metadata expectations.

**Risks**
- Hash coverage is sample-based (1000 points), so extremely narrow collisions/regressions are theoretically possible.
- Hardcoded swizzle-to-block-size mappings must track AddrLib enum evolution; unknown modes hit `UNREACHABLE`.
- Assertions enforce strict expectations; small intentional layout changes will require synchronized test updates.

**Study notes**
- The test intentionally undefines `NDEBUG` to keep asserts active in release-like builds.
- It validates both raw layout math and runtime address translation behavior, not just one side.
- GFX12 path hashes some legacy fields intentionally for cross-gen comparability.

---

## `sources/graphics/mesa/src/amd/common/ac_surface_test.h`

**Purpose**
- Test helper header that builds synthetic `radeon_info` variants for surface/modifier tests.

**Important symbols / configuration**
- `struct ac_surface_fake_device`: override knobs (`banks_or_pkrs`, `pipes`, `se`, `rb_per_se`) plus names.
- `ac_surface_fake_devices[]`: matrix of real and intentionally perturbed configs (GFX9 through GFX12-style entries).
- `find_amdgpu_device(...)`: resolves baseline device descriptors from `amdgpu_devices`.
- `get_radeon_info(...)`: fills `radeon_info` via existing AC helpers, then overrides `gb_addr_config` fields per fake profile.

**Dependencies**
- Core GPU info plumbing: `ac_gpu_info.h`, `ac_linux_drm.h`, `ac_fill_*`/`ac_identify_chip`.
- Register bitfield macros: `amdgfxregs.h`.
- Device database: `amdgpu_devices.h`.

**Integration role**
- Supplies controlled hardware topology permutations to stress layout logic without requiring physical hardware diversity.

**Risks**
- Static fake table can become stale as new chips/fields are added.
- Manual bitfield masking/setting is generation-sensitive; mistakes can create unrealistic configs.
- Uses `assert(false)` on missing device name, causing hard failure rather than graceful skip.

**Study notes**
- GFX10+ path sets `max_render_backends` from packer count assumptions; this affects downstream layout logic.
- Pre-AI families also emulate tile mode register reads from `mmr_regs`.

---

## `sources/graphics/mesa/src/amd/common/ac_uvd_dec.c`

**Purpose**
- Implements AMD UVD video decoder backend: decoder object creation, buffer sizing, command/message construction, and stream handle management.

**Important symbols / configuration**
- `struct ac_uvd_decoder`: runtime state (family/gfx level, stream type/handle, context sizes, offsets, register addresses).
- Session sizing:
  - `calc_ctx_size_avc`, `calc_ctx_size_hevc`, `get_session_size`.
- Embedded buffer sizing:
  - `get_embedded_size` sets message + IT-scaling + feedback regions and offsets.
- Command emission:
  - `send_cmd(...)` writes PM4-style register command packets via `ac_cmdbuf`.
  - `uvd_build_create_cmd`, `uvd_build_destroy_cmd`, `uvd_build_decode_cmd`.
- Codec message builders:
  - `build_avc_msg`, `build_hevc_msg`, `build_mpeg2_msg`, `build_vc1_msg`.
- Public API:
  - `ac_uvd_dec_dpb_size`, `ac_uvd_dec_dpb_alignment`, `ac_uvd_create_video_decoder`.
  - Stream handle helpers `ac_uvd_init_stream_handle`, `ac_uvd_alloc_stream_handle`.

**Dependencies**
- Interface/types from `ac_uvd_dec.h` and `ac_video_dec.h`.
- Command buffer helper `ac_cmdbuf.h`.
- Utility math/memory/time/os helpers (`align`, `DIV_ROUND_UP`, `os_time_get`, allocation macros).

**Integration role**
- Bridges generic AC video decode requests (`ac_video_dec_*` commands/params) into UVD firmware message format and GPU command stream.
- Handles chip-family conditionals (register blocks, stream type choice, context behavior).

**Risks**
- Heavy bitfield packing and codec-struct mapping are brittle; spec mismatches can fail decode silently or intermittently.
- Size/alignment formulas are codec/gen dependent and error-prone for edge resolutions/bit depths.
- Static stream handle allocator is process-local and unsynchronized; concurrency assumptions are not visible here.
- Some code paths are family-gated (e.g., destroy command availability), so regressions may hide on untested generations.

**Study notes**
- Decode command path also programs feedback and IT scaling buffers conditionally by codec/stream type.
- GFX9+ uses surf pitch/swizzle from `radeon_surf`; pre-GFX9 path uses legacy layout fields.
- AVC DPB reference count is forced to 17 for kernel compatibility workaround.

---

## `sources/graphics/mesa/src/amd/common/ac_uvd_dec.h`

**Purpose**
- Protocol/header contract for UVD decode backend: packet macros, register addresses, command/message constants, wire-format structs, and API declarations.

**Important symbols / configuration**
- PM4/UVD packet helpers: `RUVD_PKT0`, `RUVD_PKT2`, field masks/shifts.
- Register constants: legacy and SOC15 `RUVD_GPCOM_*`, `RUVD_ENGINE_CNTL*`.
- UVD command IDs (`RUVD_CMD_*`) and message types (`RUVD_MSG_*`).
- Codec stream IDs (`RUVD_CODEC_*`) and profile constants.
- Wire structs:
  - `ruvd_msg` with `create`/`decode` bodies.
  - Codec payload structs (`ruvd_h264`, `ruvd_h265`, `ruvd_vc1`, `ruvd_mpeg2`, `ruvd_mpeg4`).
  - IT scaling structs (`ruvd_avc_its`, `ruvd_hevc_its`).
- Public function declarations for stream handles and decoder creation/sizing.

**Dependencies**
- `ac_video_dec.h` for higher-level decoder/session types.

**Integration role**
- Shared ABI surface between command builder implementation (`ac_uvd_dec.c`) and UVD firmware expectations.

**Risks**
- Struct layout/packing drift is high impact; these are firmware-facing binary payloads.
- Duplicate/overloaded enum values (array mode aliases) can confuse callers if semantics are assumed instead of documented hardware behavior.

**Study notes**
- `ruvd_msg.decode` includes legacy and gfx9-reused fields (`dt_wa_chroma_*` reuse comments) that explain cross-generation compatibility hacks.
- Header carries both old and newer register mappings, enabling runtime chip branching in implementation.

---

## `sources/graphics/mesa/src/amd/common/ac_vcn.h`

**Purpose**
- Minimal definitions for VCN common engine IB packages/ops and related constants.

**Important symbols / configuration**
- Engine info/signature IDs and sizes (`RADEON_VCN_ENGINE_INFO`, `..._SIGNATURE`).
- Common IB op IDs (`...WRITEMEMORY`, `...RESOLVEINPUTPARAMLAYOUT`).
- QP map layout types (`...QPMAP_INT8/INT16`).
- Package/op structs:
  - `rvcn_cmn_engine_ib_package`
  - `rvcn_cmn_engine_op_writememory`
  - `rvcn_cmn_engine_op_resolveinputparamlayout`
- `rvcn_sq_var` wrapper for package-size table pointer.

**Dependencies**
- No direct includes here; intended as shared constants/types header.

**Integration role**
- Supports VCN command construction paths elsewhere by standardizing op payload shapes and opcode constants.

**Risks**
- Appears low-level and ABI-sensitive; field order/width changes would break command parser compatibility.
- Sparse documentation in-file means correct usage depends on external spec or implementation references.

**Study notes**
- Header is focused on “common engine” operations, not full decode/encode protocol coverage.
- `resolveinputparamlayout` struct suggests pre-processing of 2D QP maps into firmware-expected layout buffers.

