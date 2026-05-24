# Research: sources/virtualization-containers/qemu/linux-user/arm/nwfpe/extended_cpdo.c

Source group: `group-036488-614a56fcee41`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/linux-user/arm/nwfpe/double_cpdo.c`
- **Purpose:** Executes FPA11 CPDO arithmetic when working precision is `typeDouble` (`float64` path).
- **Important symbols/config:** `DoubleCPDO()`, `MASK_ARITHMETIC_OPCODE`, `CONSTANT_FM`, `MONADIC_INSTRUCTION`, opcode cases like `ADF_CODE`, `RND_CODE`, `SQT_CODE`.
- **Dependencies:** `fpa11.h` state (`fpreg[]`, `fType[]`, `fp_status`), `fpopcode.h` decode macros/constants, SoftFloat `float64_*` ops and conversions.
- **Integration role:** Called by `EmulateCPDO()` after precision selection; writes result to `Fd`, updates `fType[Fd]=typeDouble`.
- **Risks:** `MNF/ABS` mutate sign via pointer-cast word twiddling (strict-aliasing/portability sensitivity); extended-source case is intentionally “should never happen”; many transcendental/deprecated ops are compiled out (`#if 0`), so opcodes decode as unsupported.
- **Study notes:** Behavior is largely mirror-symmetric with `single_cpdo.c`/`extended_cpdo.c`; compare these files to understand precision-specific differences only.

### `sources/virtualization-containers/qemu/linux-user/arm/nwfpe/extended_cpdo.c`
- **Purpose:** Executes CPDO arithmetic in extended precision (`floatx80`).
- **Important symbols/config:** `ExtendedCPDO()`, same arithmetic opcode switch as other CPDO handlers; sign/abs handled through `rFm.high` bit manipulation.
- **Dependencies:** SoftFloat `floatx80_*` arithmetic + conversion from single/double, `fpa11` register typing, `fpopcode` decode macros.
- **Integration role:** High-precision execution path chosen by `EmulateCPDO()` when operand precision escalates to extended.
- **Risks:** Deprecated operations still disabled (`#if 0`); `NRM_CODE` is a no-op but still returns success/type write, which may not match expectations of “normalize”.
- **Study notes:** This file is the reference for NaN/rounding behavior at max precision because all compares/conversions elsewhere often promote to `floatx80`.

### `sources/virtualization-containers/qemu/linux-user/arm/nwfpe/fpa11.c`
- **Purpose:** Global lifecycle + top-level opcode dispatcher for NWFPE in QEMU linux-user ARM.
- **Important symbols/config:** thread-local `__thread FPA11 *qemufpa`; `resetFPA11()`, `SetRoundingMode()`, `SetRoundingPrecision()`, `EmulateAll()`.
- **Dependencies:** `fpa11.h`, `fpopcode.h`, SoftFloat status APIs (`set_float_rounding_mode`, exception flags, NaN propagation/default-NaN setup).
- **Integration role:** Entry point from ARM emulation for FPA instructions; validates coprocessor number (must be 1 or 2), dispatches to `EmulateCPRT/CPDO/CPDT`, returns negative exception mask on FP exceptions.
- **Risks:** TLS global context must be set correctly per thread (`qemufpa=qfpa`); invalid CP number short-circuits; semantics intentionally diverge from historical Linux NWFPE in NaN details (documented in comments).
- **Study notes:** `initflag` lazy init is critical: reset + default rounding mode/precision only once per emulated thread state.

### `sources/virtualization-containers/qemu/linux-user/arm/nwfpe/fpa11.h`
- **Purpose:** Core NWFPE public interface and state layout contract.
- **Important symbols/config:** `FPA11` struct, `FPREG` union (must be 12 bytes), type tags (`typeSingle`, etc.), `GET_FPA11()`, inline ARM GPR/CPSR accessors, dispatcher prototypes.
- **Dependencies:** `cpu.h`/`CPUARMState`, `fpsr.h`, SoftFloat types/status, `qemu.h` for user memory helpers.
- **Integration role:** Shared contract across all NWFPE C files; defines ABI-sensitive layout matching user-space/kernel historical format.
- **Risks:** Comments explicitly warn not to reorder/change element sizes; layout drift would break compatibility assumptions.
- **Study notes:** `fType[8]` is central to dynamic precision routing and conversion decisions across CPDO/CPRT/CPDT.

