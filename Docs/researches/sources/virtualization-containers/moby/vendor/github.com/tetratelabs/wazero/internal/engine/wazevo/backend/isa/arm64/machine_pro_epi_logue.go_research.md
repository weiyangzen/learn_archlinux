# Research: sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/isa/arm64/machine_pro_epi_logue.go

Source group: `group-034002-5b572643c192`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/isa/arm64/lower_instr.go`
- **Purpose:** Main ARM64 instruction-selection layer from SSA ops to machine instructions, including tree-matching/fusion (`N:1`) and branch lowering.
- **Important symbols/config:** `LowerInstr`, `LowerSingleBranch`, `LowerConditionalBranch`, many `lower*` helpers (`lowerIcmpToFlag`, `lowerSelect`, `lowerExitWithCode`, vector/atomic lowering), `m.FlushPendingInstructions()` as per-instruction finalization boundary.
- **Dependencies:** `ssa` opcode/typed value model, `regalloc.VReg`, backend compiler APIs (`ValueDefinition`, `VRegOf`, match helpers), `wazevoapi.ExitCode` for runtime exits.
- **Integration role:** Core per-opcode lowering stage before register allocation; emits canonical ARM64 IR instructions used by encoding, regalloc, prologue/epilogue, and relocation.
- **Risks:** Many hard `panic("TODO"/"BUG")` paths for unsupported patterns/lanes; correctness depends on careful `MarkLowered()` usage; fixed-register assumptions in some vector paths (e.g., shuffle temp regs) and rewrite ops that overwrite destination can create subtle RA hazards.
- **Study notes:** Focus first on branch/flag flow (`icmp/fcmp` to flags), exit-path generation (`exitIfNot`, `copyToTmp`), and vector pseudo-op expansions (`VhighBits`, `VIMul`, `VMin/MaxPseudo`) since they contain most nontrivial transformations.

### `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/isa/arm64/lower_instr_operands.go`
- **Purpose:** Operand-shape selection/folding layer (NR/SR/ER/Imm12/ShiftImm) to exploit ARM64 instruction operand forms and eliminate redundant SSA nodes.
- **Important symbols/config:** `operand`/`operandKind`, constructors (`operandNR/ER/SR/Imm12`), operand resolvers (`getOperand_*` family), immediate matcher `asImm12`.
- **Dependencies:** `backend.SSAValueDefinition`, SSA opcodes (`Iconst`, `Ishl`, `SExtend`, `UExtend`), regalloc virtual registers.
- **Integration role:** Shared utility used across lowering to reduce emitted instructions and register pressure by folding constants, shifts, and extensions into instruction operands.
- **Risks:** Subtle signed/zero-extension composition logic can miscompile if mode assumptions drift; eager `MarkLowered()` can break if value reused unexpectedly; imm12-negation path relies on correct sign interpretation of 32-bit constants.
- **Study notes:** Trace `getOperand_MaybeNegatedImm12_ER_SR_NR` and `getOperand_ER_SR_NR` with mixed 32/64-bit extension cases; these are key to add/sub and compare lowering quality.

### `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/isa/arm64/lower_mem.go`
- **Purpose:** ARM64 memory-address lowering and load/store emission, including address-mode construction from SSA pointer arithmetic.
- **Important symbols/config:** `addressMode`/`addressModeKind`, fit checks (`offsetFitsIn...`), `lowerToAddressMode`, `collectAddends`, `lowerLoad/lowerStore/lowerExtLoad/lowerLoadSplat`.
- **Dependencies:** SSA memory ops and vector lanes, `wazevoapi.Queue` for addend collection worklists, regalloc VRegs, extend ops.
- **Integration role:** Bridges SSA pointer math to legal ARM64 addressing modes and emits helper arithmetic when direct mode encoding is not possible.
- **Risks:** Current TODO explicitly lacks full scaled-mode matching from shift-add trees, so codegen may be less optimal; complex addend decomposition can increase temp instructions/reg pressure; address-mode legality is enforced via panics in some paths.
- **Study notes:** Understand `collectAddends` flattening rules (`Iadd`, constants, extend nodes) and how leftovers are materialized via `addConstToReg64`/`addRegToReg64Ext`.

### `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/isa/arm64/machine.go`
- **Purpose:** Core machine backend state and orchestration: block/instruction list management, lowering lifecycle, regalloc integration hooks, label/offset resolution.
- **Important symbols/config:** `machine` struct state, block lifecycle (`StartBlock/EndBlock`), `FlushPendingInstructions`, `resolveRelativeAddresses`, conditional-branch trampoline insertion, stack-size helpers.
- **Dependencies:** backend compiler interface, regalloc allocator, SSA CFG (`BasicBlock`, dominator/loop data indirectly), pools/queues from `wazevoapi`.
- **Integration role:** Central coordinator connecting lowering output to final encoded control-flow-correct instruction stream with resolved branch/table offsets and metadata.
- **Risks:** Multi-pass relocation/trampoline insertion can be fragile in very large CFGs; hard size limits for branch ranges panic on extreme functions; correctness depends on strict reset discipline across pooled mutable objects.
- **Study notes:** Read `resolveRelativeAddresses` end-to-end first; it explains label offsets, cond-branch patching, trampolines, and br-table target rewrites.

### `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/isa/arm64/machine_pro_epi_logue.go`
- **Purpose:** Post-regalloc frame materialization: prologue/epilogue insertion, stack-bounds checks, clobbered-reg save/restore, and stack-grow call sequence generation.
- **Important symbols/config:** `setupPrologue`, `setupEpilogueAfter`, `insertStackBoundsCheck`, `CompileStackGrowCallSequence`, `saveRequiredRegs`.
- **Dependencies:** `currentABI` stack sizing, `wazevoapi` execution-context offsets/exit codes, register definitions (`sp`, `lr`, argument regs).
- **Integration role:** Finalizes runtime calling/stack contract after RA decides spills/clobbers; ensures unwindable frame format and stack-growth fallback path.
- **Risks:** Very strict layout/alignment invariants (16-byte) shared with unwind logic; misuse of reserved temporaries in prologue paths could break if assumptions change; multiple TODOs note missed pair load/store optimizations.
- **Study notes:** Cross-read with `unwind_stack.go`; frame slots (`frame_size`, return address, size_of_arg_ret`) must stay exactly consistent.

