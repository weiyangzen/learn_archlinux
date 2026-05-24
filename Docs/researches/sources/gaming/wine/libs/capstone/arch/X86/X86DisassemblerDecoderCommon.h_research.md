# Research: sources/gaming/wine/libs/capstone/arch/X86/X86DisassemblerDecoderCommon.h

Source group: `group-020023-0266cfaf8a0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/capstone/arch/X86/X86ATTInstPrinter.c`
- **Purpose:** AT&T-syntax printer for decoded x86 `MCInst`, plus population of Capstone public x86 operand detail while printing.
- **Important symbols/config:**
  - Build gates: `CAPSTONE_HAS_X86`, `!CAPSTONE_DIET`, `!CAPSTONE_X86_ATT_DISABLE`.
  - Core printers: `printOperand`, `_printOperand`, `printMemReference`, `printPCRelImm`, `printSrcIdx`, `printDstIdx`, `printMemOffset`.
  - Detail bookkeeping: `set_mem_access`, `get_op_access` (reverses Intel operand-access order to AT&T operand order).
  - Entry point: `X86_ATT_printInst`.
  - Includes generated writers/names: `X86GenAsmWriter*.inc`, `X86GenRegisterName.inc`.
- **Dependencies:** `MCInst`, `MCOperand`, `SStream`, `X86Mapping`, `X86BaseInfo`, generated opcode/register enums, helper utilities (`arch_masks`, `HEX_THRESHOLD`, immediate-size helpers).
- **Integration role:** Final text rendering stage after decode/translation; also finalizes operand sizes/access and special synthesized operands (e.g., implicit imm=1 shifts, embedded register operands).
- **Risks:** Heavy opcode-specific formatting branches; mutable shared state (`MI->x86opsize`, `doing_mem`, `op_count`) is easy to desync; many special cases for signed/unsigned immediates can regress formatting/detail parity.
- **Study notes:** Trace one instruction end-to-end (`printInstruction` output + detail mutations) to understand operand-order inversion and implicit operand insertion.

## `sources/gaming/wine/libs/capstone/arch/X86/X86BaseInfo.h`
- **Purpose:** Small shared x86 constants.
- **Important symbols/config:**
  - Memory operand layout indices: `X86_AddrBaseReg..X86_AddrSegmentReg`, `X86_AddrNumOperands=5`.
  - Prefix-flag bits for public `instr->flags`: `IPREFIXES` (`HAS_OP_SIZE`, `HAS_AD_SIZE`, `HAS_REPEAT*`, `HAS_LOCK`, `HAS_NOTRACK`).
- **Dependencies:** None beyond consumers.
- **Integration role:** Common contract between decode/print paths for memory operand tuple indexing and instruction prefix flags.
- **Risks:** Low; changes here require synchronized updates across all users.
- **Study notes:** Keep this file in mind when reading memory operand extraction/printing logic.

## `sources/gaming/wine/libs/capstone/arch/X86/X86Disassembler.c`
- **Purpose:** Converts decoder output (`InternalInstruction`) into public/internal `MCInst` representation and exports x86 disassembly API entrypoints.
- **Important symbols/config:**
  - Translation helpers: `translateRegister`, `translateRM*`, `translateImmediate`, `translateOperand`, `translateInstruction`.
  - Public detail copy: `update_pub_insn`.
  - API: `X86_getInstruction`, `X86_init`.
  - Uses generated register/instruction enums (`X86GenRegisterInfo.inc`, `X86GenInstrInfo*.inc`).
- **Dependencies:** `X86DisassemblerDecoder.*`, `MCInst` APIs, mapping helpers (`X86Mapping`), `MCRegisterInfo`.
- **Integration role:** Middle bridge: decoder tables/bytes -> normalized `MCInst` operands suitable for syntax printers and Capstone detail output.
- **Risks:** Large immediate/opcode rewrite logic for SSE/AVX compare imm variants; addressing translation complexity (SIB/RIP/EIZ/RIZ); subtle mode/address-size edge behavior.
- **Study notes:** Start from `X86_getInstruction` call graph; verify how `translateImmediate` and `translateRMMemory` affect later printer behavior.

## `sources/gaming/wine/libs/capstone/arch/X86/X86Disassembler.h`
- **Purpose:** Public x86 disassembler interface for this module.
- **Important symbols/config:** `X86_getInstruction`, `X86_init`.
- **Dependencies:** `capstone.h`, `MCInst.h`, `MCRegisterInfo.h`, decoder common header.
- **Integration role:** Boundary header consumed by architecture registration/dispatch code.
- **Risks:** Minimal; API/ABI changes ripple widely.
- **Study notes:** Treat as stable contract, implementation lives in `X86Disassembler.c`.

