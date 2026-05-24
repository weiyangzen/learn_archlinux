# Research: sources/graphics/mesa/src/amd/vpelib/src/chip/vpe11/inc/vpe11_vpe_desc_writer.h

Source group: `group-020753-2a4bdeb557c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe11/inc/vpe11_cmd_builder.h`

- **Purpose**: Declares v1.1 command-builder entry points, especially support for collaboration sync command emission.
- **Important symbols/config**:
  - `vpe11_construct_cmd_builder(...)`: fills `struct cmd_builder` function pointers.
  - `vpe11_build_collaborate_sync_cmd(...)`: writes a 2-dword command (`header + sync data`) into `cmd_buf`.
- **Dependencies**:
  - `cmd_builder.h` (function pointer interface).
  - `vpe11_command.h` (collaborate-sync header/data macros).
  - Implementation reuses `vpe10_build_noops/build_vpe_cmd/build_plane_descriptor`.
- **Integration role**:
  - Called from `vpe11_construct_resource`.
  - `build_collaborate_sync_cmd` is invoked by `core/vpelib.c` around command boundaries when `collaboration_mode == true`.
- **Risks**:
  - Buffer sizing must include extra sync dwords; otherwise `VPE_STATUS_BUFFER_OVERFLOW`.
  - Sync index (`collaborate_sync_index`) monotonically increments; wraparound behavior is implicit.
- **Study notes**:
  - v11 adds sync behavior without replacing the main vpe10 command build path.

---

## FILE: `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe11/inc/vpe11_command.h`

- **Purpose**: v1.1 command-field macros layered on top of v1.0 command definitions.
- **Important symbols/config**:
  - Redefines descriptor CD field:
    - `VPE_DESC_CD__SHIFT = 16`
    - `VPE_DESC_CD_MASK = 0x001F0000` (wider than vpe10’s 4-bit mask).
  - `VPE_DESC_CMD_HEADER(cd)` macro for descriptor command header.
  - Collaborate sync macros:
    - `VPE_COLLABORATE_SYNC_CMD_HEADER`
    - `VPE_COLLABORATE_SYNC_DATA_MASK(x)` (32-bit pass-through mask).
- **Dependencies**:
  - Includes `vpe10_command.h` and overrides selected macros via `#undef/#define`.
  - Uses `VPE_CMD_HEADER` and `VPE_CMD_OPCODE_COLLABORATE_SYNC` from core command definitions.
- **Integration role**:
  - Used by `vpe11_cmd_builder.c` and `vpe11_vpe_desc_writer.c` during command emission.
- **Risks**:
  - Macro override order matters; accidental include-order changes could silently alter encoding.
  - Header masking (`... & 0xFF`) in collaborate sync macro is intentionally restrictive; easy to misread.
- **Study notes**:
  - v11’s main protocol delta here is descriptor CD width plus explicit collaborate-sync opcode packing.

---

## FILE: `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe11/inc/vpe11_resource.h`

- **Purpose**: Declares v1.1 resource construction/capability/validation hooks used by the core IP-level dispatcher.
- **Important symbols/config**:
  - Lifecycle: `vpe11_construct_resource`, `vpe11_destroy_resource`.
  - Runtime behavior: `vpe11_set_num_segments`, `vpe11_validate_cached_param`.
  - Capability/check API: `vpe11_get_capability`, `vpe11_setup_check_funcs`.
- **Dependencies**:
  - `resource.h` core interface (`struct resource`, `vpe_caps`, check func table).
  - Implementation composes many vpe10 blocks (`dpp/mpc/opp/cdc_*`, bg/color/config helpers).
- **Integration role**:
  - Selected by `core/resource.c` for `VPE_IP_LEVEL_1_1`.
  - Populates `resource` function pointers; most point to vpe10 implementations, with v11 overrides for segmentation/param validation/caps wiring.
- **Risks**:
  - `vpe11_validate_cached_param` uses `memcmp` on composite structs; sensitive to padding/normalization assumptions.
  - `vpe11_set_num_segments` divides by `scl_data->taps.v_taps` without local guard (expects prior validation).
- **Study notes**:
  - v11 is largely a capability/profile + selective override layer atop vpe10 mechanics.

---

## FILE: `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe11/inc/vpe11_vpe_desc_writer.h`

- **Purpose**: Declares v1.1 descriptor-writer constructor and initializer.
- **Important symbols/config**:
  - `vpe11_construct_vpe_desc_writer(...)`: installs function pointers.
  - `vpe11_vpe_desc_writer_init(...)`: initializes writer state and emits `VPE_DESC_CMD_HEADER(cd)`.
- **Dependencies**:
  - `vpe_desc_writer.h` base writer interface.
  - Implementation mixes v11 init with v10 add/complete methods (`add_plane_desc`, `add_config_desc`, `complete`).
- **Integration role**:
  - Hooked in `vpe11_construct_resource`, then consumed by vpe10 command build flow (`vpe10_build_vpe_cmd`) through function pointers.
- **Risks**:
  - Init only checks 1 dword availability for descriptor header; downstream descriptor additions rely on later buffer checks.
  - `cd` validity is macro-masked, so oversized values are truncated silently.
- **Study notes**:
  - This is a minimal v11 specialization: command header format changes, descriptor composition logic remains v10-era.

