# Research: sources/virtualization-containers/qemu/target/loongarch/tcg/constant_timer.c

Source group: `group-036727-adaf6083d4f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/target/loongarch/tcg/constant_timer.c`
- **Purpose:** Implements LoongArch “constant timer” behavior on top of QEMU virtual clock (`QEMU_CLOCK_VIRTUAL`) with a fixed 100MHz model (`TIMER_PERIOD = 10ns`).
- **Important symbols/config:** `TIMER_PERIOD`, `CONSTANT_TIMER_TICK_MASK`, `CONSTANT_TIMER_ENABLE`; functions `cpu_loongarch_get_constant_timer_counter`, `cpu_loongarch_get_constant_timer_ticks`, `cpu_loongarch_store_constant_timer_config`, `loongarch_constant_timer_cb`.
- **Dependencies:** QEMU timer APIs (`timer_mod`, `timer_del`, `timer_expire_time_ns`), CSR bitfield macros (`FIELD_EX64/FIELD_DP64`), IRQ path (`loongarch_cpu_set_irq`).
- **Integration role:** Backend for CSR timer helpers (`csrwr_tcfg`, `csrrd_tval`) and interrupt delivery (`IRQ_TIMER`).
- **Risks:** `expire - now` can underflow if callback timing/order is unexpected; behavior assumes strict CSR tick encoding and 10ns granularity.
- **Study notes:** Trace timer lifecycle with `CSR_TCFG.EN` and `CSR_TCFG.PERIODIC`; verify IRQ clear path in `csrwr_ticlr`.

## `sources/virtualization-containers/qemu/target/loongarch/tcg/csr_helper.c`
- **Purpose:** CSR read/write helper implementations for privileged LoongArch ops under TCG.
- **Important symbols/config:** `helper_csrwr_stlbps`, `helper_csrrd_pgd`, `helper_csrrd_tval`, `helper_csrwr_asid`, `helper_csrwr_tcfg`, `helper_csrwr_ticlr`, `helper_csrwr_pwcl`, `helper_csrwr_pwch`.
- **Dependencies:** CSR layout macros (`cpu-csr.h`), MMU/TLB operations (`check_ps`, `tlb_flush`), timer module, IRQ + BQL lock, guest error logging.
- **Integration role:** Enforces writable-bit policies and side effects (TLB flush, timer program, interrupt clear) when translated CSR instructions execute.
- **Risks:** Subtle reserved-field masking rules; incorrect `PS/PTBASE/PTEWIDTH` handling can desync guest expectation vs emulation.
- **Study notes:** Good file to map “architectural CSR semantics” vs “QEMU side effects,” especially ASID and timer-related writes.

## `sources/virtualization-containers/qemu/target/loongarch/tcg/fpu_helper.c`
- **Purpose:** Scalar floating-point helper layer, mapping LoongArch FP instructions to SoftFloat operations plus LoongArch-specific FCSR exception/rounding behavior.
- **Important symbols/config:** `restore_fp_status`, `ieee_ex_to_loongarch`, `update_fcsr0[_mask]`, `helper_set_rounding_mode`; broad helper families for arithmetic, comparisons, conversions, classify, fused ops.
- **Dependencies:** `fpu/softfloat.h`, FCSR macros (`GET_FP_ENABLES`, `SET_FP_CAUSE`, `UPDATE_FP_FLAGS`), exception path `do_raise_exception(EXCCODE_FPE)`.
- **Integration role:** Called by translated FP instructions from `translate.c`/generated trans files; centralizes IEEE/LoongArch semantic bridging.
- **Risks:** Many near-duplicate conversion helpers mean high maintenance drift risk; temporary rounding-mode switching must always restore mode correctly; NaN-boxing consistency is critical.
- **Study notes:** Review `update_fcsr0_mask` first, then one helper family (e.g., `ftintr*`) to understand common pattern + NaN invalid handling.

