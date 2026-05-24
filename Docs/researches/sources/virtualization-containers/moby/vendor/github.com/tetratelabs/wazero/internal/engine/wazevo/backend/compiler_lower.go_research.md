# Research: sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/compiler_lower.go

Source group: `group-033998-213eed4a338c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `abi.go`
- **Purpose:** Defines function-level ABI mapping between `ssa.Signature` params/results and physical calling locations (registers vs stack), plus compact metadata packing.
- **Key symbols/config:**
  - `FunctionABI`: cached mapping (`Args`, `Rets`, stack sizes, register-usage counters, `Initialized`).
  - `ABIArg` / `ABIArgKind` (`Reg`, `Stack`) with per-arg type/index/location.
  - `Init`: computes ABI locations for params/results via `setABIArgs`.
  - `AlignedArgResultStackSlotSize`: merges arg+ret spill areas, 16-byte aligns, panics on >32-bit.
  - `ABIInfoAsUint64` / `ABIInfoFromUint64`: packs/unpacks reg counts + stack slot size.
- **Dependencies:** `regalloc` (`RealReg`, `VReg`, `FromRealReg`), `ssa` (`Signature`, `Type`), `fmt` for debug string.
- **Integration role:** Core contract used by compiler/machine to agree where call arguments/results live and how much stack call-area is required.
- **Risks/edge cases:**
  - Stack slot sizing is fixed-width policy (8-byte minimum, 16 for 128-bit vector); ABI mismatches across ISAs would break calls.
  - `ABIInfoAsUint64` uses byte counters; very large register sets would truncate (likely impossible in practice).
  - Panic paths (`BUG`, overflow) are intentional hard failures.
- **Study notes:** Track how specific ISA backends interpret `ArgIntRealRegs`/`RetFloatRealRegs` and whether vector alignment rules are mirrored in prologue/epilogue logic.

### `backend.go`
- **Purpose:** Package-level architectural constraint.
- **Key symbols/config:** Comment-only file; no code.
- **Dependencies:** None directly.
- **Integration role:** Establishes rule that backend layer must remain Wasm-agnostic (no `internal/wasm` import), keeping SSA/ISA boundary clean.
- **Risks/edge cases:** Constraint is social/CI-enforced, not type-enforced here.
- **Study notes:** Check lint/review process for this boundary to prevent accidental coupling.

### `compiler.go`
- **Purpose:** Implements backend compiler orchestration from SSA to encoded machine code, and defines the public `Compiler` API.
- **Key symbols/config:**
  - `Compiler` interface: phases (`Lower`, `RegAlloc`, `Finalize`, `Compile`), emission helpers (`EmitByte/4/8Bytes`), ABI lookup, relocation/source-map tracking.
  - `compiler` struct: state for VReg assignment, SSA metadata, temporary move graph buffers, output buffers, ABI cache.
  - `Compile`: phase pipeline with optional debug printing and deterministic compilation verification hooks (`wazevoapi` flags).
  - `assignVirtualRegisters`: assigns VRegs to block params/instruction results/return block params.
  - `MatchInstr` / `MatchInstrOneOf`: peephole eligibility helpers (same group, low refcount).
  - `GetFunctionABI`: lazy per-signature ABI cache keyed by `sig.ID`.
- **Dependencies:** `Machine` interface, `regalloc`, `ssa`, `wazevoapi`, `context`, `fmt`.
- **Integration role:** Central coordinator between architecture-neutral SSA builder and ISA-specific `Machine` implementation.
- **Risks/edge cases:**
  - Reused slices across compilations require strict `Init` discipline; stale state bugs possible if any field not reset.
  - `ssaValueToVRegs` indexing assumes valid SSA IDs; malformed SSA can panic.
  - ABI cache indexed by signature ID assumes stable/dense IDs.
- **Study notes:** Follow lifecycle: `newCompiler` → repeated `Init`/`Compile`; verify deterministic mode expectations when debugging nondeterministic codegen.

### `compiler_lower.go`
- **Purpose:** Implements lowering traversal from SSA CFG/instructions into machine IR with branch and block-arg handling.
- **Key symbols/config:**
  - `Lower`: sets up VRegs, current ABI, machine function-lowering start.
  - `lowerBlocks`/`lowerBlock`: reverse-postorder block traversal, reverse instruction walk for fusion opportunities, branch-first lowering.
  - `lowerBranches`: handles terminal branch pair (`br0` unconditional/single + optional `br1` conditional), and jump argument passing.
  - `lowerFunctionArguments`: lowers entry params; substitutes `ssa.ValueInvalid` for dead params.
  - `lowerBlockArguments`: performs phi-like moves for successor params, with overlap detection and temp-register two-phase copy.
- **Dependencies:** `ssa`, `regalloc`, `Machine` callbacks (`LowerInstr`, `InsertMove`, `LowerParams`, etc.).
- **Integration role:** Realizes SSA block semantics into concrete move/load/control-flow ops before register allocation.
- **Risks/edge cases:**
  - Branch shape assumptions can panic (`critical edge split failed`, malformed conditional/unconditional ordering).
  - Overlap detection relies on transient `vRegSet` bookkeeping; reset correctness is critical.
  - Constant vs variable edge split depends on `InstructionOfValue(src)` availability.
- **Study notes:** Compare with SSA construction guarantees (critical-edge splitting, branch canonicalization) to understand why panic conditions should be unreachable.

### `go_call.go`
- **Purpose:** Computes stack scratch size needed for trampolines/calls into Go functions.
- **Key symbols/config:**
  - `GoFunctionCallRequiredStackSize(sig, argBegin)`: sums param/result byte needs (min 8 bytes per scalar; allows larger e.g. SIMD), returns aligned and unaligned maxima.
- **Dependencies:** `ssa.Signature`/`Type.Size`.
- **Integration role:** Shared sizing utility for Go-call trampoline generation and ABI-safe call frame setup.
- **Risks/edge cases:**
  - Assumes 8-byte minimum slot convention; mismatch with actual trampoline marshaling would corrupt calls.
  - Uses max(params, results), so callers must understand bidirectional buffer reuse model.
- **Study notes:** Verify consumers use returned `ret` (aligned) for allocation and `retUnaligned` only for diagnostics/metadata.

### `machine.go`
- **Purpose:** Defines ISA backend contract (`Machine`) consumed by the generic compiler.
- **Key symbols/config:**
  - Full lifecycle methods: lowering (`StartLoweringFunction`, `StartBlock`, `LowerInstr`...), allocation/finalization (`RegAlloc`, `PostRegAlloc`, `Encode`), relocation patching, trampoline/preamble builders.
  - ABI/call conventions: `SetCurrentABI`, `ArgsResultsRegs`, `LowerParams`, `LowerReturns`.
  - Platform-specific long-call support: `CallTrampolineIslandInfo`.
- **Dependencies:** `context`, `regalloc`, `ssa`, `wazevoapi`.
- **Integration role:** Plug-in boundary where architecture-specific codegen logic implements all backend behavior.
- **Risks/edge cases:**
  - Interface is broad; partial/incorrect implementation can fail late in pipeline.
  - `ResolveRelocations` and trampoline island math are high-risk for offset bugs.
  - `SetCompiler` lifetime semantics (called once) require machine implementations to avoid stale cross-compilation state.
- **Study notes:** For any ISA port, this file is the checklist; map each method to concrete phases in `compiler.Compile`.

### `vdef.go`
- **Purpose:** Minimal wrapper describing how an SSA value is defined for matching/optimization decisions.
- **Key symbols/config:**
  - `SSAValueDefinition {V, Instr, RefCount}`.
  - `IsFromInstr`: non-nil `Instr` check.
- **Dependencies:** `ssa`.
- **Integration role:** Consumed by `MatchInstr` helpers to decide if producer instructions can be merged/reordered safely in current lowering group.
- **Risks/edge cases:** If `RefCount` metadata is stale, optimization legality checks become unsound.
- **Study notes:** Trace `RefCount` source (`ValuesInfo`) and update timing relative to lowering passes.

