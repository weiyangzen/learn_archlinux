# Research: sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/isa/arm64/machine_pro_epi_logue.go

Source group: `group-028997-f814da2abf30`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/isa/arm64/lower_instr.go`
- **Purpose:** Main ARM64 instruction-selection layer for Wazevo SSA; lowers SSA ops/branches into backend `instruction` nodes, with tree-pattern fusion (`N:1`) and flag reuse.
- **Important symbols/configuration:** `LowerInstr` (large opcode dispatcher), `LowerSingleBranch`, `LowerConditionalBranch`, `lowerBrTable`, `tryLowerBandToFlag`, `lowerIcmpToFlag`, `lowerFcmpToFlag`, `exitIfNot`, `lowerExitWithCode`, `copyToTmp`. Extensive `panic("BUG"/"TODO")` guards define unsupported/invalid paths.
- **Dependencies:** `ssa` opcode/value APIs, `regalloc.VReg`, execution metadata in `wazevoapi` (exit codes, context offsets), operand/address helpers from sibling files.
- **Integration role:** Core lowering stage before register allocation; populates `pendingInstructions` then `FlushPendingInstructions()` commits per-block instruction lists for RA and encoding.
- **Risks:** Very high maintenance surface in giant switch; subtle correctness dependency on `MarkLowered()` to avoid duplicate emission; fixed-register tricks (`v29/v30` in `lowerShuffle`) and branch/exit sequencing are fragile if surrounding invariants change.
- **Study notes:** Trace branch/select lowering first (flags + condition inversion), then scalar ops, then SIMD/atomic paths. Cross-read with operand-selection and prologue/stack-exit logic to understand spill-sensitive `copyToTmp` usage.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/isa/arm64/lower_instr_operands.go`
- **Purpose:** Operand-form selection and folding (NR/SR/ER/Imm12/ShiftImm), including elimination/merging of producer SSA instructions into consumer operands.
- **Important symbols/configuration:** `operand` + `operandKind`, constructors/parsers (`operandNR/ER/SR/Imm12/ShiftImm`), `getOperand_*` chain, `asImm12` encoding (plain 12-bit or 12-bit shifted by 12).
- **Dependencies:** `backend.SSAValueDefinition`, `ssa` opcodes (`Iconst`, `Ishl`, `SExtend/UExtend`), `regalloc` virtual regs.
- **Integration role:** Shared by almost all lowerers in `lower_instr.go`; strongly affects instruction count and register pressure.
- **Risks:** Incorrect extension-mode composition can miscompile signed/unsigned comparisons/arithmetic; aggressive `MarkLowered()` on folded producers can be dangerous if assumptions about use sites change.
- **Study notes:** Follow `getOperand_Imm12_ER_SR_NR -> ... -> getOperand_NR` to understand fallback behavior and where extra extend instructions are materialized.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/isa/arm64/lower_mem.go`
- **Purpose:** ARM64 memory-address lowering and load/store lowering, including addend collection from pointer expressions.
- **Important symbols/configuration:** `addressMode`/`addressModeKind`, offset fit checks (`Imm12`, signed imm9), `lowerToAddressModeFromAddends`, `collectAddends`, helpers `addConstToReg64`, `addReg64ToReg64`, `addRegToReg64Ext`.
- **Dependencies:** `ssa` memory opcodes, `wazevoapi.Queue` and pools, register/operand helpers, instruction emitters.
- **Integration role:** Converts SSA pointer math into concrete ARM64 addressing modes used by scalar/FPU/vector loads/stores and spill/reload generation.
- **Risks:** Known TODO: no scaled-index folding from shift patterns yet; fallback extra-add instruction chains may increase code size/latency; correctness depends on strict offset/sign-extension handling.
- **Study notes:** Validate `collectAddends` behavior on mixed 32/64-bit addends and constant sign-extension; compare chosen mode vs ARM64 encoding constraints.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/isa/arm64/machine.go`
- **Purpose:** Central backend machine state and control flow: block/instruction list construction, labels, RA lifecycle, stack sizing metadata, in-function branch/jump-table relocation.
- **Important symbols/configuration:** `machine` struct, `label`/`labelPosition`, `StartBlock/EndBlock`, `FlushPendingInstructions`, `RegAlloc`, `resolveRelativeAddresses`, `insertConditionalJumpTrampoline`, stack-size helpers, jump-table target bookkeeping.
- **Dependencies:** `backend.Compiler`, `ssa.Builder` blocks, `regalloc` allocator, `wazevoapi` pools/queues/perf-map.
- **Integration role:** Backbone object used across lowering, register allocation, prologue/epilogue insertion, encoding, and relocation preparation.
- **Risks:** Complex mutable linked-list + pool state; reset/order bugs can silently corrupt later functions. Very large functions can hit hard panic limits for unconditional branch range.
- **Study notes:** Understand instruction insertion order (`pendingInstructions` reversed) and label-offset recomputation loop with conditional-branch trampolines.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/isa/arm64/machine_pro_epi_logue.go`
- **Purpose:** Post-RA frame finalization: prologue/epilogue generation, clobber save/restore, spill-space SP adjustment, optional stack-bounds check, stack-grow call sequence.
- **Important symbols/configuration:** `PostRegAlloc`, `setupPrologue`, `setupEpilogueAfter`, `insertStackBoundsCheck`, `saveRequiredRegs`, `CompileStackGrowCallSequence`.
- **Dependencies:** ABI sizing (`currentABI`), stack/exit offsets in `wazevoapi`, register constants (`x0`, `tmp`, `x11`, vector regs), instruction emitter utilities.
- **Integration role:** Runs after RA because clobbered regs and spill sizes are known only then; establishes runtime-visible stack layout used by unwinding/debug paths.
- **Risks:** Tight coupling to documented stack layout; any mismatch with unwind logic breaks stack traces. Hardcoded temp/caller-save assumptions and tail-call cleanup logic are sensitive to convention changes.
- **Study notes:** Keep the stack diagrams here synchronized mentally with `unwind_stack.go` parsing logic.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/isa/arm64/machine_regalloc.go`
- **Purpose:** Adapter between generic regalloc framework and ARM64 machine/instruction representation; injects spills, reloads, swaps, and moves around instructions.
- **Important symbols/configuration:** `regAllocFn` interface methods (block iterators, CFG/loop queries, clobber capture), `swap`, `insertStoreRegisterAt`, `insertReloadRegisterAt`, `lastInstrForInsertion`.
- **Dependencies:** `regalloc` interfaces and `ssa` CFG services via builder.
- **Integration role:** Enables architecture-specific spill/reload encoding while reusing shared allocator algorithm.
- **Risks:** Correctness depends on `addedBeforeRegAlloc` filtering; linked-list insert/remove operations are error-prone; float-register swap fallback does temporary spill/reload and assumes valid spill-slot plumbing.
- **Study notes:** Trace one spill event end-to-end (offset calculation -> addressing-mode resolution -> store/load insertion before/after target instruction).

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/isa/arm64/machine_relocation.go`
- **Purpose:** Final call relocation and long-range call handling via trampoline islands.
- **Important symbols/configuration:** Branch-range constants (`imm26`), `trampolineIslandInterval`, `trampolineCallSize`, `maxNumFunctions`, `ResolveRelocations`, `encodeCallTrampolineIsland`, `searchTrampolineIsland`.
- **Dependencies:** `backend.RelocationInfo`, binary encoding helpers (`encodeUnconditionalBranch`, `encodeAdr`, load/store/ALU encoders), sorted island offsets.
- **Integration role:** Link-time style pass that patches call sites and emits per-island trampoline sequences when direct BL/B range is insufficient.
- **Risks:** Panics on extreme binary sizes/range assumptions; correctness requires proper `importedFns` accounting and sorted trampoline island offsets.
- **Study notes:** Verify diff math reference point (`instrOffset` / trampoline `+16`) when auditing call target bugs.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/isa/arm64/reg.go`
- **Purpose:** ARM64 register model/constants, canonical virtual-register wrappers, formatting utilities, and encoding register-number map.
- **Important symbols/configuration:** Real-reg enums (`x0..x30`, `v0..v31`, `xzr/sp/lr/fp/tmp`), `*VReg` globals, `tmpRegVReg`, `formatVRegSized`, `regNumberInEncoding`.
- **Dependencies:** `regalloc` register types/constructors.
- **Integration role:** Shared registry used by lowering, prologue/epilogue, relocations, and assembler encoding.
- **Risks:** `tmpRegVReg` is globally reused for constants/spills and easy to misuse pre-RA; ARM64 encoding alias (`sp` and `xzr` both 31) requires context-correct emit paths.
- **Study notes:** Keep clear distinction between logical register class (`RegTypeInt/Float`) and rendered width (`w/x`, `s/d/q`).

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/isa/arm64/unwind_stack.go`
- **Purpose:** Runtime stack-unwind helpers for Wazevo ARM64 frame layout, plus Go-call stack slice view.
- **Important symbols/configuration:** `UnwindStack` frame-walk algorithm (`frame_size`, `retAddr`, `size_of_arg_ret`), `GoCallStackView`, `wasmdebug.MaxFrames`.
- **Dependencies:** `encoding/binary`, `unsafe`/`reflect` slice header tricks, frame format created by prologue/epilogue logic.
- **Integration role:** Debugging/introspection path consuming machine-defined stack metadata to reconstruct return-address chains.
- **Risks:** Unsafe memory reinterpretation; relies on valid `sp/top` and exact frame layout invariants. Corruption or layout drift can cause invalid reads or incorrect traces.
- **Study notes:** Treat this as a contract test target: any prologue/epilogue layout change must be mirrored here.

