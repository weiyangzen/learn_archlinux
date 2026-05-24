# Research: sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/asm/load_store_string.go

Source group: `group-037077-774b7bbccfcb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/asm/alu.go`
- **Purpose:** Defines ALU-related enums (`Source`, `Endianness`, `ALUOp`) and builders for arithmetic/byte-swap instructions.
- **Important symbols/config:** Bit masks (`sourceMask`, `aluMask`), ALU ops including extended forms (`SDiv`, `SMod`, `MovSX8/16/32`), endian helpers (`HostTo`, `BSwap`).
- **Dependencies:** Uses `OpCode`, `Instruction`, `Register`, `Size`, `Class` values (`ALUClass`, `ALU64Class`).
- **Integration role:** Core construction API for arithmetic instructions used by higher-level assemblers/program builders.
- **Risks:** Invalid size paths return `InvalidOpCode` silently via instruction object; extended op semantics rely on `Offset` encoding conventions handled elsewhere.
- **Study notes:** `HostTo` emits `ALUClass+Swap` with endian source bit; `BSwap` emits `ALU64Class+Swap` and no source bit.

## `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/asm/alu_string.go`
- **Purpose:** Generated `String()` implementations for `Source`, `Endianness`, `ALUOp`.
- **Important symbols/config:** Compile-time index assertions guard constant drift; map-based lookup for sparse `ALUOp`.
- **Dependencies:** `strconv`; generated from `stringer`.
- **Integration role:** Human-readable formatting in logs/errors/debug output.
- **Risks:** If enum values change without regeneration, names become wrong or compile fails.
- **Study notes:** `ALUOp` includes non-contiguous values (extended opcodes), hence map lookup instead of contiguous index slicing.

## `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/asm/doc.go`
- **Purpose:** Package doc stub.
- **Important symbols/config:** Declares package intent: assembler for eBPF bytecode.
- **Dependencies:** None.
- **Integration role:** Minimal top-level package documentation entry point.
- **Risks:** None functionally.
- **Study notes:** Useful marker when scanning vendored package boundaries.

## `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/asm/func.go`
- **Purpose:** Defines `BuiltinFunc` enum (eBPF helper IDs) and helper-call instruction emitter.
- **Important symbols/config:** Large iota-backed list (`FnUnspec`…`FnCgrpStorageDelete`); `Call()` emits `JumpClass + Call` with helper ID in `Constant`.
- **Dependencies:** `Instruction`, `OpCode`, `JumpClass`, `Call`.
- **Integration role:** Canonical helper ID source used when assembling helper calls.
- **Risks:** Helper list can lag kernel additions; numeric stability depends on preserving order.
- **Study notes:** Comments include regeneration approach from kernel `bpf.h`, signaling intended synchronization process.

## `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/asm/func_string.go`
- **Purpose:** Generated `String()` for `BuiltinFunc`.
- **Important symbols/config:** Assertion block for every constant; concatenated name blob plus index table.
- **Dependencies:** `strconv`; generated file.
- **Integration role:** Pretty-prints helper names (not numeric IDs) in instruction formatting.
- **Risks:** Stale generation causes naming mismatch; compile-time assertions catch value shifts.
- **Study notes:** Uses dense index slicing (iota enum), unlike sparse maps used in other generated files.

## `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/asm/instruction.go`
- **Purpose:** Defines instruction/program data model plus binary marshal/unmarshal, symbol/reference resolution, formatting, tagging, and map/function reference rewriting.
- **Important symbols/config:** `InstructionSize=8`, sentinel errors (`ErrUnreferencedSymbol`, `ErrUnsatisfiedMapReference`, `ErrUnsatisfiedProgramReference`), `Instruction`, `Instructions`, `InstructionIterator`, metadata tags (`symbolMeta`, `referenceMeta`, `mapMeta`, `sourceMeta`).
- **Dependencies:** stdlib (`encoding/binary`, `io`, `math`, `sort`, `strings`, `crypto/sha1`, etc.), `github.com/cilium/ebpf/internal/sys`, many package types (`OpCode`, `Register`, `BuiltinFunc`, `Size`, pseudo regs).
- **Integration role:** Central execution path for assembling/disassembling program streams, patching unresolved labels/maps, producing kernel tag-compatible hashes.
- **Risks:**  
  - Extended ALU ops encode through `Offset` side channel; nonzero caller offsets conflict and error.  
  - `encodeFunctionReferences` relies on `-1` sentinels in `Offset`/`Constant`; accidental values can suppress relocation.  
  - Duplicate symbols fail late during marshal/offset indexing.  
  - `Tag()` zeroes map constants intentionally; misuse may surprise callers comparing raw bytes.
- **Study notes:** Iteration offset tracks raw instruction count (double-wide loads count as 2), which is critical for correct jump/call relocation math.

## `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/asm/jump.go`
- **Purpose:** Defines jump op enum and jump/call/return instruction builders.
- **Important symbols/config:** `JumpOp` constants (`Ja`, conditionals, `Call`, `Exit`), `opCode()` guard rejecting `Call`/`Exit` in compare builders, `LongJump`, `Label`.
- **Dependencies:** `Instruction`, `OpCode`, `Class`, `Source`, pseudo registers.
- **Integration role:** High-level control-flow assembly API; emits unresolved label references consumed later by relocation (`encodeFunctionReferences`).
- **Risks:** `Label()` and compare helpers rely on placeholder `-1` offsets/constants; editing these fields manually can break fixups.
- **Study notes:** 32-bit jump variants are explicitly marked kernel>=5.1; API keeps both 64-bit and 32-bit forms.

