# Research: sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/interpreter/operations.go

Source group: `group-028991-f6fe554e2807`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/interpreter/operations.go`

- **Purpose:** Defines the interpreter IR operation model (`unionOperation`) and the full opcode-kind/type taxonomy used after lowering Wasm opcodes into engine-executable operations.
- **Important symbols/configuration:**
  - Scalar type enums: `unsignedInt`, `signedInt`, `float`, `unsignedType`, `signedType`.
  - Core opcode enum: `operationKind` with a large `iota` list (scalar, memory, table/ref, SIMD, atomics, tail-call, builtin checks).
  - IR payload carrier: `unionOperation{Kind, B1/B2/B3, U1/U2/U3, Us}` as a tagged-union-like struct.
  - Control-flow label encoding: `label` packs `labelKind` (low 32 bits) + `frameID` (high 32 bits).
  - Memory addressing config: `memoryArg{Alignment, Offset}`.
  - SIMD metadata: `shape`, `v128LoadType`, `v128CmpType`.
  - Atomic metadata: `atomicArithmeticOp`.
- **Dependencies:** Standard library only (`fmt`, `math`, `strings`). No direct external package imports in this file.
- **Integration role:**
  - Constructors (`newOperationX`) are used by the lowering/compiler pipeline to emit normalized interpreter operations.
  - `String()` methods support debug/trace rendering of operation streams.
  - `operationKind` values are the dispatch key consumed by interpreter execution logic elsewhere.
- **Risks / maintenance hazards:**
  - High coupling across enum order, constructors, stringification, and executor dispatch; missing updates can cause panic paths (`unknown operation`, `TODO` branches).
  - Overloaded generic fields (`B*`, `U*`, `Us`) are compact but brittle; semantic mistakes are easy.
  - Some debug-string encodings appear inconsistent with constructor storage (e.g., `Drop`, `Extend`, some tail-call/atomic string detail), which can mislead diagnostics even if runtime semantics are correct.
  - `operationKindEnd` sentinel relies on append-only enum discipline.
- **Study notes:**
  - Read this as a schema file: each constructor documents the exact field encoding for one opcode family.
  - For any opcode change, review four surfaces together: `operationKind` enum, constructor encoding, `unionOperation.String()`, and executor handling.
  - Label/range packing (`label`, `inclusiveRange`) is central to branch/drop semantics and worth tracing first.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/interpreter/signature.go`

- **Purpose:** Defines stack-effect signatures (`in`/`out` value types) and maps Wasm opcodes to signatures for interpreter IR validation/lowering.
- **Important symbols/configuration:**
  - `signature{in, out []unsignedType}`.
  - Large set of prebuilt singleton signatures (e.g., `signature_I32_I32`, `signature_V128V128_V128`) to avoid repeated allocations.
  - `(*compiler).wasmOpcodeSignature(op, index)` performs opcode-family dispatch (core, misc prefix, SIMD prefix, atomic prefix) and index validation.
  - `funcTypeToIRSignatures` caches direct vs indirect call signatures from module Wasm function types.
  - Type-mapping helpers convert `wasm.ValueType` to interpreter IR types; `externref`/`funcref` are represented as `i64` opaque pointers.
- **Dependencies:** `fmt` plus internal Wasm definitions via `github.com/tetratelabs/wazero/internal/wasm`.
- **Integration role:**
  - Called during lowering to enforce stack typing and compute per-op pop/push behavior before emitting `unionOperation`s.
  - Connects function/global/local metadata from compiler state (`c.sig`, `c.localTypes`, `c.globals`, `c.funcs`, `c.body`, `c.pc`) to opcode validation.
  - Provides call-signature caching that aligns with direct call vs `call_indirect` stack conventions (extra `i32` table index for indirect).
- **Risks / maintenance hazards:**
  - Very large manual opcode switch is drift-prone when new Wasm proposals/opcodes are added.
  - Prefix decoding uses `c.body[c.pc+1]`; correctness depends on caller guaranteeing bounds/valid instruction stream.
  - Copy-paste error strings (`local.get` text reused in `local.set`/`local.tee` and `global.get` text in `global.set`) can reduce debugging clarity.
  - Naming typo risk (`signature_V128V128V128_V32` actually outputs `V128`) may confuse maintainers.
- **Study notes:**
  - Treat this as the interpreter’s stack-type contract layer; unsupported ops fail early here.
  - When adding an opcode, update signature mapping and corresponding operation constructor/executor paths together.
  - Pay special attention to ref-type-as-`i64` design, because it affects table/ref instructions and null/ref checks consistently across IR.