## `sources/gaming/wine/libs/capstone/arch/X86/X86DisassemblerDecoder.c`
- **Purpose:** Core byte-level x86 decoder (prefix/opcode/ModRM/SIB/immediates), table-driven instruction ID resolution, and operand extraction.
- **Important symbols/config:**
  - Pipeline: `readPrefixes` -> `readOpcode` -> `getID`/`decode` -> `readOperands` -> `decodeInstruction`.
  - Table lookup helpers: `contextForAttrs`, `modRMRequired`, `decode`, `specifierForUID`.
  - Addressing parsers: `readModRM`, `readSIB`, `readDisplacement`.
  - Prefix legality: `checkPrefix` (notably lock-allowed opcode list).
  - Generated tables: `X86GenDisassemblerTables*.inc`, `X86Lookup16*.inc`.
- **Dependencies:** `X86DisassemblerDecoderCommon.h`, `X86Mapping.h`, generated instruction enums, decode tables.
- **Integration role:** Lowest-level architecture decoder feeding `InternalInstruction` to `X86Disassembler.c`.
- **Risks:** Very high complexity and many architecture exceptions (mandatory prefix interpretation, VEX/EVEX/XOP, 16/32/64 mode quirks, compressed displacement scaling, MOV CR/DR hacks); easy to break legality or decode selection.
- **Study notes:** Use the documented 7-step model in file header; then inspect `attrMask` construction in `getID` and operand consumption in `readOperands`.

## `sources/gaming/wine/libs/capstone/arch/X86/X86DisassemblerDecoder.h`
- **Purpose:** Decoder’s public/internal C interface and full `InternalInstruction` state definition.
- **Important symbols/config:**
  - Bitfield macros for ModRM/SIB/REX/VEX/EVEX/XOP extraction.
  - Core enums: register spaces (`Reg`, `EABase`, `SIBIndex`, `SIBBase`), displacement/prefix/mode/vector types.
  - `InternalInstruction` struct (decode state machine storage).
  - `decodeInstruction` prototype and `byteReader_t`.
- **Dependencies:** `X86DisassemblerDecoderCommon.h`, standard headers.
- **Integration role:** Shared contract between decoder implementation and translator (`X86Disassembler.c`).
- **Risks:** Struct layout/state semantics are fragile; zero-init assumptions are explicit and critical.
- **Study notes:** This header is the decoder data model; understanding `InternalInstruction` fields is prerequisite for debugging decode bugs.

## `sources/gaming/wine/libs/capstone/arch/X86/X86DisassemblerDecoderCommon.h`
- **Purpose:** Shared decode-table schema and enums used by both table generator output and runtime decoder.
- **Important symbols/config:**
  - Table symbol indirection macros (`INSTRUCTIONS_SYM`, `ONEBYTE_SYM`, etc.).
  - Attribute bits (`ATTR_*`) and normalized instruction contexts (`IC_*`).
  - Decode taxonomy: `OpcodeType`, `ModRMDecisionType`.
  - Operand encoding/type enums (`ENCODING_*`, `TYPE_*`), helpers `CASE_ENCODING_RM`, `CASE_ENCODING_VSIB`, `X86_MAX_OPERANDS`.
- **Dependencies:** None external; consumed broadly.
- **Integration role:** Semantic glue between generated decode tables and runtime decision logic.
- **Risks:** Any enum drift vs generated tables is catastrophic.
- **Study notes:** Keep this open while reading `getID`, `decode`, and operand read/translate paths.

## `sources/gaming/wine/libs/capstone/arch/X86/X86GenRegisterInfo.inc`
- **Purpose:** Auto-generated register metadata (IDs, classes, descriptors, diff/subreg lists, class bitsets).
- **Important symbols/config:**
  - Register enum values (`X86_*`, `X86_NUM_TARGET_REGS`).
  - Register class IDs and class membership arrays.
  - Descriptor arrays used by `MCRegisterInfo_InitMCRegisterInfo`.
- **Dependencies:** Included under feature macros (`GET_REGINFO_ENUM`, `GET_REGINFO_MC_DESC`).
- **Integration role:** Foundational mapping for decode/print/init paths; supports register sizing/class lookup and naming indirection.
- **Risks:** Generated artifact, not hand-maintained; local edits are brittle and will be overwritten/regenerated.
- **Study notes:** Use as authoritative numeric mapping when tracing register IDs across decoder/printer code.

## `sources/gaming/wine/libs/capstone/arch/X86/X86GenRegisterName.inc`
- **Purpose:** Auto-generated register-ID to assembler-string mapping function.
- **Important symbols/config:** `getRegisterName(unsigned RegNo)` with packed `AsmStrs` + `RegAsmOffset`; returns `NULL` in `CAPSTONE_DIET`.
- **Dependencies:** Called by printer (`printRegName`).
- **Integration role:** Final reg textualization layer for assembly output.
- **Risks:** Relies on `RegNo-1` indexing assumptions; DIET mode removes names (callers must tolerate null behavior path).
- **Study notes:** Treat as generated lookup table; debugging name output issues typically means upstream wrong register ID, not this file.

