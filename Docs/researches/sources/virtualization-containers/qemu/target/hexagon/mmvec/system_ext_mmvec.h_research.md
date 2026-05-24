# Research: sources/virtualization-containers/qemu/target/hexagon/mmvec/system_ext_mmvec.h

Source group: `group-036705-7d62a3b25c93`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/target/hexagon/mmvec/decode_ext_mmvec.c`
- Purpose: Hexagon HVX/MMVector decode-time fixups and scheduling adjustments at packet level (`Packet`), especially `.new` producer/consumer resolution and execution-order shuffling.
- Important symbols/config:
  - `check_new_value(Packet *pkt)`: resolves encoded `.new` N-field references for MMVector stores, rewrites consumer register numbers, records `new_value_producer_slot`.
  - `decode_mmvec_move_cvi_to_end(...)`: packet reordering helper that moves CVI instructions later while preserving endloop-last invariant.
  - `decode_shuffle_for_execution_vops(...)`: enforces execution ordering for `.new`/`.tmp` loads and new-value stores.
  - `check_for_vhist(...)`: tags first `A_CVI_4SLOT` instruction into `pkt->vhist_insn`.
  - `mmvec_ext_decode_find_iclass_slots(int opcode)`: maps opcode attributes to legal slot masks.
  - `mmvec_ext_decode_checks(Packet *pkt, bool disas_only)`: public entry point combining checks and optional reordering.
- Dependencies: `decode.h`, `opcodes.h`, `insn.h`, `iclass.h`, `mmvec/mmvec.h`; heavily relies on `GET_ATTRIB(...)`, slot constants (`SLOTS_*`), `decode_send_insn_to`, opcode constants (`J2_endloop*`), GLib asserts.
- Integration role: Sits between decode and execution/TCG emission; normalizes packet semantics so downstream stages see corrected register links and safe instruction order.
- Risks:
  - Multiple `g_assert`/`g_assert_not_reached` paths can hard-fail on malformed/unsupported packet encodings.
  - Reordering logic is subtle; regressions can alter hazard behavior, especially around `.new` stores and loop-end instructions.
  - Attribute-driven behavior is only as correct as opcode metadata tables.
- Study notes: Trace with crafted packets containing mixed CVI/non-CVI ops, endloop terminators, gather stores, and `.new` dependencies; validate pre/post packet layout and `new_value_producer_slot`.

### `sources/virtualization-containers/qemu/target/hexagon/mmvec/decode_ext_mmvec.h`
- Purpose: Public interface for MMVector decode extensions.
- Important symbols/config:
  - `mmvec_ext_decode_checks(Packet *pkt, bool disas_only)`
  - `mmvec_ext_decode_find_iclass_slots(int opcode)`
- Dependencies: Requires visible definitions of `Packet`, `SlotMask`, and `bool` from includers.
- Integration role: Contract used by core Hexagon decode flow to invoke MMVector-specific legality/order handling.
- Risks: Minimal; API misuse risk if called without fully initialized `Packet`.
- Study notes: Pair with call sites in Hexagon decode pipeline to confirm when `disas_only` is true vs false.

### `sources/virtualization-containers/qemu/target/hexagon/mmvec/macros.h`
- Purpose: Central macro layer for MMVector/HVX semantics in emulation and codegen paths, including predicate-mask ops, vector element utilities, and gather/scatter/VTCM logging behavior.
- Important symbols/config:
  - Register view aliases (`VdV`, `VsV`, `QdV`, etc.) under `#ifndef QEMU_GENERATE`.
  - Vector size constants/functions: `fVECLOGSIZE()=7`, `fVECSIZE()=128B`, `fVELEM(WIDTH)`.
  - Predicate helpers: `fGETQBIT`, `fSETQBIT`, `fGENMASKW/H`, `fCONDMASK*`.
  - VTCM logging and memory op scaffolding: `LOG_VTCM_BYTE`, `GATHER_FUNCTION`, `SCATTER_FUNCTION`, `SCATTER_OP_*`.
  - QEMU generate-time hooks (`fLOADMMV`, `fSTOREMMV*`) mapping to `gen_vreg_*`.
  - Arithmetic/saturation helpers (`fVUADDSAT`, `fVSSUBSAT`, rounding variants).