## `sources/virtualization-containers/qemu/target/loongarch/tcg/helper.h`
- **Purpose:** Declares TCG helper ABI for LoongArch via `DEF_HELPER*` macros (scalar core, CSR/TLB/IOCSR, FP, and large LSX/LASX vector surface).
- **Important symbols/config:** `DEF_HELPER_FLAGS_*` call flags (`TCG_CALL_NO_WG`, `TCG_CALL_NO_RWG_SE`, etc.); `#ifndef CONFIG_USER_ONLY` partitions privileged helpers.
- **Dependencies:** Consumed by generated helper metadata (`exec/helper-info.c.inc`) and translator-generated helper calls.
- **Integration role:** Contract file linking translation-time helper invocation signatures to C implementations.
- **Risks:** Signature drift between declarations and implementations can cause hard-to-debug runtime faults; very large surface increases review burden.
- **Study notes:** Treat as index: search by helper name from translation code to find implementation file quickly.

## `sources/virtualization-containers/qemu/target/loongarch/tcg/iocsr_helper.c`
- **Purpose:** Implements IOCSR memory-mapped reads/writes (byte/half/word/dword) through an IOCSR address space.
- **Important symbols/config:** `GET_MEMTXATTRS` requester-id tagging; helpers `helper_iocsrrd_{b,h,w,d}` and `helper_iocsrwr_{b,h,w,d}`.
- **Dependencies:** QEMU address-space accessors (`address_space_ld*/st*`), `env->address_space_iocsr`.
- **Integration role:** Backend for IOCSR instructions/helper declarations in `helper.h`.
- **Risks:** Assumes little-endian accessors for multi-byte operations; missing explicit fault handling (`NULL` MemTxResult pointer) may hide bus errors from this layer.
- **Study notes:** Verify where `address_space_iocsr` is initialized to understand platform/device routing.

## `sources/virtualization-containers/qemu/target/loongarch/tcg/meson.build`
- **Purpose:** Build wiring for LoongArch TCG sources, split between common TCG objects and system-only objects.
- **Important symbols/config:** `if 'CONFIG_TCG' not in config_all_accel`; `loongarch_ss` vs `loongarch_system_ss`.
- **Dependencies:** Meson target sets and generated sources (`gen`, `zlib` linkage).
- **Integration role:** Controls compilation inclusion; `constant_timer.c/csr_helper.c/iocsr_helper.c/tlb_helper.c` are excluded in user-mode builds.
- **Risks:** Misplacement between `loongarch_ss` and `loongarch_system_ss` can break user-only/system-only builds.
- **Study notes:** Use as quick map of source responsibility boundaries.

## `sources/virtualization-containers/qemu/target/loongarch/tcg/op_helper.c`
- **Purpose:** General non-vector, non-FP helpers: exceptions, bit ops, assert ops, CRC/CRC32C, CPUCFG, time read, privileged control-flow helpers (`ertn`, `idle`).
- **Important symbols/config:** `helper_raise_exception`, `helper_bitswap`, `helper_crc32/c`, `helper_rdtime_d`, `helper_ertn`, `helper_idle`.
- **Dependencies:** zlib `crc32`, QEMU `crc32c`, CSR field macros, `do_raise_exception`, constant timer counter.
- **Integration role:** Fills helper calls emitted by translator for miscellaneous instructions and privileged runtime behavior.
- **Risks:** `rdtime` privilege gating depends on `CSR_MISC` bits per PLV; `ertn` touches multiple critical CSRs and PC path (high regression sensitivity).
- **Study notes:** Pair `helper_ertn` with interrupt entry logic in `tcg_cpu.c` to verify save/restore symmetry.

