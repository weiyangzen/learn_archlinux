# Research: sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/asm/load_store_string.go

Source group: `group-033057-d24f2113f246`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/asm/alu.go`
- **Purpose:** Defines ALU-related bitfields (`Source`, `Endianness`, `ALUOp`) and helpers to build arithmetic/byte-swap instructions.
- **Important symbols/config:** `sourceMask`, `endianMask`, `aluMask`; ops like `SDiv/SMod/MovSX*` encoded as ALU extensions (`+0x0100` etc.); constructors `HostTo`, `BSwap`, `Reg/Imm`, `Reg32/Imm32`.
- **Dependencies:** Uses local `OpCode`, `Instruction`, `Register`, `Size`, and class constants (`ALUClass`, `ALU64Class`).
- **Integration role:** Main instruction-builder surface for arithmetic and endian ops; downstream marshaling logic in `instruction.go` recognizes these extended forms.
- **Risks:** Invalid `Size` returns `InvalidOpCode` instruction (error deferred); semantic split between ALU32 vs ALU64 is easy to misuse.
- **Study notes:** `Swap` encoding is special: endianness bit is stored in source bit position; width comes from `Constant` (16/32/64).

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/asm/alu_string.go`
- **Purpose:** Generated `String()` methods for `Source`, `Endianness`, `ALUOp`.
- **Important symbols/config:** Compile-time guard blocks (`var x [1]struct{}` with index checks) detect enum drift; `_ALUOp_map` handles sparse values.
- **Dependencies:** `strconv`; generated from `stringer`.
- **Integration role:** Improves formatting/debug output (`Instruction.Format`, `OpCode.String` readability).
- **Risks:** Manual edits will be lost; stale generation if constants change without rerun.
- **Study notes:** `ALUOp` is non-contiguous, so map-based lookup is required instead of simple index slicing.

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/asm/doc.go`
- **Purpose:** Package doc stub (`asm` is an eBPF assembler).
- **Important symbols/config:** None.
- **Dependencies:** None.
- **Integration role:** Declares package-level intent for docs/godoc.
- **Risks:** No behavioral logic.
- **Study notes:** Useful anchor when scanning vendor package entrypoint.

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/asm/func.go`
- **Purpose:** Declares `BuiltinFunc` enum for eBPF helper IDs and provides `Call()` instruction constructor.
- **Important symbols/config:** Large `iota` sequence (`FnUnspec` … `FnCgrpStorageDelete`); `Call()` emits `JumpClass + Call` with helper ID in `Constant`.
- **Dependencies:** Local `Instruction`, `OpCode`, jump constants.
- **Integration role:** Canonical helper-call surface used by assembler consumers; ties numeric kernel helper IDs to typed names.
- **Risks:** Enum must track kernel `bpf.h`; drift causes wrong helper invocation.
- **Study notes:** Embedded awk recipe documents regeneration path from kernel UAPI headers.

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/asm/func_string.go`
- **Purpose:** Generated `String()` for `BuiltinFunc`.
- **Important symbols/config:** Giant concatenated name blob + `_BuiltinFunc_index` table; bounds check returns `BuiltinFunc(<n>)`.
- **Dependencies:** `strconv`; `stringer` output.
- **Integration role:** Human-readable helper names in formatting/logs.
- **Risks:** Must regenerate when enum updates; otherwise string output mismatch.
- **Study notes:** Index-table approach is compact and fast for dense `iota` enums.

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/asm/instruction.go`
- **Purpose:** Core instruction/program model: binary marshal/unmarshal, metadata, symbol/reference resolution, map association/encoding, formatting, hashing tag, iteration.
- **Important symbols/config:** `InstructionSize=8`; errors (`ErrUnreferencedSymbol`, `ErrUnsatisfiedMapReference`, `ErrUnsatisfiedProgramReference`); `Instruction` + `Instructions`; `InstructionIterator`; map/function reference helpers; `Tag()` SHA1 over encoded stream (map constants zeroed).
- **Dependencies:** stdlib (`encoding/binary`, `io`, `math`, `sort`, `strings`, etc.) and `github.com/cilium/ebpf/internal/sys`.
- **Integration role:** Serialization and relocation engine for the entire asm package; bridges symbolic assembly to kernel-ready bytecode.
- **Risks:**  
  - Relocation offsets for jumps are `int16` in some paths; large programs can overflow branch range.  
  - Extended ALU ops repurpose `Offset`; conflicting non-zero offsets are rejected only at marshal time.  
  - Map FD lifetime errors surface late (`sys.ErrClosedFd` during encode).  
  - `encodeFunctionReferences` only patches sentinel values (`-1`), so prefilled constants/offsets skip relocation.