### `sources/virtualization-containers/qemu/linux-user/arm/nwfpe/fpa11.inl`
- **Purpose:** Inline helpers for FPSR/FPCR register semantics.
- **Important symbols/config:** `readFPSR`, `writeFPSR`, `readFPCR`, `writeFPCR`, masks `MASK_SYSID`, `MASK_RFC`, `MASK_WFC`.
- **Dependencies:** `fpa11.h` + `fpsr.h` bit definitions.
- **Integration role:** Used by CPRT instructions (`WFS/RFS`, optional WFC/RFC path) to enforce read-only or writable bit behavior.
- **Risks:** FPCR behavior is partial/emulation-focused; only selected bits are surfaced/writable.
- **Study notes:** Good file to anchor understanding of architectural vs emulated control/status visibility.

### `sources/virtualization-containers/qemu/linux-user/arm/nwfpe/fpa11_cpdo.c`
- **Purpose:** CPDO orchestrator: selects execution precision and normalizes destination precision.
- **Important symbols/config:** `EmulateCPDO()`, `getDestinationSize()`, `SetRoundingMode()`, `SingleCPDO/DoubleCPDO/ExtendedCPDO`.
- **Dependencies:** `fpa11` register typing, opcode decode macros, SoftFloat conversion routines for post-op coercion.
- **Integration role:** Bridges decode-level destination precision and operand-driven computation precision; ensures final `Fd` matches instruction destination format.
- **Risks:** If register type metadata is stale/corrupt, precision selection can go wrong; constant-`Fm` path relies on `Fn` type for chosen operation precision.
- **Study notes:** This is the precision policy center; arithmetic implementations are mostly mechanics underneath.

### `sources/virtualization-containers/qemu/linux-user/arm/nwfpe/fpa11_cpdt.c`
- **Purpose:** Implements FP data transfer instructions (`LDF/STF/LFM/SFM`) including scalar and multi-register formats.
- **Important symbols/config:** `PerformLDF/STF/LFM/SFM`, load/store helpers per precision, `get_user_u32`/`put_user_u32`, addressing mode macros (`PREINDEXED`, `WRITE_BACK`, `BIT_UP_SET`).
- **Dependencies:** ARM register access helpers from `fpa11.h`, opcode macros in `fpopcode.h`, SoftFloat conversions, host endianness handling.
- **Integration role:** Memory interface for FP register file; updates ARM base register with optional write-back; handles PC-relative base correction (`+8`).
- **Risks:** Multiple `FIXME` comments: user memory access failures are ignored; potential silent faults/corruption propagation. Raw word packing/unpacking is endian-sensitive and brittle.
- **Study notes:** `loadMultiple/storeMultiple` use a 12-byte packed format with embedded type bits; important for legacy FPA save/restore compatibility.

### `sources/virtualization-containers/qemu/linux-user/arm/nwfpe/fpa11_cprt.c`
- **Purpose:** Implements CPRT class: int/float conversion, FPSR transfer, and compares.
- **Important symbols/config:** `EmulateCPRT()`, `PerformFLT()`, `PerformFIX()`, `PerformComparison()`, condition bits `CC_*`, compare modifiers `e_flag/n_flag`.
- **Dependencies:** `fpa11.inl` FPSR helpers, SoftFloat conversion/comparison/NaN checks, opcode macros.
- **Integration role:** Sets ARM condition codes (`writeConditionCodes`) for FPA compare instructions; provides scalar bridge between ARM GPRs and FP regs.
- **Risks:** NaN/unordered compare behavior is nuanced and partly inferred from legacy behavior; potential compatibility edge cases. FPCR read/write opcodes are compiled out.
- **Study notes:** All compares promote to `floatx80`, simplifying semantics but adding conversion overhead.