## `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/asm/jump_string.go`
- **Purpose:** Generated `String()` for `JumpOp`.
- **Important symbols/config:** Assertion checks and sparse-value map.
- **Dependencies:** `strconv`; generated by `stringer`.
- **Integration role:** Debug/log formatting for jump opcodes.
- **Risks:** Regeneration required on enum changes.
- **Study notes:** Includes `InvalidJumpOp` string path, useful when decoding illegal class/op combinations.

## `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/asm/load_store.go`
- **Purpose:** Defines load/store modes/sizes and constructors for memory, immediate, skb, map, and atomic add instructions.
- **Important symbols/config:** `Mode` (`ImmMode`, `AbsMode`, `IndMode`, `MemMode`, `MemSXMode`, `XAddMode`), `Size` (`Byte/Half/Word/DWord`), builders like `LoadImm`, `LoadMapPtr`, `LoadMapValue`, `StoreXAdd`.
- **Dependencies:** `OpCode`, `Instruction`, `Register`, pseudo regs for map loads.
- **Integration role:** Primary API for data movement and map pointer/value load emission.
- **Risks:**  
  - Invalid cases return `InvalidOpCode` (e.g., negative fd, `LoadMemSX` with `DWord`).  
  - Comments note kernel constraints (e.g., immediate load size acceptance), so caller/kernel mismatch can fail verification/load.
- **Study notes:** Direct map value loads pack offset (upper 32 bits) + fd (lower 32 bits), later rewritten/decoded in `instruction.go`.

## `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/asm/load_store_string.go`
- **Purpose:** Generated `String()` implementations for `Mode` and `Size`.
- **Important symbols/config:** Constant assertions; switch-based name mapping.
- **Dependencies:** `strconv`.
- **Integration role:** Readable opcode/mode/size formatting.
- **Risks:** Stale generation if constants move.
- **Study notes:** `Size` string order is by encoded value (`Word`, `Half`, `Byte`, `DWord`), not semantic size order.

## `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/asm/metadata.go`
- **Purpose:** Implements instruction metadata storage with copy-on-write-like linked-list updates.
- **Important symbols/config:** `Metadata`, `metaElement`, methods `Set`, `Get`, `find`, `remove`.
- **Dependencies:** None outside package.
- **Integration role:** Backing store for symbols, references, map association, source comments in `Instruction`.
- **Risks:** Uses `interface{}` key equality; non-comparable key types would panic if used. Linked-list lookup is O(n) per access.
- **Study notes:** `Set` avoids mutating shared tails by selective copying; supports cheap metadata propagation with controlled mutation.

## `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/asm/opcode.go`
- **Purpose:** Defines opcode bit layout, class taxonomy, getters/setters, validation, and string formatting.
- **Important symbols/config:** `Class`, `OpCode`, masks (`classMask`, `modeMask`, `sizeMask`, `sourceMask`, `aluMask`, `jumpMask`), `InvalidOpCode`, validation via `valid()`.
- **Dependencies:** `fmt`, `strings`, and enum types from sibling files (`Mode`, `Size`, `Source`, `ALUOp`, `JumpOp`).
- **Integration role:** Encoding/decoding backbone every instruction builder and marshal/unmarshal path depends on.
- **Risks:**  
  - `OpCode` is not strict 1:1 with kernel opcode; misuse of setters can produce `InvalidOpCode`.  
  - `Source()` intentionally invalid for `Swap`; callers must use `Endianness()` there.  
  - `SetJumpOp` includes legality guard for `Jump32Class` + (`Call`/`Exit`).
- **Study notes:** `String()` assembles mnemonics compositionally and encodes special cases (`BSwap`, `SwapLE/BE`, `*32` suffixes).

## `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/asm/opcode_string.go`
- **Purpose:** Generated `String()` for `Class`.
- **Important symbols/config:** Assertion checks and compact index table.
- **Dependencies:** `strconv`.
- **Integration role:** Enables readable class names used by opcode string composition.
- **Risks:** Needs regeneration when class constants change.
- **Study notes:** Simple dense enum serialization path.

## `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/asm/register.go`
- **Purpose:** Defines register IDs, ABI roles, pseudo registers, and string rendering.
- **Important symbols/config:** `R0` return, `R1-R5` args, `R6-R9` callee-saved, `R10/RFP` frame pointer; pseudo constants (`PseudoMapFD`, `PseudoMapValue`, `PseudoCall`, `PseudoFunc`, `PseudoKfuncCall`).
- **Dependencies:** `fmt`.
- **Integration role:** Shared register vocabulary for all instruction constructors and decoder/formatter logic.
- **Risks:** Pseudo registers alias real register numbers contextually; misuse outside specific opcodes can create semantically invalid instructions.
- **Study notes:** `String()` prints `rfp` specifically for register 10, otherwise `rN`.

