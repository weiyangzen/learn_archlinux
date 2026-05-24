# Research: sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/isa/amd64/abi_entry_preamble.go

Source group: `group-028994-02a1a59c75e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/isa/amd64/abi.go`
- **Purpose:** Defines amd64 ABI register policy for wazevo, and lowers function params/returns between SSA values, machine regs, and ABI stack slots.
- **Important symbols/config:** `intArgResultRegs`, `floatArgResultRegs`, `regInfo` (`AllocatableRegisters`, caller/callee-saved sets, `RealRegToVReg`, `RealRegType`), `LowerParams`, `LowerReturns`, `LowerReturn`.
- **Dependencies:** `backend` ABI types (`FunctionABI`, `ABIArgKind*`), `regalloc` register model, `ssa` value/type metadata.
- **Integration role:** Core bridge from SSA calling convention decisions to concrete move/load/store instructions used by codegen and regalloc.
- **Risks:** Stack-slot addressing is offset-sensitive (`+16` for caller RBP/return address; return stack uses `ArgStackSize + 16 + r.Offset`), so any frame-layout drift breaks interop.
- **Study notes:** Returns are lowered in two passes (float then int) to avoid temp/register clobbering when constants are inlined.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/isa/amd64/abi_entry_amd64.go`
- **Purpose:** Declares assembly entry trampolines used to jump into generated native code and resume after Go-side stack growth.
- **Important symbols/config:** `entrypoint(...)`, `afterGoFunctionCallEntrypoint(...)`.
- **Dependencies:** Go assembler implementation in paired `.s` file; external `wazevo.entrypoint` contract.
- **Integration role:** Type-safe Go declarations for low-level transition points between Go runtime and generated code.
- **Risks:** Signature and register-passing assumptions must stay synchronized with `abi_entry_amd64.s`.
- **Study notes:** No implementation logic here; all semantics come from comments + assembly.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/isa/amd64/abi_entry_amd64.s`
- **Purpose:** Implements low-level entry thunks that set required registers/frame state and jump into machine code.
- **Important symbols/config:** `TEXT ·entrypoint`, `TEXT ·afterGoFunctionCallEntrypoint`, register assignments (`AX` exec ctx, `BX` module ctx, `R12` param/result slice, `R13` Go stack ptr, `R14` function entry), execution-context offsets `16/24`.
- **Dependencies:** Plan9 Go asm ABI, offsets matching `wazevoapi.ExecutionContext*`, preamble assumptions in `abi_entry_preamble.go`.
- **Integration role:** First and last glue layer around JIT code when entering from Go and after stack-grow callbacks.
- **Risks:** Hard-coded offsets and strict SP/BP ordering rule are correctness-critical; naming typos in operand labels reduce maintainability even if offsets are correct.
- **Study notes:** `NOSPLIT|NOFRAME` indicates this code must avoid runtime stack checks/prologues.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/isa/amd64/abi_entry_preamble.go`
- **Purpose:** Builds/encodes the generated entry preamble that marshals params from Go slice form into ABI locations, calls compiled function, then marshals results back.
- **Important symbols/config:** fixed vreg assignments (`executionContextPtrReg`, `savedExecutionContextPtr`, `paramResultSlicePtr`, `goAllocatedStackPtr`, `functionExecutable`, temps), `CompileEntryPreamble`, `goEntryPreamblePassArg`, `goEntryPreamblePassResult`, save/restore original SP/BP helpers.
- **Dependencies:** `backend.FunctionABI`, `ssa.Signature`, `regalloc`, `wazevoapi` execution-context offsets.
- **Integration role:** Canonical call boundary for entering wasm-compiled code from host Go path.
- **Risks:** Register contract must exactly match assembly thunk; stack-slot sizing/alignment and v128 16-byte stepping must remain consistent with slice layout.
- **Study notes:** Preamble zeroes `RBP` before call to aid unwind/stack-growth end-of-stack detection.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/isa/amd64/abi_go_call.go`
- **Purpose:** Emits trampolines for calling back into Go functions from generated code, including stack-bounds checks, exit sequencing, register save/restore, and result reloading.
- **Important symbols/config:** `calleeSavedVRegs`, `CompileGoFunctionTrampoline`, `CompileStackGrowCallSequence`, `stackGrowSaveVRegs`, `insertStackBoundsCheck`, `storeReturnAddressAndExit`.
- **Dependencies:** `backend.GoFunctionCallRequiredStackSize`, `wazevoapi` offsets/exit codes, ABI metadata from `FunctionABI`, instruction builders.
- **Integration role:** Main outbound boundary from wasm JIT to Go host functions and stack-growth runtime path.
- **Risks:** High complexity and many coupled invariants (saved-reg ordering, slice-size push/pop, overlap handling when a return register equals exec-ctx register, branch wiring in bounds checks).
- **Study notes:** Special-case `argOverlapWithExecCtxOffset` avoids clobbering `%rax` exec-context pointer before restore sequence finishes.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/isa/amd64/cond.go`
- **Purpose:** Defines internal condition-code enum and mappings from SSA integer/float compare conditions.
- **Important symbols/config:** `cond` constants, `condFromSSAIntCmpCond`, `condFromSSAFloatCmpCond`, `invert`, `encoding`.
- **Dependencies:** `ssa.IntegerCmpCond`, `ssa.FloatCmpCond`.
- **Integration role:** Shared condition abstraction for branch/setcc/cmov lowering and encoding.
- **Risks:** Float mappings intentionally panic for cases requiring unordered/NaN-special handling; callers must route those paths elsewhere.
- **Study notes:** `cond` values are chosen to match x86 condition encoding bytes.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/isa/amd64/ext.go`
- **Purpose:** Defines extension-mode enum used by `movzx`/`movsx` lowering and encoding.
- **Important symbols/config:** `extMode` (`BL`, `BQ`, `WL`, `WQ`, `LQ`), `String()`.
- **Dependencies:** Used by instruction constructors/encoder in `instr.go` and `instr_encoding.go`.
- **Integration role:** Small but central typed control over signed/unsigned width extension behavior.
- **Risks:** Invalid mode panics; relies on lowering correctness.
- **Study notes:** `LQ` represents 32->64 behavior (explicit for model clarity, even when ISA can rely on implicit zero-extension rules).

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/isa/amd64/instr.go`
- **Purpose:** Core IR for amd64 machine instructions, including textual formatting, regalloc use/def modeling, and builder APIs.
- **Important symbols/config:** `instruction` struct fields (`op1/op2/u1/u2/b1`), `instructionKind` enum, `Defs/Uses/AssignUse/AssignDef`, `IsCopy`, large opcode enums (`sseOpcode`, `cmpPred`, shift/unary/ALU opcodes), `defKinds` and `useKinds` tables.
- **Dependencies:** `backend` ABI info packing for call uses/defs, `regalloc` interfaces, `ssa` function refs/source offsets.
- **Integration role:** Central contract between lowering, register allocation, debug printing, and binary encoding.
- **Risks:** Table-driven use/def metadata must stay perfectly aligned with instruction semantics; mismatch can create silent miscompilations.
- **Study notes:** Several complex pseudo-instructions (`fcvt*Sequence`, `idivRemSequence`, `xmmCMov`) are represented structurally and lowered/encoded in later stages.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/isa/amd64/instr_encoding.go`
- **Purpose:** Encodes `instruction` IR into x86-64 machine bytes, including REX/legacy prefixes, ModRM/SIB, relocations, and label-resolution placeholders.
- **Important symbols/config:** `instruction.encode`, helpers (`encodeRegReg`, `encodeRegMem`, `encodeEncMem`, `encodeLoad64`, `encodeRet`), `rexInfo`, `regEncodings`, `legacyPrefixes`, immediate-fit helpers.
- **Dependencies:** `backend.Compiler` emitter API, `ssa` reloc targets, `wazevoapi` offsets for `exitSequence`, addressing modes from `amode`.
- **Integration role:** Final backend stage turning lowered + allocated instruction list into executable code.
- **Risks:** Very high bug surface in encoding corner cases (REX-for-byte regs, rbp/r13 displacement rules, rip-relative fixups, opcode/prefix selection); several instruction kinds still `TODO` panic if reached.
- **Study notes:** `zeros` self-rewrites into `xor`/`pxor` at encode time, simplifying upstream lowering while preserving correct dataflow model.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/isa/amd64/lower_constant.go`
- **Purpose:** Lowers SSA constants into machine instructions and virtual registers.
- **Important symbols/config:** `lowerConstant`, `InsertLoadConstantBlockArg`, `insertLoadConstant`, `lowerFconst`, `lowerIconst`.
- **Dependencies:** `ssa` type/constant model, `regalloc` vreg allocation, instruction constructors (`asImm`, `asZeros`, `asGprToXmm`).
- **Integration role:** Shared constant materialization path for normal SSA defs and block arguments.
- **Risks:** Non-int/non-float constants panic; float constants use integer temp + move-to-XMM path, so relies on correct width handling.
- **Study notes:** Zero constants are optimized to `zeros` pseudo-op (later encoded as xor/pxor), avoiding immediate loads.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/isa/amd64/lower_mem.go`
- **Purpose:** Converts SSA pointer arithmetic into efficient x86 addressing modes (`base + index*scale + disp`) for loads/stores.
- **Important symbols/config:** `lowerToAddressMode`, `lowerAddendsToAmode`, `lowerAddend`, `lowerAddendFromInstr`, `addend` struct, recognized opcodes in `addendsMatchOpcodes`.
- **Dependencies:** SSA def-use inspection via `backend.SSAValueDefinition`, `ssa` opcodes/types, amode constructors, constant lowering helpers.
- **Integration role:** Key memory-access lowering optimization, reducing explicit arithmetic instructions by folding into addressing modes.
- **Risks:** Subtle signed/unsigned offset semantics and 32-bit sign-extension behavior can be easy to regress; special-case for `offsetBase` high bit exists specifically for correctness.
- **Study notes:** If both addends are shifted regs, one shift is materialized explicitly since x86 addressing allows only one scaled index register.