- **Study notes:**  
  - `Unmarshal`/`Marshal` normalize extended ALU encodings (`SDiv/SMod/MovSX*`) via temporary offset rewriting.  
  - `IsBuiltinCall` detection uses `Call` + `Src==R0` + `Dst==R0`, distinct from pseudo-call/kfunc call forms.  
  - Iterator tracks **raw instruction offsets** (accounts for double-wide `ldimm64`).

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/asm/jump.go`
- **Purpose:** Defines branch op enum (`JumpOp`) and constructors for conditional/unconditional jumps, label-based relocation, and function-call labels.
- **Important symbols/config:** `jumpMask`; ops `Ja..JSLE`, `Call`, `Exit`; helpers `Imm/Imm32/Reg/Reg32`, `LongJump`, `Label`, `Return`.
- **Dependencies:** Local `Instruction`, `OpCode`, `Source`, class constants, pseudo registers (`PseudoCall`).
- **Integration role:** High-level control-flow assembly API; emits placeholder `Offset/Constant=-1` references later resolved by `encodeFunctionReferences`.
- **Risks:** `opCode()` returns `InvalidOpCode` for `Call`/`Exit` in compare-style builders; misuse can silently build invalid instructions.
- **Study notes:** `LongJump` uses `Jump32Class + Ja + imm` relocation path, extending reach beyond 16-bit branch offsets.

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/asm/jump_string.go`
- **Purpose:** Generated `String()` for `JumpOp`.
- **Important symbols/config:** Sparse map-based enum string mapping; compile-time constant guards.
- **Dependencies:** `strconv`.
- **Integration role:** Readable disassembly/format output.
- **Risks:** Needs regeneration on enum changes.
- **Study notes:** Includes `InvalidJumpOp` string for invalid/unsupported decode states.

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/asm/load_store.go`
- **Purpose:** Defines memory load/store addressing modes and sizes; provides instruction constructors for loads, stores, map pointer/value loads, and atomic add.
- **Important symbols/config:** `Mode` (`Imm/Abs/Ind/Mem/MemSX/XAdd`), `Size` (`Byte/Half/Word/DWord`), masks `modeMask/sizeMask`; builders like `LoadMem`, `LoadImm`, `LoadMapPtr`, `StoreXAdd`.
- **Dependencies:** Local `Instruction`, `OpCode`, `Register`, pseudo regs (`PseudoMapFD`, `PseudoMapValue`).
- **Integration role:** Main API for data movement and map-value/pointer materialization.
- **Risks:**  
  - Some constructors return `InvalidOpCode` on invalid input (`fd<0`, `LoadMemSX` with `DWord`).  
  - Comments note kernel-version constraints (e.g., non-`DWord` `LoadImm` unsupported as of 4.20).
- **Study notes:** `LoadMapValue` packs `offset` in high 32 bits and map FD in low 32 bits of `Constant`.

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/asm/load_store_string.go`
- **Purpose:** Generated `String()` for `Mode` and `Size`.
- **Important symbols/config:** Switch-based mapping for sparse values; compile-time guards.
- **Dependencies:** `strconv`.
- **Integration role:** Better diagnostics and opcode string construction.
- **Risks:** Stale if enums change without regeneration.
- **Study notes:** `Size` human names are logical (`Word/Half/Byte/DWord`) while underlying values are bit encodings, not byte counts.

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/asm/metadata.go`
- **Purpose:** Lightweight metadata store for instructions with copy-on-write-ish linked-list updates.
- **Important symbols/config:** `Metadata{head *metaElement}`; internal `find`, `remove`, public `Set/Get`.
- **Dependencies:** None external.
- **Integration role:** Underpins symbols/references/map/source annotations in `instruction.go` without coupling to concrete structs.
- **Risks:** `interface{}` keys rely on identity/equality semantics; misuse can cause hard-to-find lookup misses.
- **Study notes:** `Set` avoids full list cloning; only prefix up to removed node is copied, preserving cheap updates for shared metadata chains.

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/asm/opcode.go`
- **Purpose:** Central opcode encoding/decoding layer: class/mode/size/source/op extraction, validation, setters, and human-readable opcode names.
- **Important symbols/config:** `Class`, `OpCode`, `InvalidOpCode`, masks (`classMask`, etc.); methods `SetMode/SetSize/SetSource/SetALUOp/SetJumpOp`, `JumpOp()` legality checks, `IsDWordLoad()`.
- **Dependencies:** `fmt`, `strings`; relies on enums/types from other asm files.
- **Integration role:** Canonical bitfield contract shared by all builders and marshal/unmarshal paths.
- **Risks:**  
  - Invalid combinations collapse to `InvalidOpCode` (often deferred failure).  
  - `Jump32Class` forbids `Call/Exit`; illegal combos rejected in `SetJumpOp` via post-check.
- **Study notes:** `String()` has domain-aware formatting quirks (e.g., `BSwap` naming for `ALU64+Swap`, `Endian` suffix handling for `ALUClass+Swap`).

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/asm/opcode_string.go`
- **Purpose:** Generated `String()` for `Class`.
- **Important symbols/config:** `_Class_name` + `_Class_index`; compile-time enum guards.
- **Dependencies:** `strconv`.
- **Integration role:** Class names feed opcode/instruction stringification.
- **Risks:** Regeneration required if class constants move.
- **Study notes:** Dense enum enables compact index-table implementation.

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/asm/register.go`
- **Purpose:** Defines eBPF registers (`R0..R10`), aliases, and pseudo-register constants used in special instruction encodings.
- **Important symbols/config:** Argument regs `R1-R5`, callee-saved `R6-R9`, frame pointer `R10/RFP`; pseudo regs (`PseudoMapFD`, `PseudoMapValue`, `PseudoCall`, `PseudoFunc`, `PseudoKfuncCall`).
- **Dependencies:** `fmt` for `String()`.
- **Integration role:** Shared register vocabulary for all instruction builders, relocation, and call/map semantics.
- **Risks:** Pseudo-register values overlap real register numbers by design; correctness depends on opcode context.
- **Study notes:** `String()` prints `rfp` for register 10, otherwise `rN`, matching common BPF assembly conventions.

