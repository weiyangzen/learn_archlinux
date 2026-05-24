# Research: sources/gaming/wine/libs/capstone/arch/ARM/ARMAddressingModes.h

Source group: `group-020020-8ef254d6e9f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/libs/capstone/arch/ARM/ARMAddressingModes.h`
- **Purpose:** Header-only utility layer for ARM/Thumb addressing/immediate encodings and decodings used across decode/print paths.
- **Important symbols/config:** `ARM_AM_ShiftOpc`, `ARM_AM_AddrOpc`, `ARM_AM_AMSubMode`; AM2/AM3/AM5 pack/unpack helpers; ARM shifter-immediate helpers (`getSOImmVal*`, two-part checks); Thumb/Thumb2 immediate helpers (`getT2SOImmVal*`); NEON modified immediate helpers (`createNEONModImm`, `ARM_AM_decodeNEONModImm`); FP immediate expansion (`getFPImmFloat`).
- **Dependencies:** `capstone/platform.h`; `MathExtras.h` for bit primitives (`CountTrailingZeros_32`, `CountLeadingZeros_32`).
- **Integration role:** Used by disassembler decode callbacks to build canonical packed immediates and by other ARM backend components that need stable ARM encoding semantics.
- **Risks:** Many safety assertions are commented out; several APIs assume caller prevalidation (e.g., two-part immediate helpers); invalid enums often degrade to sentinel values (`-1`, `""`) rather than hard failure.
- **Study notes:** Cross-check immediate rules against ARM ARM sections referenced in comments (especially Thumb-2 A6.3.2) and track how packed immediates are later interpreted by printer/mapping code.

### FILE: `sources/gaming/wine/libs/capstone/arch/ARM/ARMBaseInfo.h`
- **Purpose:** Central ARM target constants/enums/helpers shared by decode/MC layers without pulling full codegen dependencies.
- **Important symbols/config:** Condition codes (`ARMCC_CondCodes` + opposite/string helpers), barrier option string helpers, low-register test, index/address mode enums (`ARMII_IndexMode`, `ARMII_AddrMode`), operand relocation flags (`ARMII_TOF`), large ARM instruction-format/bitfield flag block, M-class sysreg metadata (`MClassSysReg`) and lookup helpers.
- **Dependencies:** `capstone/arm.h`; generated register enums from `ARMGenRegisterInfo.inc`.
- **Integration role:** Provides canonical numeric contracts used by disassembler callbacks and instruction metadata interpretation.
- **Risks:** Some converters rely on non-obvious transforms (e.g., memory barrier `val + 1` mapping); `ARMII_AddrModeToString` has no explicit default branch; M-class feature matching is fixed-size (`FeaturesRequired[2]`), so extensibility is constrained.
- **Study notes:** Keep a mapping sheet between these enums and ARM encoding fields; this file is the key reference when reverse-reading decode callbacks.

### FILE: `sources/gaming/wine/libs/capstone/arch/ARM/ARMDisassembler.c`
- **Purpose:** Main ARM/Thumb decode engine for Capstone’s ARM backend, combining generated decode tables with manual operand/instruction fixups.
- **Important symbols/config:**  
  - IT block state machine (`ITStatus_*`) for Thumb predicates.  
  - Decode status combiner `Check()` and `SoftFail` handling.  
  - Entry pipelines: `_ARM_getInstruction`, `_Thumb_getInstruction`, public wrappers `ARM_getInstruction`, `Thumb_getInstruction`.  
  - Feature gating hook `ARM_getFeatureBits()` (explicitly “hacky” and permissive).  
  - Large set of `Decode*` callbacks for register classes, addressing modes, immediates, NEON/VFP/coprocessor/system ops, and ambiguity rewrites (`CPS`, `RFE/SRS`, `SETPAN`, etc.).
- **Dependencies:** `ARMAddressingModes.h`, `ARMBaseInfo.h`, MC layer headers (`MCInst`, `MCDisassembler`, `MCInstrDesc`, `MCRegisterInfo`), Capstone private structures, and generated files (`ARMGenDisassemblerTables.inc`, `ARMGenInstrInfo.inc`, `ARMGenRegisterInfo.inc`, `ARMGenSubtargetInfo.inc`).
- **Integration role:** Core runtime decoder from raw bytes to `MCInst`+Capstone detail operands; central point where architecture constraints and unpredictable/undefined cases are enforced or downgraded.
- **Risks:**  
  - `SoftFail` frequently propagates to caller-visible “success” (`bool` true when not hard fail), so consumers must treat results carefully.  
  - Mode/feature policy is intentionally broad; may decode instructions beyond strict architectural availability.  
  - Heavy manual opcode mutation and operand insertion order are brittle and regression-prone.  
  - Endianness and mixed ARM/Thumb/VFP/NEON table fallbacks are complex and easy to break with generator changes.
- **Study notes:** Read in this order: top-level decode flow, IT predicate post-pass, register-class decoders, then specialized instruction decoders. Validate behavior with mode-specific tests (ARM/Thumb, v7/v8, M-class, big-endian).

### FILE: `sources/gaming/wine/libs/capstone/arch/ARM/ARMDisassembler.h`
- **Purpose:** Public ARM disassembler interface for this backend.
- **Important symbols/config:** `ARM_init`, `ARM_getInstruction`, `Thumb_getInstruction`, `ARM_getFeatureBits`.
- **Dependencies:** `capstone/capstone.h`, `MCRegisterInfo.h`.
- **Integration role:** Boundary between generic Capstone dispatch and ARM-specific decode implementation.
- **Risks:** API exposes only boolean success/fail, not `SoftFail` granularity directly; callers relying on strict validity need detail/status-aware handling upstream.
- **Study notes:** Pair this header with `_ARM_getInstruction` / `_Thumb_getInstruction` internals to understand what “success” means semantically.

