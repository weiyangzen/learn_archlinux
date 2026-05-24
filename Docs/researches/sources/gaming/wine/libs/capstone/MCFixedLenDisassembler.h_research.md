# Research: sources/gaming/wine/libs/capstone/MCFixedLenDisassembler.h

Source group: `group-020017-eb23d110e0f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/capstone/CREDITS.TXT`
- **Purpose**: Human-maintained contributor attribution for Capstone (core devs, past devs, testers, contributors).
- **Important symbols/config**: No code symbols; notable as project metadata only.
- **Dependencies**: None at build/runtime.
- **Integration role**: Documentation/compliance artifact; helps provenance and project history.
- **Risks**: Duplicate entries and manual ordering can drift; not authoritative for legal licensing by itself.
- **Study notes**: Useful for understanding who added major architecture/features (e.g., WASM, RISCV, TriCore, fuzzing).

### `sources/gaming/wine/libs/capstone/LEB128.h`
- **Purpose**: Inline utility to decode unsigned LEB128 values.
- **Important symbols/config**: `decodeULEB128(const uint8_t *p, unsigned *n)`.
- **Dependencies**: `include/capstone/capstone.h` for integer types.
- **Integration role**: Shared low-level decode primitive for table/bytecode-like data formats.
- **Risks**: No explicit bounds checking on input buffer; malformed streams can overrun caller-provided memory window.
- **Study notes**: `n` returns consumed byte count; only ULEB128 decode is present in this file.

### `sources/gaming/wine/libs/capstone/LICENSE.TXT`
- **Purpose**: Capstone project license text (BSD-3-clause style terms).
- **Important symbols/config**: Redistribution conditions, warranty disclaimer, endorsement restriction.
- **Dependencies**: None.
- **Integration role**: Governs reuse/distribution of Capstone portions vendored into Wine.
- **Risks**: Packaging/compliance risk if notices are not preserved in source/binary distributions.
- **Study notes**: Separate from LLVM-derived license content.

### `sources/gaming/wine/libs/capstone/LICENSE_LLVM.TXT`
- **Purpose**: LLVM UIUC/NCSA license text for LLVM-derived components in Capstone.
- **Important symbols/config**: LLVM attribution, disclaimer, third-party software notice section.
- **Dependencies**: None.
- **Integration role**: Legal basis for reused LLVM MC/disassembler infrastructure.
- **Risks**: Missing this notice in redistribution can create legal compliance issues.
- **Study notes**: Confirms mixed-license provenance inside this subtree.

### `sources/gaming/wine/libs/capstone/MCDisassembler.h`
- **Purpose**: Defines decode status enum used by disassembler paths.
- **Important symbols/config**: `DecodeStatus` with `Fail`, `SoftFail`, `Success`.
- **Dependencies**: None in this header.
- **Integration role**: Common status contract between decode logic and callers.
- **Risks**: Numeric values (`0,1,3`) are non-sequential; callers must not assume contiguous enum semantics.
- **Study notes**: `SoftFail` indicates partially valid decode paths in some architectures.

### `sources/gaming/wine/libs/capstone/MCFixedLenDisassembler.h`
- **Purpose**: Opcode definitions for fixed-length decoder state machine.
- **Important symbols/config**: `enum DecoderOps` (`ExtractField`, `FilterValue`, `CheckField`, `CheckPredicate`, `Decode`, `TryDecode`, `SoftFail`, `Fail`).
- **Dependencies**: Conceptually tied to decoder tables encoded with ULEB128 fields.
- **Integration role**: Shared interpreter vocabulary for generated/handwritten decode automata.
- **Risks**: Tight coupling to table encoding format; opcode/value mismatch breaks decoding silently.
- **Study notes**: `TryDecode`/`SoftFail` support fallback-style decoding without immediate hard failure.

