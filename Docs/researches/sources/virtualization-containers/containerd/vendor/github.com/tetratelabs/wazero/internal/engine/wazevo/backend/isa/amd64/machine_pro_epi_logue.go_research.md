# Research: sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/isa/amd64/machine_pro_epi_logue.go

Source group: `group-028995-2512e87a981d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/isa/amd64/machine.go`

- **Purpose:** Core amd64 backend implementation of `backend.Machine`; lowers Wazevo SSA ops into internal instruction nodes, coordinates register allocation boundaries, emits prologue/epilogue-adjacent state, and encodes final machine code bytes with label/relocation fixups.
- **Important symbols/configuration:** `machine` struct (compiler handle, pools, regalloc state, spill slots, labels, jump-table targets, constant tables, ABI/call stack accounting); `label`/`labelPosition`; `Reset`, `StartLoweringFunction`, block lifecycle (`StartBlock`/`EndBlock`/`FlushPendingInstructions`), lowering entrypoints (`LowerInstr`, `LowerSingleBranch`, `LowerConditionalBranch`), post-lowering sequences (`lower*AfterRegAlloc`), emit path (`Encode`, `ResolveRelocations`), and stack sizing (`requiredStackSize`, `frameSize`).
- **Dependencies:** `backend` ABI/compiler interfaces, `regalloc` allocator hooks, `ssa` instruction/value model, `wazevoapi` pools/exit codes/perf-map hooks, `platform.CpuFeatures` for instruction-selection fallbacks, plus Go stdlib (`binary`, `math`, `context`, `fmt`, `strings`).
- **Integration role:** This is the central translation layer between SSA and amd64 bytes. It consumes SSA blocks/instructions, feeds regalloc-compatible CFG/instruction streams, materializes constants/jump tables, handles runtime exit/trap conventions, and emits relocatable code consumed by upper runtime layers.
- **Risks:** Large opcode switch and many special-case paths increase regression surface; many `panic("BUG"/"TODO")` guards imply hard failure on unexpected IR shapes; correctness depends on subtle x86 semantics (flags, NaN behavior, sign extension, atomic widths, stack offsets); post-regalloc expansion must preserve liveness/ordering; architecture feature fallbacks (`TZCNT/LZCNT`) are correctness-critical.
- **Study notes:** Trace one end-to-end instruction family at a time (e.g., compare/branch, call ABI moves, atomics, fcvt trap/sat paths). Cross-check deferred sequences (`idivRemSequence`, `fcvt*Sequence`, `xmmCMov`) with post-regalloc expansion and final `Encode` label resolution to understand final control-flow encoding.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/isa/amd64/machine_pro_epi_logue.go`

- **Purpose:** Inserts function prologue/epilogue and performs post-register-allocation instruction-list rewrites.
- **Important symbols/configuration:** `PostRegAlloc`, `setupPrologue`, `postRegAlloc`, `setupEpilogueAfter`, `removeUntilRet`, `addRSP`, `setupRBPRSP`, `revertRBPRSP`; stack-bound check gating via `m.stackBoundsCheckDisabled`; clobbered register save/restore strategy (GPR via push/pop, XMM via `movdqu` + `rsp` adjustment).
- **Dependencies:** Relies on instruction constructors from the amd64 backend, ABI size extraction (`backend.ABIInfoFromUint64`), and reg type classification (`regalloc.RegTypeInt` vs float).
- **Integration role:** Finalizes stack frame discipline after regalloc information is known (spill size, clobbered set, call stack-slot sizes), expands pseudo-instructions that must wait for physical regs, and removes redundant moves.
- **Risks:** Any mismatch between prologue and epilogue stack math breaks unwinding/calls; inserting call-site `sub/add rsp` only post-regalloc is correct but fragile if future passes reorder calls; tail-call rewriting removes instructions until `ret`, so malformed streams could accidentally delete needed code.
- **Study notes:** Validate frame diagrams against emitted instructions and `stack.go` unwinder assumptions. Pay attention to the order of clobbered register save/restore and call-stack-slot adjust around `call`/`tailCall`.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/isa/amd64/machine_regalloc.go`