### `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/isa/arm64/machine_regalloc.go`
- **Purpose:** Adapter between generic regalloc framework and ARM64 machine/instruction model, including spill/reload/move/swap insertion.
- **Important symbols/config:** `regAllocFn` iterator and CFG methods, `swap`, `insertStoreRegisterAt`, `insertReloadRegisterAt`, `lastInstrForInsertion`.
- **Dependencies:** SSA builder queries (idom/LCA/loop forest), `regalloc` interfaces, machine spill-slot/address-mode helpers.
- **Integration role:** Supplies CFG/instruction traversal to allocator and mutates instruction stream with concrete spill/reload/copy mechanics.
- **Risks:** Iterator only considers `addedBeforeRegAlloc` instructions, so phase-order assumptions are critical; float swap fallback without temp uses temporary spill dance and is sensitive to ordering.
- **Study notes:** Verify how spill offsets come from `getVRegSpillSlotOffsetFromSP` and how insertion points avoid breaking block terminators.

### `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/isa/arm64/machine_relocation.go`
- **Purpose:** Final call relocation handling and trampoline-island generation for out-of-range direct branches.
- **Important symbols/config:** branch range constants, `CallTrampolineIslandInfo`, `ResolveRelocations`, `encodeCallTrampolineIsland`, `searchTrampolineIsland`.
- **Dependencies:** relocation records from backend, executable byte buffer, ARM64 encoders (`encodeUnconditionalBranch`, `encodeAdr`, load/store encoders), binary little-endian writes.
- **Integration role:** Ensures all call sites are patchable within ARM64 branch limits, using per-island trampoline stubs when needed.
- **Risks:** Hard caps (`maxNumFunctions`, function size assumptions); panics if trampoline placement invariants fail or binary exceeds 32-bit diff for trampoline data.
- **Study notes:** Trampoline stub is `adr + ldrsw + add + br + imm32`; imported functions are intentionally excluded from island indexing.

### `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/isa/arm64/reg.go`
- **Purpose:** ARM64 register universe and formatting/encoding metadata for real and virtual registers.
- **Important symbols/config:** real-reg enums (`x0..x30`, `v0..v31`, `xzr`, `sp`), canonical VRegs (`tmpRegVReg`, `lrVReg`, etc.), `formatVRegSized`, `regNumberInEncoding`.
- **Dependencies:** `regalloc` register types and real-reg representation.
- **Integration role:** Shared low-level registry used by lowering, encoding, regalloc, debugging formatting, and relocation trampoline assembly.
- **Risks:** `tmpRegVReg` is globally special and reused in many phases; accidental use conflicts can corrupt generated code. Formatting/size mismatch triggers panics by design.
- **Study notes:** Track integer vs vector register-size conventions carefully; same physical register names are size-projected by instruction context.

### `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/isa/arm64/unwind_stack.go`
- **Purpose:** Runtime stack-frame unwinding and Go-call stack view reconstruction based on this backend’s custom frame layout.
- **Important symbols/config:** `UnwindStack`, `GoCallStackView`, frame decoding order (`frame_size` -> `retAddr` -> `size_of_arg_ret`).
- **Dependencies:** `encoding/binary`, `unsafe`/`reflect` slice-header reinterpretation, `wasmdebug.MaxFrames`.
- **Integration role:** Consumer of prologue/epilogue contract for debugging/stack traces and host-call frame inspection.
- **Risks:** Unsafe memory re-interpretation with minimal bounds/consistency checks; any frame-layout drift in prologue/epilogue will silently break unwinding.
- **Study notes:** Treat this as a contract test target for frame format changes; pair every layout adjustment with unwind validation.

