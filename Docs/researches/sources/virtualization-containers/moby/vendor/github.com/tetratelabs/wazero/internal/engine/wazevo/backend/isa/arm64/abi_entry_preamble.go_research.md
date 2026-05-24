# Research: sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/isa/arm64/abi_entry_preamble.go

Source group: `group-034001-850f06bf39a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `abi.go`

- **Purpose**: Defines ARM64 ABI behavior for wazevo lowering: register sets, arg/ret placement, call/tail-call lowering, and stack address mode resolution.
- **Important symbols/config**:
  - `intParamResultRegs`, `floatParamResultRegs`: x0–x7 and v0–v7 for params/results.
  - `regInfo`: allocatable/caller/callee-saved register policy; excludes x18/x28/x27 from allocation.
  - `LowerParams`, `LowerReturns`: marshal SSA args/rets between VRegs, ABI regs, and stack slots.
  - `prepareCall`, `lowerCall`, `lowerTailCall`: caller-side setup and return extraction.
  - `resolveAddressModeForOffset*`: chooses unsigned imm12 / signed imm9 / reg+reg addressing.
- **Dependencies**: `backend.FunctionABI`, `regalloc`, `ssa`, machine helpers (`InsertMove`, `lowerConstantI64`, `allocateInstr`, etc.).
- **Integration role**: Core bridge between SSA-level function signatures and actual ARM64 calling convention, including delayed fixups for stack-space-relative addresses.
- **Risks**:
  - Heavy reliance on deferred address-mode fixups (`unresolvedAddressModes`) can fail if later frame layout logic changes.
  - Tail-call optimization only when `stackSlotSize == 0`; otherwise semantic fallback to normal call.
  - Many `panic("BUG"/"TODO")` paths for unexpected types/modes.
- **Study notes**:
  - Reverse-order return lowering is deliberate to avoid clobbering stack-return values in return regs.
  - `allowTmpRegUse` toggles whether tmp register pressure is introduced during amode materialization.

## `abi_entry_arm64.go`

- **Purpose**: Declares assembly entry stubs used to enter generated code and resume after Go stack growth.
- **Important symbols**:
  - `entrypoint(...)`
  - `afterGoFunctionCallEntrypoint(...)`
- **Dependencies**: Implemented in `abi_entry_arm64.s`; tied to `wazevo.entrypoint`/`afterGoFunctionCallEntrypoint` contracts.
- **Integration role**: Go/asm ABI boundary; these are the external symbols used by runtime glue.
- **Risks**:
  - Signature/order drift between Go declaration and `.s` frame offsets will cause hard-to-debug corruption.
- **Study notes**:
  - Pure declarations: correctness depends entirely on matching assembler argument offsets and register conventions.

## `abi_entry_arm64.s`

- **Purpose**: Assembly stubs that load incoming Go args into expected registers and jump into generated machine code.
- **Important symbols/config**:
  - `TEXT ·entrypoint(SB), NOSPLIT|NOFRAME`
  - `TEXT ·afterGoFunctionCallEntrypoint(SB), NOSPLIT|NOFRAME`
  - Saves/restores FP/SP/LR via execution-context memory.
- **Dependencies**: Offsets encoded directly (`16(R0)`, `24(R0)`, `32(R0)`) must match `wazevoapi.ExecutionContextOffset*`.
- **Integration role**: Performs initial register shuffling and stack pivot into Go-allocated stack before transferring control.
- **Risks**:
  - Parameter name typos (`functionExectuable`, `paramResultSlicePtr`) are harmless for assembly but increase maintenance risk.
  - Comment typo `RO` vs `R0`; could mislead future edits.
  - Any offset mismatch with Go-side struct layout is catastrophic.
- **Study notes**:
  - Uses R27 as temporary because SP cannot be directly stored with `str` form used.

## `abi_entry_preamble.go`

- **Purpose**: Builds generated instruction preamble/epilogue for entering wasm code from Go through the assembly entrypoint contract.
- **Important symbols/config**:
  - Fixed register assignments: `x0` exec ctx, `x19` param/result slice ptr, `x24` target fn ptr, `x26` Go stack ptr.
  - `constructEntryPreamble`: save Go FP/SP/LR, switch SP, marshal args from `[]uint64`, call function, marshal results back, restore context.
  - `goEntryPreamblePassArg`/`goEntryPreamblePassResult`: handle register vs stack ABI args, including `v128` consuming 16 bytes.
- **Dependencies**: `backend.FunctionABI`, `ssa` types, `wazevoapi` execution-context offsets, amode/instr builders.
- **Integration role**: Runtime-safe trampoline generator between Go host call frame and compiled wasm ABI frame.
- **Risks**:
  - Assumes first two ABI args are already in x0/x1 and skips them.
  - Stack-offset math (`-stackSlotSize`, `abi.ArgStackSize-stackSlotSize`) is subtle and fragile.
  - Uses fixed temp regs (`x15/v15`) for stack-pass cases; conflicts would break correctness if conventions change.
- **Study notes**:
  - Copies param/result slice pointer when both many args and rets exist to avoid post-index pointer destruction.

## `abi_go_call.go`

- **Purpose**: Generates trampoline for calling back into Go functions from compiled code, including stack framing, argument packing/unpacking, and exit sequencing.
- **Important symbols/config**:
  - `CompileGoFunctionTrampoline(exitCode, sig, needModuleContextPtr)`
  - `calleeSavedRegistersSorted`: saved/restored around Go call via execution context.
  - Stores frame metadata (`frame_size`, `sliceSize`) as a pair on stack.
  - `setExitCode`, `saveCurrentStackPointer`, `storeReturnAddressAndExit` coordinate return to runtime.
- **Dependencies**: `backend.GoFunctionCallRequiredStackSize`, `wazevoapi` offsets/exit codes, ABI layout, instruction builders.
- **Integration role**: Critical bridge for host-function calls; converts ABI values to Go-style `[]uint64` stack area and back.
- **Risks**:
  - Very high sensitivity to stack layout invariants and 16-byte alignment.
  - Mixed register/stack args/rets require temp registers and precise post-index sequencing.
  - Uses many caller-saved fixed temporaries (`x11/x15/x16/x17/v11`); convention drift is dangerous.
- **Study notes**:
  - `argBegin` shifts by execution context and optionally module context, influencing all packing offsets.

## `cond.go`

- **Purpose**: Encodes branch-condition abstractions used by lowering/encoding for CBZ/CBNZ and flag-based `B.cond`.
- **Important symbols/config**:
  - `cond` bit-packs kind + payload (register or `condFlag`).
  - `condKind*` distinguishes register-zero, register-nonzero, and flags.
  - `condFlag` enum mirrors ARM64 encoding order; includes `invert()`.
  - SSA mappings: `condFlagFromSSAIntegerCmpCond`, `condFlagFromSSAFloatCmpCond`.
- **Dependencies**: `regalloc.VReg`, `ssa` comparison enums.
- **Integration role**: Shared condition representation between IR lowering and final branch emission.
- **Risks**:
  - Mapping correctness is architecture-critical; wrong mapping silently miscompiles comparisons.
  - Float condition mapping is nontrivial (`lt -> mi`, `le -> ls`) and easy to regress.
- **Study notes**:
  - Panics are used for type misuse (e.g., reading register from flag-cond), so misuse surfaces early in debug builds.

## `instr.go`

- **Purpose**: Defines the ARM64 machine-instruction IR: instruction struct, opcode taxonomy, def/use behavior for regalloc, builders, formatting, sizing, and enums for ALU/FPU/SIMD/atomic ops.
- **Important symbols/config**:
  - `instruction{u1,u2,rd,rn,rm,kind}`: compact union-like storage.
  - `instructionKind` enum (large surface including pseudo ops like `exitSequence`, `loadConstBlockArg`, `emitSourceOffsetInfo`).
  - `defKinds`/`useKinds` tables drive `Defs()`, `Uses()`, `AssignUse/Def`.
  - Extensive `as*` constructors and `String()` disassembly-like rendering.
  - `size()` handles variable-size pseudo instructions (`exitSequence`, FP literal loads, br-table sequence).
- **Dependencies**: `backend` ABI packing helpers, `regalloc`, `ssa`, `wazevoapi` pointer conversion.
- **Integration role**: Central contract between lowering, regalloc, branch resolution, and binary encoding.
- **Risks**:
  - Table-driven def/use must stay synchronized with opcode additions; drift causes allocator corruption.
  - Unsafe pointer packing for address modes (`setAmode/getAmode`) assumes stable object lifetime.
  - Some paths marked `TODO`/panic, especially rarer vector/FP variants.
- **Study notes**:
  - `vecRRRRewrite` is a key special case where destination is treated as a use for destructive ops (e.g., `bsl`).

## `instr_encoding.go`

- **Purpose**: Converts instruction IR into ARM64 machine code, including relocation placeholders, literal-constant sequences, branch-table emission, and low-level bit encoders.
- **Important symbols/config**:
  - `Encode` + `instruction.encode`: per-opcode emission dispatch.
  - `encodeExitSequence`: fixed-size runtime exit/restore stub.
  - `encodeLoadOrStore`, `encodeAlu*`, SIMD encoders (`encodeVecRRR`, etc.), atomic encoders.
  - `dummyInstruction` and `wazevoapi.PrintMachineCodeHexPerFunctionDisassemblable` for disassembly-friendly padding.
- **Dependencies**: `backend.Compiler` emit/relocation APIs, reg mapping tables, address modes, `wazevoapi` offsets.
- **Integration role**: Final backend stage before executable bytes; enforces many architectural encoding constraints via panics.
- **Risks**:
  - Many strict preconditions (`imm` alignment/range, arrangement validity); wrong lowering surfaces as panic.
  - `encodeAdr` bit assembly appears subtle and deserves extra verification due to precedence-heavy expression.
  - Comment/code mismatch in `exitSequenceSize` annotation (“5 instructions” vs constant based on 6 slots) may confuse maintenance.
- **Study notes**:
  - Tail calls are relocated similarly to direct calls but emitted as non-linking branch placeholders.

## `lower_constant.go`

- **Purpose**: Lowers SSA constants into efficient ARM64 instruction sequences (MOVZ/MOVN/MOVK, ORR bitmask immediate, FP literal loads).
- **Important symbols/config**:
  - `insertLoadConstant` dispatch by SSA type.
  - `lowerConstantI32`, `lowerConstantI64`, `load64bitConst`: choose minimal instruction sequence.
  - `isBitMaskImmediate`, `const16bitAligned`, `sequenceOfSetbits`: decision helpers matching ARM64 immediate forms.
  - `InsertLoadConstantBlockArg` + `lowerLoadConstantBlockArgAfterRegAlloc`: deferred lowering support.
- **Dependencies**: `ssa.Type`, regalloc VRegs, instruction builders from `instr.go`.
- **Integration role**: Performance-critical micro-optimization layer used throughout lowering/call setup.
- **Risks**:
  - Bitmask/immediate detection logic is intricate; subtle bugs cause wrong constants.
  - Type masking (`valType.Bits() < 64`) is essential; removal could leak sign/upper-bit garbage.
  - `TODO` panic for unsupported types beyond current scalar FP/int handling.
- **Study notes**:
  - Logic intentionally tracks Go assembler strategies for parity and instruction-count quality.