- Dependencies: `qemu/host-utils.h`, `arch.h`, `mmvec/system_ext_mmvec.h`, TCG headers (`getpc.h`, `probe.h`), CPU memory helpers (`cpu_ldub_data_ra`, `cpu_stb_data_ra`), bit ops.
- Integration role: Shared macro substrate consumed by generated/handwritten HVX instruction semantics; bridges architectural pseudocode style to QEMU runtime primitives.
- Risks:
  - Macro side effects/order-of-evaluation hazards (many argument expressions evaluated inside loops).
  - Hidden variable coupling (`i0`, `env`, `ra`, `QsV`) can break if call-site assumptions drift.
  - Fixed `fVECLOGSIZE()` implies 128-byte vectors; future variable-length HVX support would need broader refactor.
  - Comments indicate uncertainty (`tmp_VRegs[0]` note), signaling potential technical debt.
- Study notes: Expand macros at a few representative call sites to understand required local variables and data-flow; verify QEMU_GENERATE vs runtime branches separately.

### `sources/virtualization-containers/qemu/target/hexagon/mmvec/mmvec.h`
- Purpose: Core MMVector type and constant definitions for Hexagon HVX emulation.
- Important symbols/config:
  - Size/register constants: `MAX_VEC_SIZE_LOGBYTES=7`, `MAX_VEC_SIZE_BYTES=128`, `NUM_VREGS=32`, `NUM_QREGS=4`.
  - Data containers: `MMVector`, `MMVectorPair`, `MMQReg` unions with multiple lane-width views.
  - `VTCMStoreLog`: tracks per-byte logged writes (`data`, `mask`, `va`, op metadata).
  - `VRegWriteType` enum: `EXT_DFL`, `EXT_NEW`, `EXT_TMP`.
- Dependencies: `exec/target_long.h`, `qemu/bitmap.h`; indirectly coupled to `fVECSIZE()` macro usage.
- Integration role: Foundational ABI-like header used across decode, semantics, and system memory helpers.
- Risks:
  - Compile-time vector sizing baked into array shapes; inconsistent changes across macros/types can cause subtle bugs.
  - Union aliasing relies on expected C behavior in this codebase; portability assumptions should stay consistent with QEMU norms.
- Study notes: Track every use of `MAX_VEC_SIZE_BYTES` and `fVECSIZE()` to ensure they stay semantically aligned.

### `sources/virtualization-containers/qemu/target/hexagon/mmvec/system_ext_mmvec.c`
- Purpose: Runtime helpers for gather/scatter state initialization and gather-store staging in `CPUHexagonState`.
- Important symbols/config:
  - `mem_gather_store(...)`: queues vector store (`vstore_pending`, address/size/data), copies from `tmp_VRegs[0]`, overrides store mask from `vtcm_log.mask`.
  - `mem_vector_scatter_init(...)`: clears VTCM mask, marks `vtcm_pending`, resets op metadata.
  - `mem_vector_gather_init(...)`: clears VTCM mask.
- Dependencies: `cpu.h` (for `CPUHexagonState` layout), `mmvec/system_ext_mmvec.h`, bitmap helpers.
- Integration role: Called by macro-expanded HVX memory ops to maintain deferred/scattered memory write bookkeeping.
- Risks:
  - Strong coupling to specific `CPUHexagonState` fields; layout/meaning changes can silently desynchronize behavior.
  - Mask semantics are critical for “dropped gathers”; incorrect mask propagation affects architectural correctness.
- Study notes: Follow execution from `fGATHER_INIT`/`fSCATTER_INIT` macros through these helpers into final commit path for vector stores.

### `sources/virtualization-containers/qemu/target/hexagon/mmvec/system_ext_mmvec.h`
- Purpose: Declarations for MMVector system/memory helper functions.
- Important symbols/config:
  - `mem_gather_store`
  - `mem_vector_scatter_init`
  - `mem_vector_gather_init`
- Dependencies: Requires includers to already know `CPUHexagonState` and `target_ulong`.
- Integration role: Thin boundary between macro/semantics layers and concrete helper implementations.
- Risks: Header does not include required type headers itself; include-order dependence can cause fragility.
- Study notes: If refactoring, consider making type dependencies explicit or documenting required include preconditions.

