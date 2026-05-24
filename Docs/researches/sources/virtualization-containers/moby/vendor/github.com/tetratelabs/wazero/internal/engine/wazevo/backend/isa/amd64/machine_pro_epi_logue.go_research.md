# Research: sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/isa/amd64/machine_pro_epi_logue.go

Source group: `group-034000-65e96aeca8ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `machine.go`

- **Purpose**
  - Core AMD64 backend implementation of `backend.Machine` for wazero/wazevo JIT lowering.
  - Owns instruction creation, block/labelling, register-allocation integration points, lowering from SSA opcodes, and final machine-code encoding/relocation.

- **Important symbols/config**
  - `machine` struct: central state (compiler handle `c`, regalloc objects, label pools, const pools, spill slots, call-stack requirements, jump tables, cached const-label indices).
  - `NewBackend()`: initializes pools/allocators and sentinel `-1` const indices.
  - Control-flow helpers: `StartLoweringFunction`, `StartBlock`, `EndBlock`, `LinkAdjacentBlocks`, `LowerSingleBranch`, `LowerConditionalBranch`, `lowerBrTable`.
  - Register allocation hook: `RegAlloc()` plus spill-slot sizing/alignment.
  - Post-lowering encoding: `Encode`, `encodeWithoutSSA`, label fixups (`labelResolutionPends`), `ResolveRelocations`.
  - Massive opcode dispatcher: `LowerInstr` with scalar, SIMD, atomic, call/tail-call, trap/exit, conversion, and memory op lowerers.
  - CPU-feature gated paths: e.g. `lowerCtz` (BMI1 TZCNT fallback), `lowerClz` (ABM LZCNT fallback).

- **Dependencies**
  - Internal packages: `backend`, `regalloc`, `ssa`, `wazevoapi`, `platform`.
  - Heavy dependence on instruction constructors (`as*`) and AMD64 SSE/ALU opcode enums defined elsewhere in this backend.

- **Integration role**
  - Sits between SSA IR and emitted AMD64 binary.
  - Provides both semantic lowering (WebAssembly-style ops/traps/saturation) and binary patching of control-flow/call/jumptable relocations.
  - Coordinates with ABI handling (`FunctionABI`), runtime exit protocol (`ExecutionContextOffset*`, `ExitCode*`), and perf-map emission.

- **Risks**
  - Many `panic("BUG"/"TODO")` branches: malformed/unsupported SSA or lane kinds fail hard.
  - Correctness-sensitive emulation paths (NaN/min-max, signed/unsigned conversion edge cases, atomic loops, i64x2 mul emulation).
  - Label/offset fixups are brittle if instruction layout assumptions change.
  - Tail-call/call stack-adjust sequencing must stay synchronized with post-regalloc rewrites.
  - Comment typo: `NewBackend returns a new backend for arm64.` (this file is AMD64).

- **Study notes**
  - Read in pipeline order: `LowerInstr`/branch lowering → `RegAlloc` → post-regalloc rewrite helpers (in other file) → `Encode`.
  - For tricky semantics, focus on: `lowerFcvtTo{S,U}int*`, `lowerFminFmax`/`lowerVFmin`/`lowerVFmax`, `lowerAtomicRmw`, `lowerIDivRemSequenceAfterRegAlloc`.
  - Const handling pattern: allocate label once, append `_const`, RIP-relative load, resolve offset at encode.

---

## `machine_pro_epi_logue.go`

- **Purpose**
  - Inserts and finalizes function prologue/epilogue and performs post-register-allocation IR rewrites.

- **Important symbols/config**
  - `PostRegAlloc()` orchestrates `setupPrologue()` then `postRegAlloc()`.
  - `setupPrologue()`:
    - Pushes caller RBP, sets new RBP.
    - Optional stack-bounds check unless disabled.
    - Saves clobbered GP/XMM regs (XMM via explicit stack slots, not `push`).
    - Reserves spill-slot area (`sub rsp, spillSlotSize`).
  - `postRegAlloc()`:
    - Rewrites pseudo-instructions lowered only after allocation (`fcvt*Sequence`, `xmmCMov`, `idivRemSequence`).
    - Injects call/tail-call stack slot `sub/add rsp` around calls.
    - Inserts epilogue before `ret` and before tail-call jumps; removes dead trailing return path for proper tail calls.
    - Removes redundant copies (`mov r,r`).
  - `setupEpilogueAfter()`: frees spill area, restores clobbered regs, restores `rsp/rbp`.

- **Dependencies**
  - `backend.ABIInfoFromUint64` for per-call stack arg/ret area size.
  - `regalloc` types for reg class checks.

- **Integration role**
  - Bridges abstract lowered instruction stream to ABI-correct callable machine frames.
  - Ensures stack-pointer adjustments happen *after* register allocation so spill offsets remain valid.

- **Risks**
  - Any mismatch between prologue and epilogue save/restore order corrupts state.
  - Tail-call epilogue insertion/removal logic is easy to regress if new instruction kinds are introduced.
  - Depends on correct `clobberedRegs` ordering and `spillSlotSize` alignment computed earlier.

- **Study notes**
  - The ASCII stack diagrams are authoritative for frame layout assumptions.
  - Verify call-site `sub/add rsp` timing if debugging bad spill loads around calls.

---

## `machine_regalloc.go`

- **Purpose**
  - Adapter layer implementing `regalloc.Function`/`regalloc.Block` using AMD64 backend structures (`machine`, `labelPosition`, `instruction`).

- **Important symbols/config**
  - `regAllocFn` stores `ssa.Builder`, owning `machine`, loop-forest roots, and block iter cursor.
  - Block iteration APIs: reverse postorder/postorder over `orderedSSABlockLabelPos`.
  - CFG/loop mapping: `Succ`, `Pred`, `Idom`, `LowestCommonAncestor`, loop-root/child functions.
  - Instruction iterators on `labelPosition` intentionally return only `addedBeforeRegAlloc` instructions.
  - Spill/reload/move/swap insertion:
    - `insertStoreRegisterAt`, `insertReloadRegisterAt`, `insertMoveBefore`, `swap`.
  - `ClobberedRegisters` callback captures allocator output into `m.clobberedRegs`.

- **Dependencies**
  - Generic regalloc package contracts.
  - SSA builder APIs for CFG + loop nesting metadata.

- **Integration role**
  - This is the contract boundary enabling generic allocator logic to mutate AMD64 instruction lists safely.

- **Risks**
  - Iterator filtering by `addedBeforeRegAlloc` is subtle; wrong flagging can hide instructions from allocator.
  - XMM swap fallback spills through stack if no temp reg; stack-slot correctness critical.
  - `lastInstrForInsertion` has branch-kind heuristics (special-cases `jmp`) that can affect phi-resolution placement.

- **Study notes**
  - To debug bad register assignment, start with `SwapBefore`/reload/store callbacks and block iter order.
  - `insertStoreRegisterAt`/`insertReloadRegisterAt` use offsets from `rsp`; relies on later prologue stack layout.

---

## `machine_vec.go`

- **Purpose**
  - SIMD-specific lowering helpers for WebAssembly vector ops to SSE/SSSE3/SSE4-era AMD64 sequences, including emulation where ISA lacks direct ops.

- **Important symbols/config**
  - Constant tables for emulation/masks: `swizzleMask`, `sqmulRoundSat`, `i8x16LogicalSHRMaskTable`, `i8x16SHLMaskTable`, `f64x2CvtFromIMask`, `twop52`, etc.
  - Key lowerers:
    - Lane ops: `lowerInsertLane`, `lowerExtractLane`, `lowerSplat`.
    - Shuffle/swizzle: `lowerShuffle`, `lowerSwizzle`.
    - Shift families: `lowerVIshl`, `lowerVUshr`, `lowerVSshr` (+ i8/i64 specialized paths).
    - Numeric conversions: `lowerVFcvtFromInt`, `lowerVFcvtToIntSat`.
    - Arithmetic helpers: `lowerVImul`, `lowerExtIaddPairwise`, `lowerNarrow`, `lowerWiden*`, `lowerVIabs`, `lowerVIpopcnt`.
    - FP vector min/max/abs with NaN/signed-zero aware logic.

- **Dependencies**
  - Uses machine constant-label infra from `machine.go` (`getOrAllocateConstLabel`, RIP-rel loads).
  - Relies on SSE opcode set and instruction builders.

- **Integration role**
  - Houses most architecture-specific SIMD semantics so main `LowerInstr` stays dispatch-oriented.

- **Risks**
  - Semantics-heavy emulation (NaN, signed zero, saturation, unsigned conversions) is regression-prone.
  - CPU capability assumptions for some opcodes are implicit in this file (no explicit feature checks here).
  - Table-indexed mask logic must match modulo rules exactly (`& 0x7`, `<<4` addressing).

- **Study notes**
  - For correctness audits, compare each non-trivial lowering against wasm SIMD spec cases: NaN, overflow, lane wraparound.
  - Many routines use “copy to tmp then mutate”; this pattern preserves source SSA value semantics.

---

## `operands.go`

- **Purpose**
  - Defines backend operand abstraction (`reg`, `mem`, `imm32`, `label`) and AMD64 addressing modes (`amode`) with regalloc-use tracking.

- **Important symbols/config**
  - `operand` with `kind` + packed `data`; constructors `newOperand{Reg,Mem,Imm32,Label}`.
  - `amode` variants:
    - `amodeImmReg`
    - `amodeImmRBP` (special allocator-friendly RBP form)
    - `amodeRegRegShift`
    - `amodeRipRel`
  - Allocation helpers on `machine`: `newAmodeImmReg`, `newAmodeImmRBPReg`, `newAmodeRegRegShift`, `newAmodeRipRel`.
  - Operand selection helpers (`getOperand_*`) do peephole folding:
    - load-as-memory operand
    - constant-as-imm32 when legal
    - constant inlining to registers when needed.
  - `asImm32`/`asImm32Operand` enforce sign-extension constraints for 64-bit ops.

- **Dependencies**
  - `backend.SSAValueDefinition`, `ssa` typing/opcode checks, `regalloc.VReg`, `wazevoapi` pointer helper.

- **Integration role**
  - Central for canonicalizing SSA value uses into encodable AMD64 operand forms while reducing register pressure.

- **Risks**
  - Uses `unsafe` pointer packing for memory operand references; lifetime/reset discipline of amode pool must hold.
  - Immediate-folding rules are architecture-sensitive; mistakes can silently change 64-bit arithmetic semantics.
  - Explicitly avoids V128 load folding to memory in some paths due to alignment/encoding constraints.

- **Study notes**
  - If instruction count unexpectedly rises, inspect whether `getOperand_Mem_*`/`getOperand_Imm32_Reg` folding is being blocked.
  - `label()` on mem operands only valid for RIP-relative amodes.

---

## `reg.go`

- **Purpose**
  - Declares AMD64 real-register IDs, prebuilt `VReg` wrappers, and formatting for assembly-like output.

- **Important symbols/config**
  - RealReg constants for GPR (`rax..r15`) and XMM (`xmm0..xmm15`).
  - Global `*VReg` aliases (`raxVReg`, `xmm0VReg`, etc.) used throughout lowering.
  - `regNames` lookup and `formatVRegSized` for `%rax/%eax`-style output and virtual-reg debug names.

- **Dependencies**
  - `regalloc` real-reg and virtual-reg APIs.

- **Integration role**
  - Single source of truth for register identity/type mapping in this backend.

- **Risks**
  - Any mismatch between enum ordering and `regNames` array would corrupt emitted/printed register mapping.
  - 32-bit formatting logic depends on name conventions (`e`-prefix vs `r8d` suffix).

- **Study notes**
  - Useful entrypoint when debugging incorrect register pretty-printing or hard-coded real-reg assumptions (e.g., `rax`, `rcx`, `r11` constraints).

---

## `stack.go`

- **Purpose**
  - Runtime stack-frame inspection/manipulation helpers for unwinding and cloned-stack pointer adjustment.

- **Important symbols/config**
  - `stackView(rbp, top)`: unsafe slice view over stack memory.
  - `UnwindStack`: walks frame chain (`[caller_rbp, return_addr]`) and collects return addresses up to `wasmdebug.MaxFrames`.
  - `GoCallStackView`: interprets go-call arg/ret area using leading size word.
  - `AdjustClonedStack`: rewrites saved caller-RBP links after stack relocation by applying `diff`.

- **Dependencies**
  - `encoding/binary` for endian access, `unsafe`/`reflect` for raw memory slicing, `wasmdebug.MaxFrames`.

- **Integration role**
  - Couples directly to prologue/epilogue stack layout established in `machine_pro_epi_logue.go`.

- **Risks**
  - Unsafe memory reinterpretation; invalid `rbp/top` bounds can panic or read corrupt memory.
  - Frame-chain traversal assumes strict layout and valid caller RBP chain.
  - `AdjustClonedStack` relies on old stack range checks; any layout drift breaks migration logic.

- **Study notes**
  - The stack diagrams here and in prologue/epilogue file should be treated as a single contract.
  - When debugging unwind bugs, validate first two words of each frame (`caller_rbp`, `ret_addr`) against emitted prologue.

