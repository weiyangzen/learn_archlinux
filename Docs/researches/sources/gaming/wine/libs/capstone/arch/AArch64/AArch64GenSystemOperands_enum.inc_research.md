# Research: sources/gaming/wine/libs/capstone/arch/AArch64/AArch64GenSystemOperands_enum.inc

Source group: `group-020018-0af1157c46fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/libs/capstone/arch/AArch64/AArch64AddressingModes.h`

- **Purpose**
  - Central inline utilities for AArch64 operand encoding/decoding rules: shifts/extents, logical immediates, FP immediates, AdvSIMD modified immediates, SVE immediate helpers, and MOV alias checks.
- **Important symbols / configuration**
  - `AArch64_AM_ShiftExtendType` enum and helpers (`AArch64_AM_getShiftType`, `AArch64_AM_getExtendType`, `AArch64_AM_getArithExtendImm`, etc.).
  - Logical immediate pipeline: `AArch64_AM_processLogicalImmediate`, `AArch64_AM_encodeLogicalImmediate`, `AArch64_AM_decodeLogicalImmediate`, `AArch64_AM_isValidDecodeLogicalImmediate`.
  - AdvSIMD type predicates/encoders/decoders (`Type1`..`Type12`).
  - SVE helpers: identical-element mask checks, `isSVECpyImm*`, `AArch64_AM_isSVEMoveMaskPreferredLogicalImmediate`.
  - MOV alias checks: `isMOVZMovAlias`, `AArch64_AM_isMOVNMovAlias`, `AArch64_AM_isAnyMOVWMovAlias`.
- **Dependencies**
  - `../../MathExtras.h` for bit operations (`CountLeadingZeros_32`, `isShiftedMask_64`, etc.).
- **Integration role**
  - Used by disassembler/pretty-printer validation paths to reject invalid encoded immediates and to map between internal encodings and assembly forms.
- **Risks**
  - Many `default` branches assume unreachable states and return fallback values; bad inputs may silently map to invalid behavior if upstream validation regresses.
  - Heavy bit-twiddling logic is correctness-critical; subtle off-by-one/sign-extension errors can desync decode/print behavior.
- **Study notes**
  - Focus first on the logical-immediate algorithm (`N:immr:imms`) since multiple decoders depend on it.
  - Treat AdvSIMD type checks as pattern recognizers over 64-bit lane layouts.

---

## FILE: `sources/gaming/wine/libs/capstone/arch/AArch64/AArch64BaseInfo.c`

- **Purpose**
  - Small C-side helpers for base AArch64 operand/system-register string handling.
- **Important symbols / configuration**
  - `utostr(uint64_t X, bool isNeg, char *result)`: integer-to-string helper.
  - `AArch64SysReg_genericRegisterString(uint32_t Bits, char *result)`: formats unknown sysregs as `s<op0>_<op1>_c<CRn>_c<CRm>_<op2>`.
  - Guarded by `#ifdef CAPSTONE_HAS_ARM64`.
- **Dependencies**
  - `../../utils.h` for `cs_snprintf`; includes `AArch64BaseInfo.h` and `AArch64GenSystemOperands.inc`.
- **Integration role**
  - Fallback textual representation when a system register is not in named tables.
- **Risks**
  - `strncpy(result, BufPtr, sizeof(Buffer))` assumes destination is large enough (comment says so); misuse can still truncate or misuse caller buffers.
- **Study notes**
  - This file is intentionally minimal; most semantic mapping lives in generated system operand tables.

---

## FILE: `sources/gaming/wine/libs/capstone/arch/AArch64/AArch64BaseInfo.h`

- **Purpose**
  - Core AArch64 helper header: register-class remaps, condition code metadata, vector layout conversions, system operand mapper types, relocation-like operand flags, alias pattern structs.
- **Important symbols / configuration**
  - Register remaps: `getWRegFromXReg`, `getXRegFromWReg`, `getBRegFromDReg`, `getDRegFromBReg`.
  - Condition code enum `AArch64CC_CondCode` and helpers (`getInvertedCondCode`, `getCondCodeName`, `getNZCVToSatisfyCondCode`).
  - Vector layouts: `A64Layout_VectorLayout`, `AArch64VectorLayoutToString`, `AArch64StringToVectorLayout`.
  - Target operand flags `enum TOF` (`MO_PAGE`, `MO_GOT`, `MO_TLS`, etc.).
  - System alias structs and lookup declarations (`lookupATByEncoding`, `lookupSysRegByEncoding`, etc.).
  - Alias-printer support structs (`PatternsForOpcode`, `AliasPattern`, `AliasPatternCond`).
