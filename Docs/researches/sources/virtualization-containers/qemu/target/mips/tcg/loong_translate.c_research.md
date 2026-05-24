# Research: sources/virtualization-containers/qemu/target/mips/tcg/loong_translate.c

Source group: `group-036736-935cdb781633`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/target/mips/tcg/dsp_helper.c`

- **Purpose:** Implements a large set of MIPS DSP ASE helper routines used by TCG-translated instructions, including saturating arithmetic, packed lane ops, shifts, multiply/accumulate, compare-pick, bit manipulation, accumulator extract/insert, and DSPControl access.
- **Important symbols/config:** `DSP32Value`/`DSP64Value` lane unions; overflow/carry helpers (`set_DSPControl_overflow_flag`, `set_DSPControl_carryflag`); position/EFI fields in `DSPControl`; many instruction-family macros (`MIPSDSP32_BINOP_ENV`, `SHIFT_*`, `DP_*`, etc.); `TARGET_MIPS64` branches alter field widths and helper availability.
- **Dependencies:** `cpu.h` (`CPUMIPSState`, HI/LO/DSPControl), `exec/helper-proto.h` (helper ABI), `qemu/bitops.h` (`extract64`, `deposit64`), target compile-time width macros.
- **Integration role:** Backend execution layer for decoded DSP instructions; translator emits calls to these helpers and they update architectural state (`gpr`, `HI/LO`, DSP flags).
- **Risks:** Very macro-dense code with repeated bit math and manual sign/overflow handling; correctness is sensitive to edge cases (`INT_MIN`, shift-by-0, saturating boundaries, 32/64-bit mode differences). DSPControl bit positions are spread across many helpers, increasing maintenance risk.
- **Study notes:** Trace one instruction family end-to-end (decode -> `helper_*` macro expansion -> internal `mipsdsp_*` primitive). Focus on DSPControl bits 13/14/16+/20+/22/23/24+ and accumulator semantics.

## FILE: `sources/virtualization-containers/qemu/target/mips/tcg/exception.c`

- **Purpose:** Central MIPS exception raise/dispatch helpers for TCG execution.
- **Important symbols/config:** `exception_resume_pc()` handles delay-slot and MIPS16 PC reconstruction; `helper_raise_exception*`; `helper_wait`; `mips_cpu_synchronize_from_tb`; exception name table `excp_names`.
- **Dependencies:** `cpu.h`/`internal.h` (CPU/env flags), `exec/translation-block.h`, `cpu_loop_exit_restore`, logging via `qemu/log.h`.
- **Integration role:** Used by helpers/translators to terminate TB execution and enter exception flow with correct `exception_index`, `error_code`, and PC context.
- **Risks:** Delay-slot and ISA-mode PC reconstruction must stay exact or guest control flow/debugging breaks. `helper_wait` relies on interrupt wake semantics.
- **Study notes:** Verify interactions between `MIPS_HFLAG_BMASK/B16/M16`, TB flags, and resume PC in exception-heavy workloads.

## FILE: `sources/virtualization-containers/qemu/target/mips/tcg/fpu_helper.c`

- **Purpose:** Implements MIPS FPU instruction semantics (scalar, paired-single, r6 compare variants, convert/round modes, special recip/rsqrt flows) plus FCR register access behavior.
- **Important symbols/config:** `helper_cfc1`/`helper_ctc1`; `update_fcr31()` and `ieee_to_mips_xcpt()` are core exception/flag bridge from SoftFloat to MIPS FCR31; many helpers call `update_fcr31(GETPC())` after arithmetic.
- **Dependencies:** SoftFloat (`fpu/softfloat.h`), MIPS CPU/FPU state (`active_fpu`, `CP0_Config5`, `CP0_Status`), exception helpers, rounding-mode save/restore helpers.
- **Integration role:** Arithmetic/compare backend for translated COP1/COP1X/etc ops; ensures IEEE exceptions map to MIPS cause/enable/flag behavior and can raise `EXCP_FPE`.
- **Risks:** High duplication across S/D/PS and 2008/non-2008 paths can drift; exception flag clearing/re-merging in paired operations is subtle; privileged feature-gate logic for UFR/FRE must align with ISA revisions.
- **Study notes:** Treat `update_fcr31` as the key invariant. Audit one conversion path and one compare macro family to confirm exact NaN/unordered behavior.

## FILE: `sources/virtualization-containers/qemu/target/mips/tcg/godson2.decode`

- **Purpose:** Decodetree spec for Godson2/Godson2E 64-bit integer extension ops (mul/div/mod variants writing GPR `rd`).
- **Important symbols/config:** Argument set `&muldiv rs rt rd`; opcode patterns for `MULTu_G`, `DMULTu_G`, `DIV*_G`, `MOD*_G`.
- **Dependencies:** Consumed by `decodetree.process(... --static-decode=decode_godson2)` and included in translator.
- **Integration role:** Front-end decode table feeding `loong_translate.c` trans_* handlers.
- **Risks:** Opcode pattern overlap with other extension spaces must remain disambiguated by feature flags.
- **Study notes:** Compare with `loong-ext.decode` to see same semantic mnemonics under different encodings.

## FILE: `sources/virtualization-containers/qemu/target/mips/tcg/lcsr.decode`

- **Purpose:** Decodetree spec for Loongson CSR-related instructions.
- **Important symbols/config:** Format `&r rs rt rd sa`, reduced form `@rs_rd` with `rt=0 sa=0`; opcodes `CPUCFG`, `RDCSR/WRCSR`, `DRDCSR/DWRCSR`.
- **Dependencies:** Built via `--decode=decode_ase_lcsr`; consumed by `lcsr_translate.c`.
- **Integration role:** Declarative instruction matching for CSR access/CPU config ops.
- **Risks:** Privileged instruction decode is simple, so enforcement must be done in translation/helpers (not decode).
- **Study notes:** Track which operand is treated as CSR address vs value in translator helpers.

## FILE: `sources/virtualization-containers/qemu/target/mips/tcg/lcsr_translate.c`

- **Purpose:** TCG translation for Loongson CSR instructions decoded from `lcsr.decode`.
- **Important symbols/config:** `trans_CPUCFG`; generic `gen_rdcsr`/`gen_wrcsr` wrappers; `TRANS(...)` macro bindings to helper generators; `CONFIG_USER_ONLY` stubs return `false`.
- **Dependencies:** `translate.h` register load/store helpers; helper generators from `exec/helper-gen.h`; auto decoder include `decode-lcsr.c.inc`; privilege check via `check_cp0_enabled`.
- **Integration role:** Bridges decoded CSR opcodes to runtime helpers (`gen_helper_lcsr_*`) and enforces privilege at translate time.
- **Risks:** Operand mapping (`rs` as CSR index, `rd` as data in writes) is non-obvious and easy to regress; behavior differs between system/user builds.
- **Study notes:** Verify translator argument mapping against helper signatures before changing decode formats.

## FILE: `sources/virtualization-containers/qemu/target/mips/tcg/ldst_helper.c`

- **Purpose:** Runtime helpers for complex/unaligned/atomic load-store forms not emitted as plain TCG memory ops.
- **Important symbols/config:** LL/LLD atomic load helpers set `llval`, `CP0_LLAddr`, `lladdr`; `helper_swl/swr` and `sdl/sdr` byte-wise partial stores; `helper_lwm/swm` and `ldm/sdm` multiple-register transfers; endianness handling in `get_lmask`.
- **Dependencies:** MMU/ldst APIs (`cpu_ld*_*`, `cpu_st*_*`, memop index), probe APIs (`probe_access_full`), TLB structures (`CPUTLBEntryFull`), config guards `CONFIG_USER_ONLY`/`TARGET_MIPS64`.
- **Integration role:** Ensures architecturally correct semantics and fault attribution for tricky memory instructions.
- **Risks:** Byte-step logic (`dir`, masks) is endianness-sensitive; LL address tracking correctness is critical for SC behavior; multi-reg transfer ordering affects exception restart behavior.
- **Study notes:** Test unaligned helpers on both endian modes and fault-in-middle scenarios.

## FILE: `sources/virtualization-containers/qemu/target/mips/tcg/lmmi_helper.c`

- **Purpose:** Emulates Loongson Multimedia Instructions (packed SIMD-like integer ops on 64-bit values).
- **Important symbols/config:** `LMIValue` lane union; saturation macros (`SATSB/SATUB/...`); host-endian lane index fixup via `BYTE_ORDER_XOR`; broad helper set for packed add/sub, compare, shuffle, unpack, shifts, multiply, reductions.
- **Dependencies:** Minimal (`cpu.h`, helper ABI) and pure integer operations.
- **Integration role:** Execution backend for Loongson MM instructions emitted by translator.
- **Risks:** Packed-lane signedness/width correctness must match ISA exactly; some loops are easy to mis-size in byte ops; endianness abstraction relies on careful index xor usage.
- **Study notes:** Prioritize validation of compare and min/max signedness semantics against spec and hardware tests.

## FILE: `sources/virtualization-containers/qemu/target/mips/tcg/loong-ext.decode`

- **Purpose:** Decodetree spec for Loongson 64-bit extension integer ops (mul/div/mod families).
- **Important symbols/config:** Same semantic op names as Godson2 decode (`*_G`) under different opcode map; `&muldiv rs rt rd !extern`.
- **Dependencies:** Built with `--static-decode=decode_loong_ext`; consumed by Loongson translation path.
- **Integration role:** Alternate decode source selected by CPU feature flags (`ASE_LEXT`) in translator.
- **Risks:** Shared mnemonics across decode files can confuse maintenance; correctness depends on feature gating in dispatcher.
- **Study notes:** Keep a mapping table of opcode-space vs feature bit (`INSN_LOONGSON2E` vs `ASE_LEXT`).

## FILE: `sources/virtualization-containers/qemu/target/mips/tcg/loong_translate.c`

- **Purpose:** TCG translation for Loongson/Godson integer extension instructions (GPR-result mul/div/mod).
- **Important symbols/config:** `gen_lext_DIV_G`, `gen_lext_DIVU_G`, `gen_lext_MOD_G`, `gen_lext_MODU_G`, `gen_lext_MULT_G`; edge-case handling for divide-by-zero and MIN/-1; dispatcher `decode_ext_loongson`.
- **Dependencies:** Auto decoders `decode-godson2.c.inc` and `decode-loong-ext.c.inc`; register access helpers from `translate.h`; CPU feature flags (`INSN_LOONGSON2E`, `ASE_LEXT`).
- **Integration role:** Connects decode tables to generated TCG ops; enforces 64-bit availability and ISA-feature selection.
- **Risks:** Signed/unsigned and 32-bit truncation behavior differs per op and must match hardware quirks (e.g., return zero on divide-by-zero paths here). Feature dispatch ordering matters.
- **Study notes:** Compare generated behavior with classic MIPS DIV/MOD semantics to avoid assuming HI/LO behavior; these instructions write `rd` directly.

## FILE: `sources/virtualization-containers/qemu/target/mips/tcg/meson.build`

- **Purpose:** Build wiring for MIPS TCG target decode generation and source compilation.
- **Important symbols/config:** `decodetree.process` entries for `lcsr.decode`, `godson2.decode`, `loong-ext.decode` etc.; conditional source inclusion by `TARGET_MIPS64`; `have_system` subdir inclusion.
- **Dependencies:** Meson `decodetree` generator and target source set `mips_ss`.
- **Integration role:** Ensures generated decoders are built and translator/helper files are compiled into the MIPS target.
- **Risks:** Missing/incorrect decoder registration silently breaks instruction availability; wrong `TARGET_MIPS64` partition can hide Loongson paths.
- **Study notes:** When adding new extension opcodes, update decode file and ensure corresponding translator/helper file is listed in the correct conditional block.

