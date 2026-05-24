# Research: sources/virtualization-containers/runc/vendor/golang.org/x/net/bpf/vm_instructions.go

Source group: `group-037139-07b14dc282e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/runc/vendor/golang.org/x/net/bpf/asm.go`
- **Purpose**: Thin conversion layer between high-level `Instruction` objects and machine-level `RawInstruction` slices.
- **Important symbols/config**:
  - `Assemble(insts []Instruction) ([]RawInstruction, error)`: maps `Instruction.Assemble()` across program with 1-based error index.
  - `Disassemble(raw []RawInstruction) ([]Instruction, bool)`: parses raw ops back into typed instructions and reports whether all were recognized.
- **Dependencies**: Relies on `Instruction` interface and `RawInstruction.Disassemble()` from `instructions.go`; uses `fmt` for wrapped errors.
- **Integration role**: Central adapter used by VM validation (`NewVM` calls `Assemble`) and by callers that need kernel-loadable bytecode.
- **Risks**:
  - No optimization or control-flow normalization; output fidelity is exact input order.
  - Partial decode is possible; unknown ops survive as `RawInstruction`, so downstream must check `allDecoded`.
- **Study notes**: This file is intentionally minimal; semantic correctness lives in instruction encoders/decoders elsewhere.

### `sources/virtualization-containers/runc/vendor/golang.org/x/net/bpf/constants.go`
- **Purpose**: Defines the package’s public enum-like API (`Register`, `ALUOp`, `JumpTest`, `Extension`) and private opcode bitfield constants.
- **Important symbols/config**:
  - Public VM concepts: `RegA`, `RegX`; arithmetic ops; jump predicates; Linux extension IDs (`ExtLen`, `ExtRand`, etc.).
  - Private opcode masks/classes (`opMaskCls`, `opClsLoadA`, `opAddrMode*`, `opJump*`, etc.) used to compose/decompose raw opcodes.
  - `extOffset = -0x1000`: encodes Linux extensions via overloaded `K` field.
- **Dependencies**: Shared by assembler/disassembler and VM logic across `instructions.go`, `vm*.go`.
- **Integration role**: Single source of truth for numeric encodings; mistakes here affect every encode/decode path.
- **Risks**:
  - Linux extension list includes TODO-marked ambiguous/brittle entries.
  - Any mismatch with kernel opcode definitions causes silent semantic drift.
- **Study notes**: Treat this as the opcode schema; understanding bit layout comments is key to following instruction assembly.

### `sources/virtualization-containers/runc/vendor/golang.org/x/net/bpf/doc.go`
- **Purpose**: Package-level behavior contract and conceptual guide for classic BPF VM model in this Go package.
- **Important symbols/config**:
  - Describes accumulator model (`A`, `X`, 16 scratch slots), forward-only jumps, return-value semantics.
  - Notes bounds behavior: out-of-range packet reads terminate with verdict `0`.
  - Shows two example filters (ARP match, random sampling with `ExtRand`).
- **Dependencies**: Documentation only; no runtime dependencies.
- **Integration role**: Sets expectations for consumers and maintainers; explains why VM implementation is shaped as it is.
- **Risks**:
  - Examples reference Linux extensions not necessarily supported by the local Go VM emulator.
- **Study notes**: Use this as intent/spec context before auditing implementation gaps in `vm.go`.

### `sources/virtualization-containers/runc/vendor/golang.org/x/net/bpf/instructions.go`
- **Purpose**: Core instruction type system plus bidirectional translation between typed instructions and raw opcode format.
- **Important symbols/config**:
  - `Instruction` interface and `RawInstruction{Op,Jt,Jf,K}`.
  - `RawInstruction.Disassemble()` large opcode dispatcher.
  - Concrete instruction structs (`Load*`, `StoreScratch`, `ALUOp*`, `Jump*`, `Ret*`, `TAX/TXA`) with `Assemble()` and assembler-style `String()`.
  - Helpers: `jumpToRaw`, `jumpToString`, `jumpOpToTest`, `assembleLoad`.
