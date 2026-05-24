# Research: sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/isa/amd64/abi_entry_preamble.go

Source group: `group-033999-429ff6d9d59b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `abi.go`
- **Purpose:** Defines the AMD64 ABI contract used by Wazevo machine lowering: argument/result register order, allocatable/caller/callee-saved sets, and stack-slot load/store behavior for params and returns.
- **Important symbols/config:** `intArgResultRegs`, `floatArgResultRegs`, `regInfo`, `ArgsResultsRegs`, `LowerParams`, `LowerReturns`, `LowerReturn`.
- **Dependencies:** `backend` ABI types (`FunctionABI`, `ABIArgKind*`), `regalloc` register model, `ssa` value/types.
- **Integration role:** Core glue between SSA values and concrete machine locations; used before/after regalloc and during call boundary lowering.
- **Risks:** Stack slot addressing is hardcoded relative to `RBP` with `+16` conventions; any prologue/frame-layout change can silently corrupt args/rets. Type switch panics on unsupported types.
- **Study notes:** `LowerReturns` intentionally lowers float returns first, then int, to avoid temp register clobbering when inlining constants.

### `abi_entry_amd64.go`
- **Purpose:** Declares Go-assembly entry stubs used to jump into generated machine code and resume after Go-side stack growth.
- **Important symbols/config:** `entrypoint(...)`, `afterGoFunctionCallEntrypoint(...)` function signatures only (no Go body).
- **Dependencies:** Matched by symbol name and calling convention to `abi_entry_amd64.s`.
- **Integration role:** Boundary layer between Go runtime ABI and JIT-generated ABI.
- **Risks:** Signature/offset drift against assembly implementation is high impact and not type-safe at runtime.
- **Study notes:** Comments indicate these implement `wazevo` entrypoint interfaces; behavior details live in other package comments.

### `abi_entry_amd64.s`
- **Purpose:** Implements low-level entry trampolines in Go asm to seed specific registers and jump into JIT code.
- **Important symbols/config:** `TEXT ·entrypoint`, `TEXT ·afterGoFunctionCallEntrypoint`, register setup (`AX`, `BX`, `R12`, `R13`, `R14`) and saved original `BP/SP` into execution context offsets.
- **Dependencies:** Go assembler ABI (`FP` offsets), execution-context layout constants (commented offsets `16`, `24`), and preamble expectations in Go code.
- **Integration role:** Hands off control from Go stack ABI to backend’s custom register/stack protocol; resumes after stack growth callback.
- **Risks:** Offset constants are numeric in asm; mismatch with `wazevoapi` struct layout is dangerous. Parameter-name typos in asm operands increase maintenance risk even if offsets are correct.
- **Study notes:** Explicit warning about setting `BP` before `SP` reflects Go asm `FP` expansion semantics.

### `abi_entry_preamble.go`
- **Purpose:** Builds machine-code preamble that runs before compiled Wasm function: swaps stacks, marshals params/results via slice memory, calls function body, restores host frame.
- **Important symbols/config:** fixed VRegs (`executionContextPtrReg`, `savedExecutionContextPtr`, `paramResultSlicePtr`, `goAllocatedStackPtr`, `functionExecutable`, temps), `CompileEntryPreamble`, `compileEntryPreamble`, `goEntryPreamblePassArg`, `goEntryPreamblePassResult`.
- **Dependencies:** `backend.FunctionABI`, `ssa.Signature`/types, `wazevoapi` execution-context offsets, instruction builders.
- **Integration role:** Entry bridge for host->JIT calls, including argument normalization (64-bit slots; V128 as 16 bytes) and epilogue result extraction.
- **Risks:** Strong coupling to register assignments from assembly entrypoint; any mismatch breaks execution. Stack alignment and offset math are correctness-critical.
- **Study notes:** Zeroing `RBP` before indirect call helps unwind/stack-growth termination detection.

### `abi_go_call.go`
- **Purpose:** Emits trampolines for JIT->Go function calls and stack-growth exits, including register save/restore and stack-bounds checks.
- **Important symbols/config:** `calleeSavedVRegs`, `stackGrowSaveVRegs`, `CompileGoFunctionTrampoline`, `CompileStackGrowCallSequence`, `insertStackBoundsCheck`, `saveRegistersInExecutionContext`, `storeReturnAddressAndExit`.
- **Dependencies:** `backend` ABI+stack-size helpers, `ssa.Signature`, `wazevoapi` offsets/exit codes, core instruction builders.
- **Integration role:** Central runtime escape path from generated code back to Go world for host calls and grow-stack handling.
- **Risks:** Many hand-managed stack transitions and execution-context writes; subtle ordering bugs can corrupt return path. Special handling for result register overlap with `RAX` (exec ctx) is fragile but necessary.
- **Study notes:** Uses execution context as spill area for full register snapshots (16-byte slots per reg, even GPRs) to simplify restore logic.

### `cond.go`
- **Purpose:** Defines internal condition-code enum and mappings from SSA integer/float compare conditions to x86 condition codes.
- **Important symbols/config:** `type cond`, constants (`condZ`, `condNBE`, etc.), `condFromSSAIntCmpCond`, `condFromSSAFloatCmpCond`, `invert`, `encoding`.
- **Dependencies:** `ssa.IntegerCmpCond`, `ssa.FloatCmpCond`.
- **Integration role:** Shared by lowering and encoding for branches, conditional moves, and setcc.
- **Risks:** Float mapping intentionally panics for conditions requiring NaN-special handling (`eq`, `ne`, `<`, `<=`), so callers must route those cases elsewhere.
- **Study notes:** `invert` offers canonical opposite condition generation used for control-flow simplification.

### `ext.go`
- **Purpose:** Encodes extension modes used by `movzx/movsx` lowering and assembly rendering.
- **Important symbols/config:** `type extMode`, constants `extModeBL/BQ/WL/WQ/LQ`, `String`.
- **Dependencies:** Consumed by instruction construction/encoding code.
- **Integration role:** Small but central typing primitive for integer width conversion instructions.
- **Risks:** Invalid mode panics; correctness depends on callers selecting sign/zero extension appropriately.
- **Study notes:** `extModeLQ` maps to special x86 behavior (often plain `movl` for zero-extend semantics).

### `instr.go`
- **Purpose:** Defines backend instruction IR node, opcodes, textual formatting, regalloc `Uses/Defs/Assign*` hooks, and constructor helpers (`as*` methods).
- **Important symbols/config:** `instruction` struct, `instructionKind`, large opcode enums (`sseOpcode`, `cmpPred`), `defKinds`, `useKinds`, `String`, `IsCopy`, `linkInstr`.
- **Dependencies:** `backend` ABI info packing/unpacking for call def/use sets, `regalloc` interfaces, `ssa` metadata.
- **Integration role:** Core internal representation between SSA lowering and binary encoding; also the contract boundary with register allocator.
- **Risks:** Large hand-maintained switch tables (`String`, `Uses`, `Defs`, `AssignUse`, `defKinds/useKinds`) can drift. Multiple `panic("BUG")` paths indicate strict invariants and low tolerance for inconsistent instruction state.
- **Study notes:** Call instructions encode ABI register counts in `u2`; regalloc derives implicit arg/result clobbers from that packed metadata.

### `instr_encoding.go`
- **Purpose:** Encodes each internal instruction into AMD64 machine bytes, including ModRM/SIB/REX logic, prefixes, relocations, and label-resolution placeholders.
- **Important symbols/config:** `instruction.encode`, helpers (`encodeRegMem`, `encodeEncMem`, `encodeRet`), `rexInfo`, `legacyPrefixes`, `regEncodings`, sign-extension helpers.
- **Dependencies:** `backend.Compiler` byte emitter/relocation API, `ssa.FuncRef`, `wazevoapi` for exit-sequence offsets.
- **Integration role:** Final lowering stage from instruction IR to executable code buffer.
- **Risks:** Very large opcode mapping surface with many manual encodings; high chance of edge-case bugs (REX forcing for high-byte regs, RIP-relative patching, imm8/imm32 choices). Several instruction kinds still `panic("TODO")`.
- **Study notes:** `exitSequence` is encoded inline as restore-`RBP/RSP` + `ret`, reusing a preallocated amode operand for efficiency.

### `lower_constant.go`
- **Purpose:** Lowers SSA constant instructions into machine instructions and vregs.
- **Important symbols/config:** `lowerConstant`, `InsertLoadConstantBlockArg`, `insertLoadConstant`, `lowerFconst`, `lowerIconst`.
- **Dependencies:** `ssa` constant/value typing, `regalloc` vreg allocation, instruction constructors.
- **Integration role:** Shared constant materialization path used during general lowering and block-arg setup.
- **Risks:** Supports only scalar int/float constants; unsupported types panic. Non-64-bit values are masked manually, so type-bit correctness matters upstream.
- **Study notes:** Zero constants use `asZeros` (`xor reg,reg`/`pxor`) for compact encoding and dependency breaking.

### `lower_mem.go`
- **Purpose:** Lowers SSA pointer arithmetic patterns into x86 addressing modes (`base + index<<shift + disp`) to reduce extra ALU instructions.
- **Important symbols/config:** `lowerToAddressMode`, `lowerAddendsToAmode`, `lowerAddend`, `lowerAddendFromInstr`, `addendsMatchOpcodes`, `addend` struct.
- **Dependencies:** SSA def-use matcher (`MatchInstrOneOf`), opcode set (`Iadd`, extends, `Iconst`, `Ishl`), backend/regalloc types, amode constructors.
- **Integration role:** Memory-op optimization pass inside instruction lowering; directly affects load/store quality and code size.
- **Risks:** Complex signed/unsigned offset handling and 32-bit sign-extension edge cases; fallback temp-register materialization paths can hide performance regressions. Strict assumptions (`panic("invalid input")`) rely on caller invariants.
- **Study notes:** Has explicit special-case for `offsetBase` with MSB set because x86 displacement is sign-extended, while IR offset semantics are unsigned.

