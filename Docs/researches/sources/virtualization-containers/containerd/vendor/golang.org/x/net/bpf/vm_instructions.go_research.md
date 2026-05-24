# Research: sources/virtualization-containers/containerd/vendor/golang.org/x/net/bpf/vm_instructions.go

Source group: `group-029120-b241bf6e936a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/net/bpf/asm.go`
- **Purpose:** Entry points for program-level conversion between high-level `Instruction` values and low-level `RawInstruction` opcodes.
- **Important symbols/configuration:** `Assemble([]Instruction)`, `Disassemble([]RawInstruction)`, `allDecoded` flag.
- **Dependencies:** `Instruction.Assemble()`, `RawInstruction.Disassemble()`, `fmt.Errorf` for indexed error context.
- **Integration role:** Used as the package bridge for kernel-facing bytecode (`RawInstruction`) and developer-facing instruction structs.
- **Risks:** No optimization or control-flow validation here; correctness depends on per-instruction assembly and separate VM validation. Unknown opcodes are intentionally preserved as `RawInstruction`.
- **Study notes:** `Assemble` reports 1-based instruction index in errors; `Disassemble` is lossy only in typing (unknowns stay raw), not in instruction sequence length/order.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/net/bpf/constants.go`
- **Purpose:** Defines the type system and opcode bit-layout constants for classic BPF instruction encoding/decoding.
- **Important symbols/configuration:** `Register`, `ALUOp`, `JumpTest`, `Extension`, opcode masks/classes (`opMask*`, `opCls*`), addressing/load-width enums, operand/jump sub-op enums.
- **Dependencies:** Shared by assembler/disassembler and VM logic; Linux extension IDs reflected in `Extension`.
- **Integration role:** Central contract ensuring `instructions.go` and decode paths interpret raw opcodes consistently.
- **Risks:** Extension semantics are Linux-specific and partially uncertain (explicit TODOs around some VLAN/RX hash details). Internal constants are easy to misuse if extended without bit-level care.
- **Study notes:** `extOffset = -0x1000` encodes extensions via overloaded `K`; comments include explicit bit diagrams, useful when verifying opcode construction.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/net/bpf/doc.go`
- **Purpose:** Package-level design doc for classic BPF model, constraints, and intended usage.
- **Important symbols/configuration:** VM model description (A/X/scratch regs), forward-only jumps, return-value semantics, extension concept, examples using `Assemble`.
- **Dependencies:** Conceptual doc only; aligns API expectations across package.
- **Integration role:** Onboarding/spec reference for consumers and maintainers; explains why bounds failures terminate with `0`.
- **Risks:** Examples are illustrative and not exhaustive; behavior for non-packet contexts (e.g., seccomp) is noted but not deeply specified here.
- **Study notes:** Helps interpret implementation choices in `vm.go`/`vm_instructions.go` (e.g., out-of-bounds loads stop program).

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/net/bpf/instructions.go`
- **Purpose:** Core instruction model: raw instruction format, decode/encode, typed instruction structs, and string formatting.
- **Important symbols/configuration:** `Instruction` interface, `RawInstruction` struct, `RawInstruction.Disassemble()`, typed ops (`Load*`, `StoreScratch`, `ALUOp*`, `Jump*`, `Ret*`, `TAX/TXA`), helpers `jumpToRaw`, `jumpToString`, `assembleLoad`.
- **Dependencies:** Uses opcode constants from `constants.go`; formatting via `fmt`.
- **Integration role:** Main ABI layer translating between symbolic operations and cBPF machine encoding used by OS attach points.
- **Risks:** Decode returns raw for unknown patterns (safe but can hide partial support). Jump inversion logic for synthetic conditions (`!=`, `<`, `<=`, bits-not-set) is subtle and regression-prone. `assembleLoad` error message for invalid size prints `sz` (derived) rather than `loadSize`.
- **Study notes:** `jumpOpToTest` handles “fake” jump forms to preserve round-trip stability (`Assemble -> Disassemble`). `LoadExtension` special-cases `ExtLen` vs offset-encoded Linux extensions.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/net/bpf/setter.go`
- **Purpose:** Defines attach-point abstraction for compiled filters.
- **Important symbols/configuration:** `Setter` interface with `SetBPF([]RawInstruction) error`.
- **Dependencies:** Depends on `RawInstruction` shape.
- **Integration role:** Allows external types (e.g., sockets/listeners) to accept compiled BPF programs without coupling to VM internals.
- **Risks:** Minimal contract; caller must ensure instruction validity/compatibility with target kernel API.
- **Study notes:** Deliberately narrow interface supports pluggable filter installation patterns.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/net/bpf/vm.go`
- **Purpose:** In-process emulator for executing typed BPF instruction sequences.
- **Important symbols/configuration:** `VM{filter []Instruction}`, `NewVM`, `Run`.
- **Dependencies:** Uses typed instructions from `instructions.go`; execution helpers from `vm_instructions.go`; `Assemble` called during VM creation for compatibility check.
- **Integration role:** Validation/execution path for tests, offline evaluation, and behavior parity checks with kernel VM.
- **Risks:** `NewVM` only permits `LoadExtension{Num: ExtLen}` in emulator; other extensions rejected. `Run` TODO notes missing `NegateA` implementation and potential signedness parity concerns. Unknown runtime instruction types fail at execution.
- **Study notes:** `NewVM` enforces non-empty program, in-bounds forward jumps, no constant div/mod by zero, and terminal `RetA`/`RetConstant`.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/net/bpf/vm_instructions.go`
- **Purpose:** Instruction execution primitives backing `VM.Run`.
- **Important symbols/configuration:** `aluOpConstant/aluOpX/aluOpCommon`, `jumpIf*`, `load*`, `storeScratch`, `inBounds`, `loadCommon`.
- **Dependencies:** `encoding/binary` for big-endian packet loads; instruction/enum types from package.
- **Integration role:** Encapsulates per-op semantics and safety behavior (bounds checks, div/mod by zero termination).
- **Risks:** Unsupported extensions panic in `loadExtension` (guarded by `NewVM`, but unsafe if bypassed). Unknown ALU/jump conditions mostly degrade silently to default behavior (`regA` unchanged or false branch), so unsupported enums could mask errors.
- **Study notes:** Packet loads are big-endian and out-of-bounds return `(0,false)` to terminate processing, matching documented filter behavior. `LoadMemShift` specifically uses low nibble `*4` pattern for IPv4 header-length workflows.

