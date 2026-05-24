# Research: sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/isa/arm64/abi_entry_preamble.go

Source group: `group-028996-2fa03e2f8fd5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `.../arm64/abi.go`
- **Purpose:** Defines arm64 ABI behavior for wazero’s backend: register sets, arg/return lowering, call/tail-call lowering, and stack/address-mode handling.
- **Important symbols/configuration:** `intParamResultRegs`, `floatParamResultRegs`, global `regInfo`, `LowerParams`, `LowerReturns`, `prepareCall`, `lowerCall`, `lowerTailCall`, `resolveAddressModeForOffset`.
- **Dependencies:** `backend.FunctionABI`, `regalloc.RegisterInfo`, SSA types/opcodes, machine instruction builders (`asULoad`, `asStore`, `asCall*`).
- **Integration role:** Core bridge from SSA values to concrete arm64 call/return convention, including deferred stack-offset resolution (`unresolvedAddressModes`) and call-frame sizing (`maxRequiredStackSizeForCalls`).
- **Risks:** Heavy reliance on later-phase offset patching; wrong `argStackOffset/retStackOffset` propagation can silently corrupt args/results. Tail-call is intentionally limited to register-only arg passing.
- **Study notes:** Track reverse-order return lowering (avoids overwrite hazards) and fallback to reg+reg address mode when immediates don’t fit.

## FILE: `.../arm64/abi_entry_arm64.go`
- **Purpose:** Declares assembly entry stubs used to jump from Go into generated machine code and resume after stack growth.
- **Important symbols/configuration:** `entrypoint`, `afterGoFunctionCallEntrypoint` function signatures.
- **Dependencies:** Implementations in `abi_entry_arm64.s`.
- **Integration role:** ABI contract between Go runtime-facing code and generated arm64 backend code.
- **Risks:** Signature/offset mismatches with assembly argument layout are high-impact.
- **Study notes:** Verify exact argument ordering and widths against assembly offsets.

## FILE: `.../arm64/abi_entry_arm64.s`
- **Purpose:** Implements low-level Go assembly trampolines for entering generated code and restoring state after Go function call stack handling.
- **Important symbols/configuration:** `TEXT ·entrypoint`, `TEXT ·afterGoFunctionCallEntrypoint`, use of `R0/R1/R19/R24/R26/R27`.
- **Dependencies:** Go assembler ABI, execution-context memory layout expected by Go/arm64 backend.
- **Integration role:** Actual CPU register setup before jumping into JIT code; captures/restores FP/SP/LR into execution context.
- **Risks:** Typo-like name inconsistencies (`functionExectuable`, `paramResultSlicePtr`) and comment offset labeling drift can confuse maintenance. Any offset mistake breaks control flow.
- **Study notes:** Confirm stored execution-context offsets match `wazevoapi.ExecutionContextOffset*` constants.

## FILE: `.../arm64/abi_entry_preamble.go`
- **Purpose:** Builds machine-code preamble/epilogue that adapts Go-call ABI to wasm function ABI for entry execution.
- **Important symbols/configuration:** `CompileEntryPreamble`, `constructEntryPreamble`, `goEntryPreamblePassArg`, `goEntryPreamblePassResult`, fixed register roles (`x19/x20/x24/x25/x26`).
- **Dependencies:** `backend.FunctionABI.Init`, SSA types, `wazevoapi` execution-context offsets, instruction/address-mode builders.
- **Integration role:** Performs argument marshaling from `[]uint64`, invokes target executable indirectly, writes results back, and restores Go-side FP/SP/LR.
- **Risks:** Stack offset math (`-stackSlotSize`, `abi.ArgStackSize-stackSlotSize`) is subtle; v128 special-case stride (`16`) must stay consistent with slice layout assumptions.
- **Study notes:** Understand why param/result slice pointer may be copied (`x25`) when both arg and ret marshaling are needed.

## FILE: `.../arm64/abi_go_call.go`
- **Purpose:** Generates trampoline for calling Go functions from JIT code, including save/restore, argument packing, exit sequencing, and return unpacking.
- **Important symbols/configuration:** `CompileGoFunctionTrampoline`, `calleeSavedRegistersSorted`, `saveRegistersInExecutionContext`, `setExitCode`, `storeReturnAddressAndExit`.
- **Dependencies:** `backend.GoFunctionCallRequiredStackSize`, `FunctionABI`, `wazevoapi` execution-context offsets/exit codes, stack-bound checks and helper methods on `machine`.
- **Integration role:** Critical bidirectional call boundary between wasm/JIT execution and Go host functions.
- **Risks:** Complex stack layout choreography (multiple phases of SP movement) is error-prone; must preserve 16-byte alignment and restore LR/SP/FP exactly.
- **Study notes:** Trace two stack domains separately: original wasm-call frame slots vs temporary Go-call arg/ret slice region.

## FILE: `.../arm64/cond.go`
- **Purpose:** Encodes condition abstraction for branching (register-zero/nonzero and NZCV-flag based conditions) and maps SSA compare conditions to arm64 flags.
- **Important symbols/configuration:** `cond`, `condKind*`, `condFlag`, `invert`, `condFlagFromSSAIntegerCmpCond`, `condFlagFromSSAFloatCmpCond`.
- **Dependencies:** SSA compare enums, regalloc VRegs.
- **Integration role:** Shared semantic layer used by branch lowering/encoding and regalloc use tracking for conditional branches.
- **Risks:** Float comparison mapping depends on ARM FP flag semantics; NaN/unordered handling must remain consistent with wasm semantics.
- **Study notes:** The `cond` bit-packing (low 2 bits as kind) is central to how register-based and flag-based branches share one field.

## FILE: `.../arm64/instr.go`
- **Purpose:** Defines the backend’s arm64 instruction IR: structure, kinds, def/use behavior for regalloc, constructors, formatting, and opcode enums.
- **Important symbols/configuration:** `instruction`, `instructionKind`, `defKinds/useKinds`, `Defs/Uses/Assign*`, many `as*` constructors, `size()`, `String()`.
- **Dependencies:** `backend.ABIInfoFromUint64`, `regalloc`, `ssa`, `wazevoapi.PtrFromUintptr`, unsafe pointer packing for address modes.
- **Integration role:** Central abstraction between lowering and binary encoding; also drives register allocator liveness/rewrites.
- **Risks:** Packed metadata in `u1/u2` and `unsafe` pointer storage are fragile; mismatch in `defKinds/useKinds` vs new instruction kinds can cause allocator bugs.
- **Study notes:** Pay special attention to rewrite semantics (`vecRRRRewrite`, `useKindRDRewrite`) and call def/use modeling via ABI-encoded counts.

## FILE: `.../arm64/instr_encoding.go`
- **Purpose:** Encodes instruction IR into arm64 machine words, including branch relocation stubs, SIMD encoders, atomics, and exit sequences.
- **Important symbols/configuration:** `Encode`, `instruction.encode`, `encodeLoadOrStore`, `encodeVecRRR`, `encodeExitSequence`, `encodeUnconditionalBranch*`, `encodeAtomic*`.
- **Dependencies:** `backend.Compiler` emit/relocation APIs, `wazevoapi` debug toggles and offsets, register number mappings, address-mode kinds.
- **Integration role:** Final backend emission stage after lowering/regalloc/address resolution.
- **Risks:** Many `panic("BUG"/"TODO")` paths for illegal combos; encoder correctness relies on prior validation. Immediate scaling/alignment mistakes can generate invalid code.
- **Study notes:** `exitSequence` is fixed-size by design (`exitSequenceSize`); this invariant is used elsewhere (e.g., return-address calculation).

## FILE: `.../arm64/lower_constant.go`
- **Purpose:** Lowers SSA constants into efficient arm64 sequences (MOVZ/MOVN/MOVK, bitmask-immediate ORR, literal FP loads).
- **Important symbols/configuration:** `insertLoadConstant`, `lowerConstantI32`, `lowerConstantI64`, `isBitMaskImmediate`, `load64bitConst`, `InsertLoadConstantBlockArg`.
- **Dependencies:** SSA types, regalloc VRegs, instruction constructors; logic mirrors Go assembler heuristics.
- **Integration role:** Used broadly by param/return lowering, call prep, and constant SSA instruction lowering.
- **Risks:** Constant-shape heuristics are dense; any mistake yields wrong immediates silently. Non-I/F scalar types currently panic (`TODO`) in some paths.
- **Study notes:** Compare with referenced Go assembler algorithms to validate edge cases (all-ones/all-zeros, 16-bit lane patterns, inverted constants).

