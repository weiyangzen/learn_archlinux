# Research: sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/engine/interpreter/operations.go

Source group: `group-033996-7737ee915e19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/engine/interpreter/operations.go`

- **Purpose:** Defines the interpreter IR operation model (`unionOperation`) plus the full opcode-kind taxonomy (`operationKind`) and per-op constructors. This is the canonical encoding layer between Wasm decode/lowering and interpreter execution.
- **Important symbols/configuration:**
  - Scalar/vector type enums: `unsignedInt`, `signedInt`, `float`, `unsignedType`, `signedType`, `shape`, `v128LoadType`, `v128CmpType`, `atomicArithmeticOp`.
  - Control-flow labels: `label` packs `labelKind` (low 32 bits) + frame ID (high 32 bits).
  - Core union payload: `unionOperation{Kind, B1/B2/B3, U1/U2/U3, Us}` where field meaning depends entirely on `Kind`.
  - Large `operationKind` iota block is ordered and ends with `operationKindEnd` (explicitly used by tests).
  - `unionOperation.String()` is effectively the debug disassembler for IR ops.
- **Dependencies:** Standard library only (`fmt`, `math`, `strings`); semantic coupling is mostly to other interpreter files that consume these encoded fields.
- **Integration role:** Lowering code builds these operations via `newOperation*` constructors; runtime interpreter dispatches on `Kind` and reads encoded fields. This file is the schema contract for both sides.
- **Risks / correctness traps:**
  - **High coupling risk:** `operationKind` enum, constructors, executor, and `String()` must stay in sync; any drift causes silent misdecode or bad debug output.
  - `newOperationExtend` sets `B1` for signedness, but `String()` reads `B3` for `operationKindExtend` formatting; debug text can be wrong.
  - `newOperationCall`/`newOperationGlobalGet`/`newOperationGlobalSet` store index in `U1`, while `String()` prints `B1`; debug output likely wrong.
  - `newOperationDrop` stores packed range in `U1`, but `String()` prints `U1..U2`; likely incorrect display.
  - `newOperationTailCallReturnCallIndirect` stores extra data in `Us`, but `String()` ignores it.
  - Heavy use of untyped byte fields (`B1/B2/B3`) makes refactors error-prone.
- **Study notes:**
  - Read this as a tagged union protocol, not ordinary structs.
  - To understand any opcode end-to-end: find constructor here, then find interpreter execute path for that `Kind`.
  - For control flow, follow `label` packing/unpacking and `Br/BrIf/BrTable` payload conventions carefully.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/engine/interpreter/signature.go`

- **Purpose:** Implements stack-effect typing for Wasm opcodes (`in`/`out` types) used during lowering-time validation.
- **Important symbols/configuration:**
  - `signature{in, out []unsignedType}` models operand/result stack effects.
  - Large set of prebuilt signature singletons (e.g., `signature_I32I32_I32`) to avoid repeated allocations.
  - `(*compiler).wasmOpcodeSignature(op, index)` maps opcode (including misc/vector/atomic prefixed sub-opcodes) to a signature.
  - `funcTypeToIRSignatures` caches direct/indirect call signatures from `wasm.FunctionType`.
  - Ref types (`externref`, `funcref`) are normalized to `unsignedTypeI64` as opaque pointers at interpreter IR layer.
- **Dependencies:** `internal/wasm` for opcode enums, value types, function type definitions, and instruction naming in errors; depends on compiler state (`c.sig`, `c.localTypes`, `c.globals`, `c.funcs`, `c.body`, `c.pc`).
- **Integration role:** Guards correctness before IR emission by ensuring stack shape compatibility per opcode; call signatures bridge module function types to interpreter IR expectations.
- **Risks / correctness traps:**
  - **Maintenance risk:** huge switch tables must be kept aligned with supported Wasm proposals/opcode additions.
  - Prefix handlers use `c.body[c.pc+1]`; requires caller invariants that prefixed byte exists.
  - Some error messages are copy-paste inaccurate (`local.get` wording used in `local.set`/`tee`, `global.get` wording for `global.set`).
  - Signature naming typo (`signature_V128V128V128_V32`) can confuse readers even though payload is `V128`.
  - Signature objects are shared pointers; safe as long as treated immutable.
- **Study notes:**
  - This file is the validation spec for interpreter lowering; compare it with constructor coverage in `operations.go` when auditing opcode support.
  - For call ops, inspect `funcTypeToIRSignatures.get` to understand the extra trailing `i32` argument for indirect calls (table index operand).
  - When debugging stack-type issues, start with `wasmOpcodeSignature` branch for the opcode/prefix combination.

