# Research: sources/virtualization-containers/moby/vendor/golang.org/x/net/bpf/vm_instructions.go

Source group: `group-034263-8265c3f9ce54`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/bpf/asm.go`
- **Purpose**: Thin orchestration layer for converting high-level `Instruction` values to `RawInstruction` (`Assemble`) and back (`Disassemble`).
- **Important symbols/config**:
  - `Assemble(insts []Instruction)`: preserves instruction order exactly; no optimization/rewrite.
  - `Disassemble(raw []RawInstruction)`: best-effort decode; unknown opcodes remain `RawInstruction`.
  - `allDecoded`: `false` if any instruction stayed raw/unknown.
- **Dependencies**: `Instruction.Assemble()`, `RawInstruction.Disassemble()`, `fmt` for contextual errors.
- **Integration role**: Boundary between typed instruction API and kernel-compatible raw BPF instruction stream.
- **Risks**:
  - Decode is lossy for unknown extensions/opcodes (intentionally pass-through).
  - Error indexing in `Assemble` is 1-based; good for human debugging, but callers must not assume 0-based positions.
- **Study notes**: This file is intentionally minimal; semantic validation lives mostly in per-instruction assembly and `NewVM`.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/bpf/constants.go`
- **Purpose**: Central opcode/enum definitions for classic BPF encoding and high-level instruction semantics.
- **Important symbols/config**:
  - VM-level enums: `Register` (`RegA`, `RegX`), `ALUOp`, `JumpTest`, `Extension`.
  - Linux extension IDs (`ExtLen`, `ExtRand`, etc.) and `extOffset = -0x1000` encoding trick for extension loads.
  - Bit masks/classes: `opMaskCls`, `opClsLoadA`, `opClsALU`, `opAddrMode*`, `opLoadWidth*`, jump/operand constants.
- **Dependencies**: Used by assembler/disassembler and VM execution helpers; defines protocol between typed instructions and raw opcodes.
- **Integration role**: Single source of truth for BPF opcode bit layout across package.
- **Risks**:
  - Linux extension set includes TODO-marked uncertain semantics (e.g., VLAN presence interpretation).
  - Many constants are unexported and tightly coupled to instruction encoding logic; accidental drift would break round-trip behavior.
- **Study notes**: The comments encode opcode bit diagrams; they are critical for auditing assembler correctness.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/bpf/doc.go`
- **Purpose**: Package-level conceptual documentation for classic BPF VM model and intended usage.
- **Important symbols/config**:
  - Explains accumulator model (`A`, `X`, 16 scratch slots), forward-only jumps, return verdict semantics.
  - Notes bounds behavior: out-of-range loads terminate with verdict `0`.
  - Includes assembly examples (`LoadAbsolute` + `JumpIf`, and `LoadExtension{ExtRand}` sampling).
- **Dependencies**: None at runtime; docs only.
- **Integration role**: Onboarding and behavior contract for consumers of `bpf` package.
- **Risks**:
  - Examples are illustrative, not exhaustive for all edge conditions/OS differences.
  - Mentions extensions generally, but implementation support is narrower in VM runtime.
- **Study notes**: Read this first to align mental model before diving into encoding/execution files.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/bpf/instructions.go`
- **Purpose**: Core typed instruction model, raw decode/encode logic, and assembler-string formatting.
- **Important symbols/config**:
  - `Instruction` interface; `RawInstruction` struct (`Op`, `Jt`, `Jf`, `K`).
  - `RawInstruction.Disassemble()`: opcode-class switch decodes to typed instructions; unknown patterns return raw.
  - Instruction structs: loads, stores, ALU ops, jumps, returns, register moves.
  - Helpers: `jumpOpToTest`, `jumpToRaw`, `jumpToString`, `assembleLoad`.
- **Dependencies**:
  - Relies on constants from `constants.go`.
  - Uses `fmt` for errors and assembly-like string output.