- **Dependencies**
  - `AArch64Mapping.h`, C runtime headers, generated enum include `AArch64GenSystemOperands_enum.inc`.
- **Integration role**
  - Shared contract layer between decoder, printer, and generated mapping tables.
- **Risks**
  - Large switch-based mapping functions are easy to desync from generated register enums.
  - `AArch64StringToVectorLayout` lacks `.h` branch in shown code (has `.b/.s/.d` but not `.h`), which can cause parse asymmetry if intentional/legacy.
- **Study notes**
  - Understand this file before touching disassembly text output; many naming/alias decisions flow from these enums and helpers.

---

## FILE: `sources/gaming/wine/libs/capstone/arch/AArch64/AArch64Disassembler.c`

- **Purpose**
  - Main AArch64 instruction decoder: consumes 32-bit opcodes, decodes via generated tables, and builds `MCInst` operands with architecture-specific fixups/validation.
- **Important symbols / configuration**
  - Entry points: `_getInstruction`, `AArch64_getInstruction`, `AArch64_init`, `AArch64_getFeatureBits`.
  - `AArch64_getFeatureBits` currently returns all bits set (`-1`): effectively enables all ISA features.
  - Extensive register-class decode helpers for GPR/FPR/SVE/SME composite registers.
  - Instruction-family decoders: loads/stores, pair/exclusive/auth loads, logical immediates, modified immediates, branch/ADR, system/pstate, SVE immediates, CPY/SET memory ops.
  - Includes generated decoder tables: `AArch64GenDisassemblerTables.inc`, instr/reg/subtarget enums.
- **Dependencies**
  - Capstone MC layer (`MCInst`, `MCDisassembler`, `MCRegisterInfo`, etc.), `AArch64AddressingModes.h`, `AArch64BaseInfo.h`, generated `.inc` tables.
- **Integration role**
  - Runtime core of ARM64 disassembly path; bridges bitfield extraction to semantically typed operands and printer-facing forms.
- **Risks**
  - “Enable all features” hack can decode instructions unavailable on real targets, reducing architectural fidelity.
  - Many `SoftFail` checks indicate architecturally unpredictable/unallocated encodings; downstream consumers must honor fail semantics.
  - High maintenance cost: manual special-case operand insertion for SME/SVE can drift as generated opcodes evolve.
- **Study notes**
  - Start from `_getInstruction` flow, then follow one decoder family (e.g., `DecodeSignedLdStInstruction`) to learn validation style.
  - Pay attention to operand ordering and tied operands; printer/alias logic depends on exact order.

---

## FILE: `sources/gaming/wine/libs/capstone/arch/AArch64/AArch64Disassembler.h`

- **Purpose**
  - Public interface for ARM64 disassembler module.
- **Important symbols / configuration**
  - `AArch64_init`, `AArch64_getInstruction`, `AArch64_getFeatureBits`.
- **Dependencies**
  - Capstone public header and internal MC headers.
- **Integration role**
  - Glue header used by architecture registration/dispatch code.
- **Risks**
  - Small API surface; main risk is mismatch with `.c` behavior (notably feature-bit policy).
- **Study notes**
  - Treat as stable ABI boundary for this architecture backend.

---

## FILE: `sources/gaming/wine/libs/capstone/arch/AArch64/AArch64GenRegisterName.inc`

- **Purpose**
  - Auto-generated register name resolver `getRegisterName(RegNo, AltIdx)` with packed string tables and offset tables.
- **Important symbols / configuration**
  - Name pools: `AsmStrsNoRegAltName`, `AsmStrsvlist1`, `AsmStrsvreg`.
  - Offset tables keyed by register number and alternate-name selector.
  - `AltIdx` switches among `AArch64_NoRegAltName`, `AArch64_vlist1`, `AArch64_vreg`.
  - `#ifndef CAPSTONE_DIET` gates full name data.