### `sources/gaming/wine/libs/capstone/MCInst.c`
- **Purpose**: Core implementation of `MCInst`/`MCOperand` construction, accessors, and tied-operand/writeback handling.
- **Important symbols/config**: `MCInst_Init`, `MCInst_addOperand2`, `MCOperand_Create*`, `MCInst_handleWriteback`, `MCInst_opIsTied`, `MCInst_opIsTying`.
- **Dependencies**: `MCInst.h`, `MCInstrDesc` metadata accessors, `utils.h` (`ARR_SIZE`), `assert`.
- **Integration role**: Central mutable instruction object populated by decoders and consumed by printers/detail mapping.
- **Risks**: Manual size/index management (`MAX_MC_OPS`) can overflow if assertions disabled; cached operand slot pattern (`MCINST_CACHE`) is subtle.
- **Study notes**: `MCInst_Init` initializes many arch-specific fields; tied operand metadata drives access/writeback semantics downstream.

### `sources/gaming/wine/libs/capstone/MCInst.h`
- **Purpose**: Declares fundamental instruction/operand data structures used across Capstone internals.
- **Important symbols/config**: `MCOperand` tagged union, `MCInst` struct, `MAX_MC_OPS=48`, operand creation/query APIs.
- **Dependencies**: `capstone.h`, `MCInstrDesc.h`, `MCRegisterInfo.h`.
- **Integration role**: Backbone object passed through disassembler, mapper, and printer layers.
- **Risks**: Large shared struct with arch-specific fields increases coupling; callers must honor invariant fields (`size`, `flat_insn`, `tied_op_idx`).
- **Study notes**: Contains both private opcode (`Opcode`) and public mapped opcode (`OpcodePub`).

### `sources/gaming/wine/libs/capstone/MCInstrDesc.c`
- **Purpose**: Accessor logic for operand flags/constraints from instruction descriptors.
- **Important symbols/config**: `MCOperandInfo_isPredicate`, `MCOperandInfo_isOptionalDef`, `MCOperandInfo_isTiedToOp`, `MCOperandInfo_getOperandConstraint`.
- **Dependencies**: `MCInstrDesc.h`.
- **Integration role**: Decoding/post-processing utility used by `MCInst` writeback/tie analysis.
- **Risks**: Constraint bit-packing assumptions (`4 + Constraint*4`) must match table-generation format.
- **Study notes**: Returns `-1` when constraint absent, used as sentinel by callers.

### `sources/gaming/wine/libs/capstone/MCInstrDesc.h`
- **Purpose**: Defines instruction/operand descriptor types and flag/constraint enums.
- **Important symbols/config**: `MCOI_OperandConstraint`, `CONSTRAINT_MCOI_*`, `MCOI_OperandFlags`, `MCOI_OperandType`, `MCInstrDesc`.
- **Dependencies**: `MCRegisterInfo.h`, `capstone/platform.h`.
- **Integration role**: Metadata schema for per-architecture instruction tables generated or maintained elsewhere.
- **Risks**: Bitfield encoding is compact but brittle; misuse causes incorrect operand semantics.
- **Study notes**: In this vendored version `MCInstrDesc` is minimal (`NumOperands`, `OpInfo`) vs fuller LLVM forms.

### `sources/gaming/wine/libs/capstone/MCRegisterInfo.c`
- **Purpose**: Register metadata initialization and query helpers (sub/super-register relationships, class membership).
- **Important symbols/config**: `MCRegisterInfo_InitMCRegisterInfo`, `MCRegisterInfo_getMatchingSuperReg`, `MCRegisterInfo_getSubReg`, `MCRegisterClass_contains`.
- **Dependencies**: `MCRegisterInfo.h`; internal `DiffListIterator` for differential list decoding.
- **Integration role**: Provides register model services used by decoders/printers and operand interpretation.
- **Risks**: Iterator logic assumes well-formed zero-terminated diff lists; malformed tables can mis-index.
- **Study notes**: `DiffLists` encoding is space-optimized and non-obvious; worth tracing with concrete target tables.