- **Integration role**:
  - Primary translation layer between human-meaningful instruction types and cBPF wire format.
  - Supplies validation for many argument bounds (scratch slot range, load size, register validity).
- **Risks**:
  - `assembleLoad` error for invalid load size prints `sz` (derived constant) instead of original `loadSize` (minor diagnostic bug).
  - Extension detection via `LoadAbsolute`/`extOffset` arithmetic is subtle and easy to misread.
  - Unknown opcodes intentionally survive as `RawInstruction`, so consumers must handle partial decode.
- **Study notes**:
  - Jump inversion (`JumpNotEqual`, `JumpLessThan`, etc.) is encoded via `flip` logic; key for round-trip correctness.
  - `String()` methods are useful for debugging and verifying assembly intent.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/bpf/setter.go`
- **Purpose**: Defines adapter interface for attaching compiled filters.
- **Important symbols/config**:
  - `type Setter interface { SetBPF(filter []RawInstruction) error }`
- **Dependencies**: Depends only on `RawInstruction` type.
- **Integration role**: Enables pluggable consumers (e.g., sockets/listeners) to accept assembled filter programs without depending on concrete types.
- **Risks**:
  - No capability/version negotiation; implementers must enforce platform constraints themselves.
- **Study notes**: Tiny but important abstraction point between assembler output and OS/network attachment APIs.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/bpf/vm.go`
- **Purpose**: In-process classic BPF interpreter wrapper (`VM`) with program validation and execution loop.
- **Important symbols/config**:
  - `NewVM(filter []Instruction)`: validates non-empty program, jump bounds, div/mod-by-zero constant ops, supported extensions, terminal return instruction.
  - `Run(in []byte)`: executes instruction-by-instruction with registers `A`, `X`, scratch[16].
  - Execution termination: explicit `RetA`/`RetConstant` return; invalid/unknown instruction returns error.
- **Dependencies**:
  - Helper execution functions in `vm_instructions.go`.
  - Calls `Assemble(filter)` during construction for compatibility sanity-check.
- **Integration role**:
  - Provides pure-Go simulation/testing path for BPF programs before/without kernel attach.
- **Risks**:
  - VM supports only `ExtLen`; other `LoadExtension` rejected by `NewVM`.
  - `NegateA` noted as TODO and not executed in `Run`.
  - If execution falls through without return, `Run` yields `0, nil` (could mask malformed logic if pre-validation bypassed).
- **Study notes**:
  - Constructor’s jump-bound checks are strict forward-range checks matching cBPF constraints.
  - Validation plus assembly attempt helps catch incompatibilities early.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/bpf/vm_instructions.go`
- **Purpose**: Implements per-instruction runtime semantics used by `VM.Run`.
- **Important symbols/config**:
  - ALU helpers: `aluOpConstant`, `aluOpX`, `aluOpCommon`.
  - Jump helpers: `jumpIf`, `jumpIfX`, `jumpIfCommon`.
  - Load/store helpers: `loadAbsolute`, `loadIndirect`, `loadMemShift`, `loadScratch`, `storeScratch`.
  - Safety/bounds: `inBounds`, `loadCommon` with big-endian decoding (`encoding/binary`).
- **Dependencies**: `encoding/binary` for packet reads; `fmt` only for panic messages on impossible states.
- **Integration role**: Concrete semantics engine behind VM switch in `Run`; mirrors kernel-like behavior for common cBPF ops.
- **Risks**:
  - Some invalid states panic (`loadCommon` bad size, unimplemented extension in `loadExtension`), assuming `NewVM` pre-validation.
  - Arithmetic is unsigned (`uint32`), with TODO elsewhere about signedness parity checks vs kernel.
  - Bounds failure returns `(0,false)` and halts program; callers must understand this silent-fail-to-drop behavior.
- **Study notes**:
  - Endianness is explicitly network-order (big-endian) for packet field loads.
  - Division/modulus-by-zero handling differs by instruction form:
    - Constant case rejected in `NewVM`.
    - `X`-operand case terminates execution at runtime (`ok=false`).

