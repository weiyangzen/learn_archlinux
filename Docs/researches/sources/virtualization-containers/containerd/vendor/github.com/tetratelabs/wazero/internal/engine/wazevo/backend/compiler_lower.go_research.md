# Research: sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/compiler_lower.go

Source group: `group-028993-e9e906fd2632`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/abi.go`
- **Purpose**: Defines backend-level function ABI metadata (`FunctionABI`) and per-arg location descriptors (`ABIArg`) for mapping SSA signatures to register/stack calling convention.
- **Important symbols/config**:
  - `FunctionABI.Init(sig, argResultInts, argResultFloats)` computes arg/ret placements and usage counts.
  - `setABIArgs(...)` assigns each value to `ABIArgKindReg` or `ABIArgKindStack`, with stack slot sizing/alignment rules (8-byte minimum, 16 for 128-bit vectors).
  - `AlignedArgResultStackSlotSize()` aligns combined arg+ret spill area to 16 bytes; panics on `uint32` overflow.
  - `ABIInfoAsUint64()` / `ABIInfoFromUint64()` pack/unpack ABI summary into one `uint64` (4 byte-sized reg counts + 32-bit stack size).
- **Dependencies**: `regalloc` (real/virtual register representation), `ssa` (`Signature`, `Type`), `fmt` for debug strings.
- **Integration role**: Used by compiler/machine to agree on call boundaries (where params/results live), and to cheaply pass ABI summary to lower layers.
- **Risks**:
  - Panics on impossible/bug states (`ABIArgKind.String` default, stack size overflow).
  - Reg-count fields are `byte`; theoretical overflow if counts exceeded 255 (likely impossible on real targets, but not guarded here).
  - Assumes type-class split is only int vs non-int (float/vector path combined for placement logic).
- **Study notes**: Key invariant is deterministic slot assignment order by signature order; any ISA-specific behavior must come from passed register lists, not this file.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/backend.go`
- **Purpose**: Package-level architectural constraint only.
- **Important symbols/config**: Comment states backend must remain free of wasm-specific concepts and not import `internal/wasm`.
- **Dependencies**: None in code; this is a boundary contract.
- **Integration role**: Documents layering: SSA+machine lowering stays generic, wasm semantics must be handled outside.
- **Risks**: Constraint is policy-only here (no compile-time enforcement besides import behavior).
- **Study notes**: Treat this as a design rule for future edits in `backend/*`.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/compiler.go`
- **Purpose**: Core backend compiler orchestration and shared state container (`compiler`) implementing `Compiler` interface.
- **Important symbols/config**:
  - Pipeline: `Compile` runs `Lower -> RegAlloc -> Finalize` with optional debug/determinism hooks via `wazevoapi`.
  - `assignVirtualRegisters()` maps SSA params/results to `regalloc.VReg`, including return-block params.
  - `AllocateVReg()` allocates typed VRegs starting at `VRegIDNonReservedBegin`.
  - Matching helpers `MatchInstr`/`MatchInstrOneOf` enable peephole-style fusion when same group and low refcount.
  - Emission helpers: `EmitByte/4Bytes/8Bytes`, relocation/source-offset tracking.
  - ABI caching: `GetFunctionABI(sig)` memoizes `FunctionABI` by `sig.ID`.
- **Dependencies**: `context`, `fmt`, `regalloc`, `ssa`, `wazevoapi`.
- **Integration role**: Central mediator between SSA builder and ISA `Machine`; machine owns ISA details while compiler owns SSA mappings, ABI cache, and output buffers/metadata.
- **Risks**:
  - Several slices are reused/reset manually; lifecycle mistakes could leak stale state if `Init()` usage is wrong externally.
  - ABI cache indexed by `sig.ID` assumes stable/non-sparse IDs (handles growth, but large IDs can expand slices significantly).
  - Debug/determinism behavior depends on global flags in `wazevoapi`.
- **Study notes**: This file is the control plane; ISA-specific behavior is intentionally delegated to `Machine`.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/compiler_lower.go`
- **Purpose**: Implements lowering phase from SSA blocks/instructions to machine IR calls.
- **Important symbols/config**:
  - `Lower()` sets ABI, starts function lowering, then lowers blocks.
  - `lowerBlocks()` traverses reverse postorder, then links adjacent blocks into one instruction list.
  - `lowerBlock()` handles branch tail extraction first, then reverse instruction walk, special-casing `OpcodeReturn`, then entry param lowering.
  - `lowerBranches()` lowers single/conditional branches, handles jump args including return-block forwarding and critical-edge assertion.
  - `lowerBlockArguments()` implements SSA block-arg move resolution, including overlap detection and temp-register two-phase moves; constants lowered separately.