### `sources/gaming/wine/libs/capstone/MCRegisterInfo.h`
- **Purpose**: Declares register descriptor/class/info structures and query APIs.
- **Important symbols/config**: `MCPhysReg`, `MCRegisterDesc`, `MCRegisterClass`, `MCRegisterInfo`.
- **Dependencies**: `capstone/platform.h`.
- **Integration role**: Shared type contract for architecture-specific register tables.
- **Risks**: Heavy pointer-based table design requires lifetime correctness of static tables.
- **Study notes**: Many fields are offsets into packed arrays (`DiffLists`, `SubRegIndices`, encodings).

### `sources/gaming/wine/libs/capstone/Makefile.in`
- **Purpose**: Build manifest for Wine’s bundled static Capstone library.
- **Important symbols/config**: `STATICLIB`, `EXTRADEFS` (`CAPSTONE_HAS_ARM/ARM64/X86`, `NDEBUG`), `SOURCES` list.
- **Dependencies**: Wine build system variables (e.g., `CAPSTONE_PE_CFLAGS`) and listed source files.
- **Integration role**: Defines which architectures/features are compiled in this Wine variant.
- **Risks**: Feature mismatch vs upstream (only ARM/ARM64/X86 enabled here) can surprise consumers.
- **Study notes**: Good first source to confirm enabled architecture surface before deep debugging.

### `sources/gaming/wine/libs/capstone/Mapping.c`
- **Purpose**: Instruction/register/group mapping utilities between internal MC opcodes and public Capstone metadata.
- **Important symbols/config**: `insn_find`, `map_cs_id`, `map_implicit_reads/writes`, `map_groups`, `mapping_get_op_type/access`, `*_get_detail_op`.
- **Dependencies**: `Mapping.h`, `MCInst`, `cs_detail`, memory allocators via `cs_mem_calloc`.
- **Integration role**: Bridges decode result to user-visible IDs, operand access flags, and detail arrays.
- **Risks**: Assumes sorted mappings and “max id at end” invariant; cache build and array bounds rely on table correctness.
- **Study notes**: `mapping_get_op_access` adjusts read/write for tied operands, important for accurate register access reporting.

### `sources/gaming/wine/libs/capstone/Mapping.h`
- **Purpose**: Declares mapping table formats and helper APIs/macros for detail population.
- **Important symbols/config**: `insn_map`, `mapping_op`, `map_insn_ops`, `map_get_op_type/access`, detail accessor/increment macros.
- **Dependencies**: `capstone.h` or kernel substitutes, `cs_priv.h`, `MCInst`.
- **Integration role**: Shared interface used by architecture modules and generic mapping logic.
- **Risks**: Macro-heavy API can hide side effects (`op_count` mutation) and assumes detail pointers are valid.
- **Study notes**: `doing_mem` state helpers route through `cs_struct`, coupling printer state to mapping logic.

### `sources/gaming/wine/libs/capstone/MathExtras.h`
- **Purpose**: Large inline utility collection for bit operations, alignment math, population counts, sign extension, conversions.
- **Important symbols/config**: `CountLeading/Trailing*`, `Log2_*`, `RoundUpToAlignment`, `SignExtend*`, `BitsToFloat/Double`, etc.
- **Dependencies**: Compiler intrinsics (`__builtin_*`, `<intrin.h>`) with portable fallbacks.
- **Integration role**: Common low-level numeric helpers likely used in decoder/printer/table code.
- **Risks**: UB-sensitive bit tricks if preconditions violated (e.g., shift widths, zero assumptions); platform-conditional behavior.
- **Study notes**: Derived from LLVM support utilities; verify call sites satisfy documented constraints.

### `sources/gaming/wine/libs/capstone/SStream.c`
- **Purpose**: Small string builder and integer formatting helpers for assembly output construction.
- **Important symbols/config**: `SStream_Init`, `SStream_concat*`, `printInt*/UInt*` variants; uses `HEX_THRESHOLD`.
- **Dependencies**: `SStream.h`, `cs_priv.h` (`cs_vsnprintf`), `utils.h`.
- **Integration role**: Used by arch printers to accumulate mnemonic and operand text before splitting into `mnemonic`/`op_str`.
- **Risks**: No explicit overflow guards in `concat0/concat1`; relies on callers and `cs_vsnprintf` bounds in formatted path.
- **Study notes**: `CAPSTONE_DIET` compiles out most string formatting behavior.