### `sources/virtualization-containers/qemu/linux-user/arm/nwfpe/fpopcode.c`
- **Purpose:** Defines immediate FP constants and small opcode decode helpers.
- **Important symbols/config:** `float{32,64,x80}Constant[]`, `getRegisterCount()`, `getDestinationSize()`.
- **Dependencies:** `fpopcode.h` masks, SoftFloat constant constructors/types.
- **Integration role:** Shared utility for CPDO/CPDT/CPRT decode and constant operand handling.
- **Risks:** Hardcoded constant table is small (indices 0..7); misuse with invalid `Fm` index would be unsafe (callers assume valid encoding).
- **Study notes:** Useful quick map for FPA “constant operand” semantics (0,1,2,3,4,5,0.5,10).

### `sources/virtualization-containers/qemu/linux-user/arm/nwfpe/fpopcode.h`
- **Purpose:** Central opcode/mask/macro specification for all FPA instruction classes in this emulator.
- **Important symbols/config:** CPDT/CPDO/CPRT masks, opcode constants (`ADF_CODE` etc.), register extract macros (`getFn/getFm/getFd/getRd`), rounding/precision encodings, condition-code constants, constant accessors.
- **Dependencies:** SoftFloat types for inline constant getters; consumed by every emulator source file.
- **Integration role:** Single source of truth for instruction decoding and dispatch logic.
- **Risks:** Macro-heavy decode is error-prone; `BIT_UP_CLEAR` references `BIT_DOWN` (not defined here), indicating dead/buggy macro if ever used.
- **Study notes:** Comments include full encoding tables; this header is the best starting point for opcode-level reasoning.

### `sources/virtualization-containers/qemu/linux-user/arm/nwfpe/fpsr.h`
- **Purpose:** Bitfield definitions for FPA status/control registers (`FPSR`/`FPCR`).
- **Important symbols/config:** system-id bits (`FP_EMULATOR`), trap-enable bits, system-control bits (`BIT_AC`, `BIT_EP`), cumulative exception flags, FPCR writable/reset masks (`MASK_RESET`, `MASK_WFC`, `MASK_RFC`).
- **Dependencies:** Included by `fpa11.h`, `fpopcode.c`, and inline register access helpers.
- **Integration role:** Governs how emulation exposes legacy FPA register semantics and compare behavior (`BIT_AC` use).
- **Risks:** Legacy terminology/bit semantics may not perfectly match modern SoftFloat exceptions; mapping gaps can create subtle behavior differences.
- **Study notes:** Distinguish FPSR cumulative flags from SoftFloat `fp_status` exception flags; both exist and are not identical mechanisms.

### `sources/virtualization-containers/qemu/linux-user/arm/nwfpe/meson.build`
- **Purpose:** Build integration for NWFPE sources in QEMU linux-user ARM target.
- **Important symbols/config:** `linux_user_ss.add(when: 'TARGET_ARM', if_true: files(...))`.
- **Dependencies:** Meson build graph; all listed C files compiled only for ARM linux-user.
- **Integration role:** Ensures emulator components are linked when target is ARM; excludes this subtree for non-ARM builds.
- **Risks:** Missing headers (`fpa11.inl`, `fpsr.h`) are not separately listed because they are includes; source list omissions would silently drop functionality.
- **Study notes:** Confirms active compilation unit set: `single/double/extended_cpdo`, dispatchers, cpdt/cprt, opcode helpers.

### `sources/virtualization-containers/qemu/linux-user/arm/nwfpe/single_cpdo.c`
- **Purpose:** Executes CPDO arithmetic when precision is single (`float32`).
- **Important symbols/config:** `SingleCPDO()`, same opcode switch family as double/extended handlers.
- **Dependencies:** `fpa11` register state/type tags, `fpopcode` decode macros/constants, SoftFloat `float32_*` operations.
- **Integration role:** Fastest/narrowest arithmetic path selected by `EmulateCPDO()` when operands do not require wider precision.
- **Risks:** Only accepts `typeSingle` inputs directly; unexpected type metadata yields failure. Deprecated transcendental/power/polar ops are disabled (`#if 0`).
- **Study notes:** Uses canonical SoftFloat helpers (`float32_chs`, `float32_abs`) instead of manual bit hacks, unlike double path sign/abs handling.