- **Dependencies**: `regalloc`, `ssa`, and `Machine` methods from interface.
- **Integration role**: Encodes backend lowering discipline and ordering guarantees that ISA machines rely on (flush points, block lifecycle, argument passing protocol).
- **Risks**:
  - Multiple `panic("BUG...")` guard internal invariants (mismatched arg counts, critical-edge assumptions, malformed branch layout).
  - Correctness of overlap detection/reset in `vRegSet` is critical; stale flags would corrupt block-arg moves.
  - Reverse traversal implies machine lowerers must tolerate/expect that order.
- **Study notes**: Block-arg lowering logic is a key correctness hotspot; it effectively implements parallel-copy semantics.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/go_call.go`
- **Purpose**: Computes shared stack scratch size needed for Go-function trampoline-style calls.
- **Important symbols/config**:
  - `GoFunctionCallRequiredStackSize(sig, argBegin)` sums param/result byte needs (from `argBegin` onward for params), enforces minimum 8-byte slot for non-v128 basics, returns both aligned and unaligned sizes.
  - Final size is `max(paramBytes, resultBytes)` then 16-byte aligned.
- **Dependencies**: `ssa.Signature` and `ssa.Type.Size()`.
- **Integration role**: Used when generating call trampolines to ensure enough stack for argument/result marshaling.
- **Risks**:
  - Relies on caller-provided `argBegin` correctness.
  - Assumes 8-byte scalar passing/storage convention and special-case via actual `Size()` for SIMD.
- **Study notes**: Function is deliberately ABI-policy-light; it captures backend’s Go-call scratch contract only.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/machine.go`
- **Purpose**: Defines ISA backend contract (`Machine` interface) used by generic compiler.
- **Important symbols/config**:
  - Lifecycle hooks: `StartLoweringFunction`, `StartBlock`, `EndBlock`, `Reset`.
  - Lowering hooks: branches, generic instr lowering, params/returns, moves/constants.
  - Post-lowering pipeline: `RegAlloc`, `PostRegAlloc`, `Encode`.
  - Linking/runtime glue: relocation resolution, trampoline/preamble compilation, stack-grow sequence, call trampoline island info.
  - ABI and context hooks: `SetCurrentABI`, `SetCompiler`, `ArgsResultsRegs`.
- **Dependencies**: `context`, `regalloc`, `ssa`, `wazevoapi` (`ExitCode`).
- **Integration role**: Primary abstraction barrier between architecture-neutral lowering/orchestration and architecture-specific codegen.
- **Risks**:
  - Wide interface surface increases coupling and implementation burden across ISAs.
  - Ordering assumptions are implicit in comments; mis-ordered calls can break machine invariants.
- **Study notes**: Read alongside `compiler*.go`; together they define the full backend protocol.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/vdef.go`
- **Purpose**: Minimal wrapper struct for SSA value definition metadata used during pattern matching/lowering decisions.
- **Important symbols/config**:
  - `SSAValueDefinition { V, Instr, RefCount }`.
  - `IsFromInstr()` checks whether value originates from an instruction.
- **Dependencies**: `ssa`.
- **Integration role**: Supports compiler helpers (`ValueDefinition`, `MatchInstr*`) to safely fold/merge only eligible instruction-produced values.
- **Risks**: No internal validation; correctness depends on caller providing consistent `Instr`/`RefCount`.
- **Study notes**: Small utility, but central to “can this be fused now?” logic in lowering/machine matchers.