### `sources/gaming/wine/libs/capstone/SStream.h`
- **Purpose**: Declares `SStream` buffer struct and print helper APIs.
- **Important symbols/config**: `SStream { char buffer[512]; int index; }`.
- **Dependencies**: `include/capstone/platform.h` integer types.
- **Integration role**: Shared output abstraction between core and arch-specific inst printers.
- **Risks**: Fixed-size buffer; long formatted instructions can truncate or overrun if misuse occurs.
- **Study notes**: Simplicity makes call-site discipline critical.

### `sources/gaming/wine/libs/capstone/cs.c`
- **Purpose**: Main Capstone API implementation: engine init/configuration, disassembly loops, option handling, metadata queries.
- **Important symbols/config**: `arch_configs`, `all_arch`, memory hooks (`cs_mem_*`), `cs_open/close`, `cs_option`, `cs_disasm`, `cs_disasm_iter`, `cs_*_name`, `cs_op_count/index`, `cs_regs_access`.
- **Dependencies**: Public Capstone headers, `cs_priv.h`, `MCInst`, `SStream`, architecture module init/option hooks.
- **Integration role**: Orchestrator between public API and per-arch decoder/printer backends; owns runtime handle state (`cs_struct`).
- **Risks**: Complex memory lifecycle (`detail` allocations per insn, cache growth/realloc), many mode/option branches, SKIPDATA edge behavior.
- **Study notes**: This Makefile build enables ARM/ARM64/X86 only; many switch branches remain generic but may be unreachable in this variant.

### `sources/gaming/wine/libs/capstone/cs_priv.h`
- **Purpose**: Internal core interfaces and `cs_struct` runtime state definition.
- **Important symbols/config**: function pointer typedefs (`Disasm_t`, `Printer_t`, etc.), `cs_struct` fields (`detail`, `skipdata`, `mnem_list`, `insn_cache`), `MODE_IS_BIG_ENDIAN`.
- **Dependencies**: public `capstone.h`, internal `MCInst.h`, `SStream.h`.
- **Integration role**: Internal ABI between `cs.c` and architecture-specific modules.
- **Risks**: Central struct is mutable global state per handle; subtle bugs if architecture modules misuse flags (e.g., `doing_mem`).
- **Study notes**: Memory allocator function pointers are global externs, not per-handle.

### `sources/gaming/wine/libs/capstone/utils.c`
- **Purpose**: Generic helper implementations (array membership, counting, strdup/snprintf wrappers, binary search, endian byte reads).
- **Important symbols/config**: `count_positive*`, `cs_strdup`, `cs_snprintf`, `arr_exist*`, `binsearch_IndexTypeEncoding`, `readBytes16/32`.
- **Dependencies**: `utils.h`, global allocator/formatter hooks via `cs_mem_*`, `cs_vsnprintf`.
- **Integration role**: Shared support utilities used by core and architecture-specific code.
- **Risks**: Assumes zero-terminated lists for count helpers; `binsearch_*` returns `-1` in unsigned type (wraps to max value).
- **Study notes**: Endian read helpers depend on `MI->csh->mode` and `MODE_IS_BIG_ENDIAN`.

### `sources/gaming/wine/libs/capstone/utils.h`
- **Purpose**: Declarations/macros for shared utility functions and constants.
- **Important symbols/config**: `HEX_THRESHOLD`, `ARR_SIZE`, `MATRIX_SIZE`, `MIN`, `CS_AC_IGNORE`, `IndexType`.
- **Dependencies**: `capstone.h`/kernel headers, `cs_priv.h`, `Mapping.h`.
- **Integration role**: Widely included common header for low-level helpers.
- **Risks**: Cross-including `cs_priv.h` and `Mapping.h` increases compile-time coupling and include-order sensitivity.
- **Study notes**: `HEX_THRESHOLD` directly influences textual operand rendering style (decimal vs hex).