- **Dependencies**: Heavy use of constants from `constants.go`; uses `fmt`.
- **Integration role**:
  - Defines public program-building API.
  - Bridges human-readable/filter-builder representation with kernel-compatible raw representation.
- **Risks**:
  - Extension encoding/decoding via `extOffset` and `K` overloading is subtle and easy to regress.
  - Mixed canonicalization for inverted jumps (`skipTrue==0` logic) can surprise round-trip expectations.
  - Error text bug in `assembleLoad`: invalid size reports `sz` instead of input `loadSize`.
- **Study notes**: Round-trip behavior (`Assemble -> Disassemble`) is intentionally preserved for “fake” conditions; see linked Go issue in comments.

### `sources/virtualization-containers/runc/vendor/golang.org/x/net/bpf/setter.go`
- **Purpose**: Defines attach-point abstraction for compiled BPF programs.
- **Important symbols/config**:
  - `type Setter interface { SetBPF(filter []RawInstruction) error }`
- **Dependencies**: Depends only on `RawInstruction`.
- **Integration role**: Lets external types (e.g., sockets/listeners in other packages) uniformly accept compiled filters.
- **Risks**: No capability/version negotiation in interface; caller must ensure target supports provided instruction set.
- **Study notes**: Minimal but important seam between this package and OS/network integration layers.

### `sources/virtualization-containers/runc/vendor/golang.org/x/net/bpf/vm.go`
- **Purpose**: In-process emulator for executing BPF instruction slices against byte input.
- **Important symbols/config**:
  - `VM{filter []Instruction}`, `NewVM(filter)` validation, `Run(in []byte)` interpreter loop.
  - `NewVM` checks:
    - non-empty program,
    - jump bounds,
    - `ALUOpConstant` div/mod by zero,
    - supported extensions (only `ExtLen`),
    - terminal instruction must be `RetA`/`RetConstant`,
    - `Assemble` sanity for OS compatibility.
- **Dependencies**: Uses helper ops from `vm_instructions.go`; uses `errors`, `fmt`.
- **Integration role**: Test/emulation path for BPF logic without kernel execution; enforces static safety constraints before runtime.
- **Risks**:
  - Explicit TODO: `NegateA` not implemented in VM execution.
  - VM supports fewer extensions than assembler docs/examples suggest.
  - Unknown instruction at runtime errors out; invalid load/divide paths may terminate with `0,nil` semantics (program stop).
- **Study notes**: Distinguish compile-time validation (`NewVM`) from runtime fail-stop behavior (`Run` sets `ok=false` on certain faults).

### `sources/virtualization-containers/runc/vendor/golang.org/x/net/bpf/vm_instructions.go`
- **Purpose**: Execution primitives used by `VM.Run` for ALU, jumps, loads, scratch memory, and bounds handling.
- **Important symbols/config**:
  - ALU handlers: `aluOpConstant`, `aluOpX`, `aluOpCommon`.
  - Branch handlers: `jumpIf`, `jumpIfX`, `jumpIfCommon`.
  - Memory/load handlers: `loadAbsolute`, `loadIndirect`, `loadCommon` (big-endian), `loadMemShift`.
  - Scratch ops: `loadScratch`, `storeScratch`.
  - Bounds helpers: `inBounds`.
- **Dependencies**: `encoding/binary` for network-order reads; `fmt` for panic formatting.
- **Integration role**: Implements concrete semantics behind each typed instruction during emulation.
- **Risks**:
  - Unsupported extension in `loadExtension` causes panic (guarded by `NewVM`, but bypassable if VM is constructed unsafely).
  - `inBounds` lacks explicit negative-offset check; safety currently depends on unsigned instruction fields and caller paths.
  - Invalid load size causes panic in `loadCommon` (expected invariant from assembler/validator).
- **Study notes**: Endianness is explicitly big-endian for packet word/half-word loads, matching classic BPF packet parsing conventions.