- **Purpose:** Adapter layer implementing `regalloc.Function`/`regalloc.Block` contracts for the amd64 machine’s block and instruction representations.
- **Important symbols/configuration:** `regAllocFn` (SSA builder, machine pointer, block iter state), block iterators (postorder/reverse-postorder), CFG queries (`Succ`, `Pred`, `Idom`, `LowestCommonAncestor`, loop forest APIs), block instruction iterators filtering `addedBeforeRegAlloc`, and mutation hooks (`Store/Reload/Swap/InsertMove`).
- **Dependencies:** `regalloc` interfaces and `ssa.Builder` graph services; uses machine helpers for concrete insertion/spill mechanics.
- **Integration role:** Bridges generic register allocation algorithm to amd64-specific instruction list and spill/reload mechanics, including swap strategies for GPR/XMM.
- **Risks:** Incorrect iterator boundaries or filtering can cause allocator to miss defs/uses; spill slot offset/addressing must match prologue frame layout; XMM swap fallback path with temporary spilling is subtle and stack-sensitive.
- **Study notes:** Follow one spill/reload event from allocator callback to concrete inserted instruction and verify offset base (`rsp`) matches frame construction timing.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/isa/amd64/machine_vec.go`

- **Purpose:** SIMD-focused lowering helpers for wasm vector ops onto SSE/SSSE3/SSE4-era amd64 instructions.
- **Important symbols/configuration:** Swizzle/shift/mask constant tables (`swizzleMask`, `i8x16*MaskTable`, `sqmulRoundSat`, `twop52`, etc.); lane-specific lowering functions (`lowerSwizzle`, `lowerInsertLane`, `lowerExtractLane`, `lowerVIshl/VSshr/VUshr`, `lowerVFcvt*`, `lowerExtIaddPairwise`, `lowerNarrow`, `lowerVIabs`, `lowerVIpopcnt`, `lowerVImul`).
- **Dependencies:** Uses shared operand helpers/instruction builders plus SSA lane metadata; depends on constant-label machinery from `machine`.
- **Integration role:** Provides most of the non-trivial vector semantic mapping used by `machine.go` opcode dispatch, including emulation for operations lacking direct byte-lane instructions on x86.
- **Risks:** High semantic complexity (NaN rules, saturating conversions, signed/unsigned lane behavior, i64 lane emulation) and heavy reliance on bit-manipulation identities; mask-table addressing/index math must remain exact; CPU feature assumptions are implicit in opcode availability.
- **Study notes:** Verify algorithms against wasm SIMD spec cases: NaN propagation, signed saturation bounds, and i8 lane shift correctness. Good targets for differential tests against interpreter/reference backend.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/isa/amd64/operands.go`

- **Purpose:** Defines operand/addressing-mode abstractions and conversion helpers from SSA defs to concrete reg/mem/imm/label operands.
- **Important symbols/configuration:** `operand` + `operandKind`; `amode` + `amodeKind` (`imm+reg`, `imm+rbp`, `base+index<<shift`, `rip-rel`); constructors (`newOperand*`, `newAmode*`); immediate fitting (`asImm32`, sign-extension policy); operand selection helpers (`getOperand_*`).
- **Dependencies:** Backend SSA def metadata, regalloc virtual registers, pooled allocation (`amodePool` via machine), and unsafe pointer packing for compact operand storage.
- **Integration role:** Centralizes instruction operand shaping, constant inlining, load-folding, and immediate-folding decisions used across lowering logic.
- **Risks:** Unsafe pointer-in-uint64 representation assumes stable object lifetime via pools; immediate sign-extension gate is correctness-critical for 64-bit ops; selective load folding for V128 intentionally avoids alignment pitfalls but may hide performance opportunities.
- **Study notes:** Track when `MarkLowered()` is applied in operand helpers, since it suppresses duplicate lowering and directly affects correctness/perf.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/isa/amd64/reg.go`

- **Purpose:** amd64 physical register enumeration, canonical virtual-register wrappers, and assembly-format register stringification.
- **Important symbols/configuration:** Real-reg constants for GPR and XMM; prebuilt `*VReg` globals (`raxVReg`, `xmm0VReg`, etc.); `regNames`; `formatVRegSized` for 32/64-bit textual forms and virtual placeholder formatting.
- **Dependencies:** `regalloc` real/virtual register types.
- **Integration role:** Shared registry used by lowering, regalloc callbacks, encoding/debug formatting, and ABI moves.
- **Risks:** Register ordering must stay consistent with allocator/encoding tables elsewhere; formatting helper affects diagnostics and can mislead debugging if inconsistent with actual operand width decisions.
- **Study notes:** Cross-check with any `regInfo` definition (outside this snippet) to ensure allocatable/reserved/caller-saved mappings align.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/isa/amd64/stack.go`

- **Purpose:** Runtime stack-frame inspection and adjustment utilities for unwinding, Go-call argument/result views, and cloned-stack pointer fixups.
- **Important symbols/configuration:** `stackView` unsafe byte-slice projection; `UnwindStack` frame walk using `[caller_rbp, return_addr]` chain; `GoCallStackView` ABI stack-area reinterpretation; `AdjustClonedStack` rebases saved frame pointers after stack cloning.
- **Dependencies:** `encoding/binary`, `unsafe`/`reflect` memory views, and `wasmdebug.MaxFrames` cap.
- **Integration role:** Operational runtime support matching the prologue/epilogue frame layout emitted by backend codegen; critical for stack traces and continuation/migration scenarios.
- **Risks:** Unsafe memory reinterpretation and manual pointer arithmetic are fragile; assumes strict frame layout invariants from codegen; out-of-range/corrupt `callerRBP` leads to panics.
- **Study notes:** Keep this file paired with `machine_pro_epi_logue.go` during analysis; any frame-layout change must update both unwinding and cloned-stack adjustment logic together.