- **Dependencies**
  - Generated register enum ordering must match `RegNo-1` indexing assumptions.
- **Integration role**
  - Provides textual register names for disassembly output and alias rendering.
- **Risks**
  - Returning `(const char *)(sizeof(...))` in default switch case is a sentinel-ish non-string pointer; misuse could crash if caller doesn’t guard.
  - Table/index mismatch is catastrophic (wrong names or OOB).
- **Study notes**
  - Do not hand-edit; regenerate from TableGen source when register set changes.

---

## FILE: `sources/gaming/wine/libs/capstone/arch/AArch64/AArch64GenRegisterV.inc`

- **Purpose**
  - Auto-generated mapping table (size 673) from internal register ids to Capstone `ARM64_REG_V*` vector register ids where applicable.
- **Important symbols / configuration**
  - Dense integer array with many `0` entries and repeated `ARM64_REG_V0..V31` segments.
- **Dependencies**
  - Consumes/assumes stable internal register numbering from generated register info.
- **Integration role**
  - Likely used by detail-population/normalization layers to map typed SIMD registers into generic V-register view.
- **Risks**
  - Any register enum reordering without regenerating this table causes silent wrong mapping.
- **Study notes**
  - Interpret as data-only artifact; validate by spot-checking known Q/D/S/B register ids against expected V alias.

---

## FILE: `sources/gaming/wine/libs/capstone/arch/AArch64/AArch64GenSubtargetInfo.inc`

- **Purpose**
  - Auto-generated enumeration of AArch64 feature and tuning bits.
- **Important symbols / configuration**
  - `AArch64_Feature*` (ISA/extensions/micro-opts), `AArch64_HasV*Ops`, `AArch64_Tune*`, terminal `AArch64_NumSubtargetFeatures`.
- **Dependencies**
  - Consumed by generated decoder logic and feature predicates.
- **Integration role**
  - Compile-time index contract for subtarget feature bitsets.
- **Risks**
  - In this repository, runtime feature function returns all bits set, so these enums exist but are effectively bypassed during decode gating.
- **Study notes**
  - Useful for understanding intended gating even if current runtime policy ignores it.

---

## FILE: `sources/gaming/wine/libs/capstone/arch/AArch64/AArch64GenSystemOperands.inc`

- **Purpose**
  - Large auto-generated system operand database and lookup functions for AT/DB/DC/IC/TLBI/PRFM/sysregs/PSTATE/SVE predicate patterns/SVCR/BTI/exact FP immediates.
- **Important symbols / configuration**
  - Data arrays (`ATsList`, `SysRegsList`, etc.) plus `lookup*ByEncoding` functions.
  - Lookups generally use sorted `IndexType` arrays and `binsearch_IndexTypeEncoding`.
  - SysReg entries include access metadata (`Readable`, `Writeable`), plus instruction operand-specific aliases requiring registers/immediates.
- **Dependencies**
  - `ARR_SIZE`, `binsearch_IndexTypeEncoding`, struct typedefs from `AArch64BaseInfo.h`.
- **Integration role**
  - Backbone for decoding/printing named system operands and validating encodings.
- **Risks**
  - Duplicate encodings with different semantic names (e.g., read vs write forms) require caller-context correctness.
  - Regeneration mismatch can break printer/decode parity.
- **Study notes**
  - For debugging system-register output, trace from instruction decoder immediate -> `lookup*ByEncoding` -> fallback `genericRegisterString`.

---

## FILE: `sources/gaming/wine/libs/capstone/arch/AArch64/AArch64GenSystemOperands_enum.inc`

- **Purpose**
  - Small auto-generated enums for PSTATE immediate values and exact FP immediate symbolic values.
- **Important symbols / configuration**
  - `enum PStateValues` (`AArch64PState_*`) and `enum ExactFPImmValues`.
- **Dependencies**
  - Included by `AArch64BaseInfo.h` and used by decoder checks (`DecodeSystemPStateInstruction`).
- **Integration role**
  - Shared numeric constants to keep instruction decode checks aligned with system-operand tables.
- **Risks**
  - If this enum drifts from `AArch64GenSystemOperands.inc` names/encodings, pstate decode validation may incorrectly fail/pass.
- **Study notes**
  - Minimal but critical constants; easy to overlook during upgrades.

