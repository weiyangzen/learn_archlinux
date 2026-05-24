# Research: sources/virtualization-containers/qemu/target/mips/tcg/mxu_translate.c

Source group: `group-036738-93fcb518c8af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/target/mips/tcg/mxu_translate.c`

- **Purpose**: Implements QEMU TCG translation for Ingenic XBurst MXU (MIPS SIMD extension). It decodes MXU opcodes (`SPECIAL2` space) and emits TCG IR to model register moves, vector-ish arithmetic, shifts, compare/select, load/store, alignment/shuffle, and multiply/accumulate behavior.

- **Important symbols/configuration**:
  - Opcode enums: top-level `OPC_MXU_*` and pool enums (`POOL00`..`POOL21`) mirror MXU encoding tables.
  - Pattern constants: `MXU_APTN*`, `MXU_EPTN2_*`, `MXU_OPTN2_*`, `MXU_OPTN3_*` drive add/sub lane behavior and lane-selection/packing modes.
  - Register state: `mxu_gpr[]` (XR1..XR15), `mxu_CR` (XCR), with XR0 hardwired to zero in helper accessors.
  - Init: `mxu_translate_init()` binds MXU architectural state to TCG globals via `tcg_global_mem_new(...)`.
  - Decode entry: `decode_ase_mxu(DisasContext *ctx, uint32_t insn)` dispatches all MXU instructions and checks `MXU_CR_MXU_EN`.
  - Control-register bits used in translation logic:
    - enable gate via `MXU_CR_MXU_EN`
    - rounding controls (`0x2`, `0x4`) in fractional mul/mac
    - carry bits 31/30 in `D32ADD/D32ADDC`.

- **Dependencies**:
  - `translate.h` / MIPS translator infrastructure: `DisasContext`, `gen_load_gpr`, `gen_store_gpr`, `gen_reserved_instruction`, `MIPS_INVAL`, `cpu_HI/LO`, memory-endian helpers.
  - TCG APIs: `tcg_gen_*` ALU/bit ops, branches/labels, `tcg_gen_qemu_ld_i32`/`st_i32`.
  - CPU state layout: `CPUMIPSState.active_tc.mxu_gpr[]` and `.mxu_cr`.

- **Integration role**:
  - Acts as the MXU ASE decode+lowering module in MIPS target translation.
  - Converts MXU instructions into backend-agnostic TCG IR so all QEMU hosts can execute MXU guest code.
  - Shares architectural side effects with core MIPS state (notably HI/LO updates for MXU multiply families).

- **Risks / correctness hotspots**:
  - Multiple explicit TODO/FIXME/unknowns:
    - MXU control-register RW rules not enforced (`gen_store_mxu_cr` TODO).
    - D16MULF `XRd` decode semantics unknown.
    - S16MAD `pad` bit influence unknown.
    - Comments noting uncertainty when `XRa == XRd` in some dual-destination ops.
  - Behavior for reserved/invalid encodings often “do nothing”; correctness depends on ISA expectations vs trap behavior.
  - Many hand-rolled per-lane operations and branch-heavy sequences increase subtle bug risk (sign/zero extension, lane ordering, endian/reverse modes).
  - Mixed direct writes (`mxu_gpr[idx]`) and helper-mediated writes require care around XR0 semantics.
  - Some instructions document “unspecified behavior” but emulate observed hardware behavior (e.g., zero-width extract cases), which can diverge across silicon revisions.

- **Study notes**:
  - Read `decode_ase_mxu()` first to map opcode families to generator functions.
  - Then study by category: load/store, mul/mac, shift, max/min/slt/avg/movz/n, add/accumulate, misc/alignment/shuffle.
  - Cross-check patterns (`aptn2`, `optn2`, `optn3`) against manual tables; most complexity comes from lane routing and sign policy.
  - Verify side effects systematically: destination register(s), XCR carry/round bits, HI/LO, post-increment base updates, and reserved opcode handling.

