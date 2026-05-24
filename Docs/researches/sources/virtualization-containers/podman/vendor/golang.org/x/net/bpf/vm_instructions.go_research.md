# Research: sources/virtualization-containers/podman/vendor/golang.org/x/net/bpf/vm_instructions.go

Source group: `group-035822-4df19772fcd3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/net/bpf/asm.go`
- Purpose: batch conversion between high-level `Instruction` values and machine-level `RawInstruction` values.
- Important symbols/configuration: `Assemble([]Instruction)` preserves exact instruction order (no optimization); `Disassemble([]RawInstruction)` returns decoded instructions plus `allDecoded` flag.
- Dependencies: relies on per-instruction polymorphism (`Instruction.Assemble()` and `RawInstruction.Disassemble()`).
- Integration role: central bridge for producing kernel-loadable filters and for introspection/debugging of raw programs.
- Risks: first assembly failure aborts full conversion; decode pass-through of unknown opcodes can hide partial incompatibilities unless caller checks `allDecoded`.
- Study notes: error message includes 1-based instruction index, helpful for mapping failures back to source program.

### FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/net/bpf/constants.go`
- Purpose: defines BPF VM enums and opcode bit-layout constants used by assembler/disassembler/VM.
- Important symbols/configuration: `Register` (`RegA`, `RegX`), `ALUOp`, `JumpTest`, Linux `Extension` constants, opcode masks/classes (`opMask*`, `opCls*`, address/load modes).
- Dependencies: consumed heavily by `instructions.go` and `vm_instructions.go` for encoding/decoding behavior.
- Integration role: single source of truth for classic-BPF instruction encoding semantics in this package.
- Risks: Linux extension list is larger than VM support; TODO notes indicate uncertain/legacy extension semantics (notably VLAN-related).
- Study notes: `extOffset = -0x1000` is key to understanding extension-overloaded `K` encoding in absolute loads.

### FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/net/bpf/doc.go`
- Purpose: package-level architecture and usage documentation for cBPF marshal/unmarshal and in-Go VM execution.
- Important symbols/configuration: defines execution model (A/X registers, 16 scratch slots, forward-only branching, return-verdict behavior).
- Dependencies: conceptual reference for all instruction and VM files.
- Integration role: explains intended API usage patterns (`Assemble`, load/jump/return style programs).
- Risks: documentation examples are illustrative, but readers may over-assume parity with all kernel extensions; package VM is intentionally narrower.
- Study notes: useful orientation for packet-filter mental model before reading implementation details.

### FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/net/bpf/instructions.go`
- Purpose: declares concrete instruction types, string formatting, assembly to raw opcodes, and raw disassembly back to typed instructions.
- Important symbols/configuration: `Instruction`, `RawInstruction`, `Disassemble()`, instruction structs (`Load*`, `StoreScratch`, `ALUOp*`, `Jump*`, `Ret*`, `TAX/TXA`), helpers (`jumpToRaw`, `jumpOpToTest`, `assembleLoad`).
- Dependencies: opcode constants from `constants.go`; execution behavior implemented in `vm.go`/`vm_instructions.go`.
- Integration role: core API surface users construct; also canonical encoder/decoder for kernel-compatible cBPF bytecode.
- Risks: `LoadExtension` supports many Linux extensions, but in-process VM later supports only `ExtLen`; `assembleLoad` error string reports `%d` using `sz` (encoded width bits) instead of caller `loadSize`, which can mislead debugging.
- Study notes: jump “flip” logic encodes negative conditions via swapped true/false skips, preserving assemble/disassemble round-trips.

### FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/net/bpf/setter.go`
- Purpose: minimal adapter interface for attaching compiled filters.
- Important symbols/configuration: `type Setter interface { SetBPF([]RawInstruction) error }`.
- Dependencies: uses `RawInstruction` type from instruction layer.
- Integration role: decouples compilation from OS/socket binding implementations.
- Risks: no capability discovery/versioning in interface; behavior depends entirely on downstream implementer.
- Study notes: this is a boundary contract, not execution logic.

### FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/net/bpf/vm.go`
- Purpose: validates programs and runs an emulated cBPF VM over input bytes.
- Important symbols/configuration: `VM{filter []Instruction}`, `NewVM`, `Run`.
- Dependencies: typed instructions from `instructions.go`; opcode legality via `Assemble`; operation helpers in `vm_instructions.go`.
- Integration role: deterministic local execution/testing path for BPF programs without kernel attach.
- Risks: intentionally partial feature support (`LoadExtension` only `ExtLen`; `NegateA` TODO/unimplemented in run loop); semantic drift risk vs kernel behavior for signedness/edge cases (explicit TODOs).
- Study notes: `NewVM` performs static safety checks (jump bounds, divide/mod by zero constants, terminal return instruction) before runtime.

### FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/net/bpf/vm_instructions.go`
- Purpose: pure execution helpers for ALU, jumps, loads, scratch registers, and bounds checking used by `VM.Run`.
- Important symbols/configuration: `aluOpCommon`, `jumpIfCommon`, `loadCommon`, `inBounds`, `loadExtension`, scratch load/store helpers.
- Dependencies: `encoding/binary` for big-endian packet extraction; instruction and enum types from package.
- Integration role: operational semantics layer behind VM dispatcher; keeps `Run` readable and testable.
- Risks: `loadExtension` panics for unsupported extensions (safe only if `NewVM` gate is respected); `inBounds` only checks upper bound (`offset+size <= len`), so negative offsets would panic on slicing if ever introduced by platform/int conversion anomalies.
- Study notes: packet multi-byte reads are network-order (`BigEndian`), matching typical packet-header interpretation.