## `sources/virtualization-containers/qemu/target/loongarch/tcg/tcg_cpu.c`
- **Purpose:** Defines LoongArch TCG CPU operations: exception raise/dispatch, interrupt execution, MMU index selection, TB state hooks, and `TCGCPUOps` registration.
- **Important symbols/config:** `do_raise_exception`, `loongarch_cpu_do_interrupt`, `loongarch_cpu_exec_interrupt`, `loongarch_get_tb_cpu_state`, `loongarch_tcg_ops`.
- **Dependencies:** CPU/translator core (`cpu_loop_exit_restore`, TB sync), CSR field macros, plugin callbacks, MMU helpers.
- **Integration role:** Central runtime control plane between translated code and QEMU execution loop.
- **Risks:** Interrupt/exception vector selection and CSR updates are complex; subtle bug here corrupts global guest control flow. Logging strings suggest heavy debug reliance.
- **Study notes:** Start from `do_raise_exception` call chain, then follow into `loongarch_cpu_do_interrupt` state transitions (CRMD/PRMD/ERA/TLBRERA).

## `sources/virtualization-containers/qemu/target/loongarch/tcg/tcg_loongarch.h`
- **Purpose:** Public TCG-side interface declarations for LoongArch translation/MMU helper entry points.
- **Important symbols/config:** `extern const TCGCPUOps loongarch_tcg_ops`, `loongarch_translate_init`, `loongarch_cpu_tlb_fill`, `loongarch_get_addr_from_tlb`.
- **Dependencies:** `cpu.h`, `cpu-mmu.h`; consumed across TCG source files.
- **Integration role:** Header boundary between translation/runtime modules and TLB subsystem.
- **Risks:** Interface drift if signatures change without synchronized callers.
- **Study notes:** Minimal but high-value map of key entry points.

## `sources/virtualization-containers/qemu/target/loongarch/tcg/tlb_helper.c`
- **Purpose:** Implements LoongArch software/hardware-assisted TLB behavior: lookup, fill/write/read/flush/invalidate, PTW interaction, MMU exception mapping.
- **Important symbols/config:** `check_ps`, `raise_mmu_exception`, `loongarch_tlb_search_cb`, `helper_tlbsrch/tlbwr/tlbfill/tlbclr/tlbflush/invtlb*`, `loongarch_cpu_tlb_fill`, `helper_lddir`, `helper_ldpte`, `loongarch_get_addr_from_tlb`.
- **Dependencies:** CSR/TLB bitfields, QEMU TLB APIs (`tlb_set_page`, flush helpers), PTW helpers (`loongarch_ptw`, `loongarch_check_pte`), guest random source.
- **Integration role:** Core address translation backend for instruction/data access in system emulation.
- **Risks:** Complex STLB/MTLB matching and page-size math (`PS`, `VPPN`, odd/even split) is error-prone; incorrect invalidation can cause stale translations; PTW A/D-bit update path has explicit FIXME.
- **Study notes:** Focus on three paths: search/match, exception mapping, and PTW-assisted refill. Validate how `TLBRE*` vs `TLBE*` CSRs are used during refill exceptions.

## `sources/virtualization-containers/qemu/target/loongarch/tcg/translate.c`
- **Purpose:** Main LoongArch instruction translation driver for TCG: decode loop, TB lifecycle hooks, register helpers, and inclusion of generated per-instruction translators.
- **Important symbols/config:** global TCG regs (`cpu_gpr`, `cpu_pc`, LL/SC state), `generate_exception`, `gen_goto_tb`, `loongarch_tr_*` callbacks, `loongarch_translate_init`.
- **Dependencies:** TCG core APIs, translator framework, generated decode/insn translation includes, helper metadata from `helper.h`.
- **Integration role:** Converts guest opcodes into TCG IR and helper calls; bridge between ISA decode and runtime helper implementations.
- **Risks:** Decoder/include-driven architecture means bugs can hide in generated `.inc`; correctness depends on `tb->flags` (PLV/PG/VA32/EUEN) propagation into context.
- **Study notes:** Read in order: context init (`loongarch_tr_init_disas_context`) -> `decode()` call site -> TB stop paths. Then inspect specific `insn_trans/*.inc` files for instruction families.

