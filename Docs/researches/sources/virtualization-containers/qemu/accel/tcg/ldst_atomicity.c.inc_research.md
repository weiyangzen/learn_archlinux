# Research: sources/virtualization-containers/qemu/accel/tcg/ldst_atomicity.c.inc

Source group: `group-036065-9eed66c62e16`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/accel/tcg/atomic_common.c.inc`
- **Purpose:** Defines TCG-callable atomic helper entry points and shared post-RMW plugin tracing.
- **Important symbols/configuration:** `atomic_trace_rmw_post`, `CMPXCHG_HELPER`, `ATOMIC_HELPER`, `GEN_ATOMIC_HELPERS`, `HAVE_CMPXCHG128`, `GETPC()`.
- **Dependencies:** `cpu_atomic_*_mmu` backends, plugin APIs (`qemu_plugin_vcpu_mem_cb`), `MemOpIdx`, `CPUArchState`.
- **Integration role:** Thin ABI bridge from generated helper calls (`HELPER(atomic_*)`) to MMU-aware atomic implementations, while emitting plugin read/write events for RMW sequences.
- **Risks:** Macro-generated function matrix is easy to desynchronize from backend naming; 128-bit coverage is compile-time conditional and can vary by host build features.
- **Study notes:** Trace one op end-to-end (`HELPER(atomic_fetch_addl_le)` -> `cpu_atomic_fetch_addl_le_mmu`) to validate naming and call conventions.

## `sources/virtualization-containers/qemu/accel/tcg/atomic_template.h`
- **Purpose:** Template that generates atomic MMU helpers across data widths and endianness variants.
- **Important symbols/configuration:** `DATA_SIZE`, `SUFFIX`, `DATA_TYPE`, `ABI_TYPE`, `END`, `BSWAP`, `ATOMIC_NAME(...)`, `GEN_ATOMIC_HELPER(_FN)`, `smp_mb()`.
- **Dependencies:** `atomic_mmu_lookup`, `qatomic_*`, `atomic16_*`, `ATOMIC_MMU_CLEANUP`, tracing hook `atomic_trace_rmw_post`.
- **Integration role:** Produces host-endian and reverse-host-endian implementations for cmpxchg/xchg/fetch-op/add-op/min/max families, including cmpxchg-loop implementations where primitives are unavailable.
- **Risks:** High macro complexity; subtle correctness relies on barrier placement and consistent byte-swapping in reverse-endian paths; trace payload currently logs operand values, not always final written value for transform ops.
- **Study notes:** Expand one `DATA_SIZE` case (e.g., 4) mentally to understand generated concrete symbol names and endian split.

## `sources/virtualization-containers/qemu/accel/tcg/backend-ldst.h`
- **Purpose:** Target-agnostic memory-order barrier helpers for TCG load/store paths.
- **Important symbols/configuration:** `tcg_req_mo`, `cpu_req_mo`, `TCG_TARGET_DEFAULT_MO`, `guest_default_memory_order`.
- **Dependencies:** `tcg-target-mo.h`, `CPUState->cc->tcg_ops`.
- **Integration role:** Applies host `smp_mb()` only when guest ordering exceeds target default ordering.
- **Risks:** Misconfigured `guest_default_memory_order` in target ops can silently under/over-serialize memory accesses.
- **Study notes:** Verify target `guest_default_memory_order` values when debugging weak-ordering guest failures.

## `sources/virtualization-containers/qemu/accel/tcg/cpu-exec-common.c`
- **Purpose:** Shared TCG execution-loop utilities and exit helpers.
- **Important symbols/configuration:** `tcg_allowed`, `curr_cflags`, `cpu_loop_exit*`, `CF_NO_GOTO_TB`, `CF_SINGLE_STEP`, `one_insn_per_tb`, `EXCP_ATOMIC`.
- **Dependencies:** CPU logging flags, plugin helper disable path, longjmp (`siglongjmp`).
- **Integration role:** Centralizes cflags derivation and safe exits from translated execution back to loop control.
- **Risks:** Exit paths rely on restoring side conditions (`can_do_io`, plugin mem helper state); missing a reset can create hard-to-reproduce control-flow bugs.
- **Study notes:** Map all callers of `cpu_loop_exit_atomic` to understand serial fallback behavior.

## `sources/virtualization-containers/qemu/accel/tcg/cpu-exec.c`
- **Purpose:** Main TCG execution engine: TB lookup/generation, chaining, interrupt/exception handling, and atomic-step fallback.
- **Important symbols/configuration:** `tb_lookup`, `cpu_tb_exec`, `cpu_exec_loop`, `cpu_exec_step_atomic`, `tb_add_jump`, `cpu_handle_interrupt/exception`, `CF_*`, `TB_EXIT_*`, icount/alignment helpers.
- **Dependencies:** TB hash/cache (`tb_ctx`, jump cache), TCG runtime entry (`tcg_qemu_tb_exec`), replay/icount subsystems, BQL/RCU/mmap locks, target hooks via `TCGCPUOps`.
- **Integration role:** Orchestrates runtime execution lifecycle from TB dispatch through async events and debug semantics.
- **Risks:** Heavy concurrency and longjmp control flow; subtle ordering bugs around interrupt flags and `exit_request`; TB chaining invalidation correctness is critical.
- **Study notes:** Start from `cpu_exec()` and follow one loop iteration including TB miss, `tb_gen_code`, and re-entry conditions.

## `sources/virtualization-containers/qemu/accel/tcg/cputlb.c`
- **Purpose:** Core softmmu TLB subsystem plus MMU lookup and generic load/store helper implementations.
- **Important symbols/configuration:** TLB init/resize/flush APIs, `tlb_set_page_full`, `probe_access_internal`, `mmu_lookup`, `atomic_mmu_lookup`, `do_ld*/do_st*`, `TLB_*` flags, victim TLB, plugin lookup support.
- **Dependencies:** memory API (`MemoryRegion`, `address_space_translate_for_iotlb`), TB invalidation/jump-cache clearing, target MMU hooks (`tlb_fill_align`/`tlb_fill`), atomic helpers/templates (`ldst_atomicity.c.inc`, `atomic_template.h`).
- **Integration role:** Hot-path address translation and access execution for translated code and helpers, including watchpoints, notdirty code-write tracking, MMIO dispatch, and atomic constraints.
- **Risks:** Extremely correctness-sensitive concurrency path; resize can invalidate pointers mid-operation; cross-page and mixed-atomicity behavior is subtle; plugin memory callback forcing MMIO-like slow path impacts performance.
- **Study notes:** Focus first on `probe_access_internal` and `mmu_lookup` before load/store specializations; then review flush/invalidation coupling with jump cache.

## `sources/virtualization-containers/qemu/accel/tcg/icount-common.c`
- **Purpose:** TCG instruction-count virtual time accounting and warp/alignment control.
- **Important symbols/configuration:** `use_icount` modes (`DISABLED`, `PRECISE`, `ADAPTATIVE`), `icount_time_shift`, `icount_sleep`, `icount_align_option`, warp timers/checkpoints.
- **Dependencies:** timers state/seqlock, replay checkpoints, runstate/qtest, CPU kick/clock notify.
- **Integration role:** Keeps virtual time coherent with executed instructions and optionally real-time alignment.
- **Risks:** Adaptive algorithm is intentionally approximate and can oscillate; misconfiguration combinations (`align`, `sleep`, `shift=auto`) are explicitly guarded.
- **Study notes:** Correlate `icount_update()` callsites in exec loop with timer-based adjustments to understand drift correction.

## `sources/virtualization-containers/qemu/accel/tcg/internal-common.h`
- **Purpose:** Internal cross-file declarations and small inline helpers for TCG execution internals.
- **Important symbols/configuration:** `cpu_in_serial_context`, `cpu_plugin_mem_cbs_enabled`, TB/TLB function prototypes, `assert_memory_lock`.
- **Dependencies:** `CPUState`/TB structures, build-mode guards (`CONFIG_USER_ONLY`, `CONFIG_PLUGIN`).
- **Integration role:** Shared contract header linking execution, TB, and TLB modules.
- **Risks:** Inlines encode policy assumptions (serial context, plugin callback state) used in atomicity and helper slow paths.
- **Study notes:** Treat this as a map of core inter-module entry points.

## `sources/virtualization-containers/qemu/accel/tcg/ldst_atomicity.c.inc`
- **Purpose:** Atomicity-aware primitive load/store building blocks for misaligned/compound accesses.
- **Important symbols/configuration:** `required_atomicity`, `load_atom_*`, `store_atom_*`, `MO_ATOM_*` handling, `cpu_loop_exit_atomic` fallback.
- **Dependencies:** host atomic capabilities (`HAVE_ATOMIC128_*`, `HAVE_CMPXCHG128`), page checks (user mode), serial-context detection.
- **Integration role:** Ensures guest atomicity semantics are respected using best available host primitives, or forces serial re-execution when impossible.
- **Risks:** Misaligned atomic corner cases are complex; fallback to atomic-step execution can be performance-heavy and hard to diagnose.
- **Study notes:** Build a table of `MO_ATOM_*` vs alignment to reason about which fast path triggers.

## `sources/virtualization-containers/qemu/accel/tcg/ldst_common.c.inc`
- **Purpose:** Public/helper wrapper layer for MMU loads/stores and plugin memory callbacks.
- **Important symbols/configuration:** `helper_ld*/st*_mmu`, `cpu_ld*/st*_mmu`, `plugin_load_cb`, `plugin_store_cb`, i128 helper wrappers.
- **Dependencies:** `do_ld*/do_st*` implementations in `cputlb.c`, plugin callback enable checks.
- **Integration role:** Exposes consistent helper ABI to generated code and runtime C helpers, with optional plugin instrumentation.
- **Risks:** Callback overhead on hot paths; relies on strict `MemOp` size assertions for correctness.
- **Study notes:** Distinguish `helper_*` (TCG helper ABI) from `cpu_*` (direct C-side convenience with plugin hooks).

## `sources/virtualization-containers/qemu/accel/tcg/meson.build`
- **Purpose:** Build wiring for TCG acceleration sources.
- **Important symbols/configuration:** `have_tcg`, `tcg_ss`, `user_ss` vs `system_ss`, `plugins` option gating `plugin-gen.c`.
- **Dependencies:** Meson source-set composition.
- **Integration role:** Determines which files compile for user/system emulation and plugin-enabled builds.
- **Risks:** Build-mode divergence can hide regressions in rarely-built paths.
- **Study notes:** Useful for understanding why some files are system-only (`cputlb.c`, `icount-common.c`) vs shared.

## `sources/virtualization-containers/qemu/accel/tcg/monitor.c`
- **Purpose:** Exposes TCG JIT stats through QMP/HMP monitor interfaces.
- **Important symbols/configuration:** `qmp_x_query_jit`, `monitor_register_hmp_info_hrt("jit", ...)`.
- **Dependencies:** `tcg_enabled`, `tcg_dump_stats`, monitor/qapi text wrappers.
- **Integration role:** Diagnostics/observability surface for TCG internals.
- **Risks:** None major; guarded when accel is not TCG.
- **Study notes:** Pair with `tcg-stats.c` for actual reported metrics.

## `sources/virtualization-containers/qemu/accel/tcg/plugin-gen.c`
- **Purpose:** Injects plugin instrumentation into TCG op stream during TB translation.
- **Important symbols/configuration:** marker ops (`INDEX_op_plugin_cb`, `INDEX_op_plugin_mem_cb`), phases (`PLUGIN_GEN_FROM_*`), mem-helper enable/disable, callback injectors.
- **Dependencies:** TCG op manipulation, plugin callback descriptors/arrays, CPUState plugin fields.
- **Integration role:** Bridges translation-time plugin requests into runtime callback execution code with per-insn/per-mem granularity.
- **Risks:** State-lifetime complexity (`plugin_mem_cbs` arrays copied and freed later); incorrect marker handling can leave stale callbacks or missed instrumentation.
- **Study notes:** Follow lifecycle: `plugin_gen_tb_start` -> insn start/end -> `plugin_gen_tb_end` -> `plugin_gen_inject`.

## `sources/virtualization-containers/qemu/accel/tcg/tb-context.h`
- **Purpose:** Defines global TB hash/statistics context shared with TCG internals.
- **Important symbols/configuration:** `TBContext`, `htable`, `tb_flush_count`, `tb_phys_invalidate_count`, `CODE_GEN_HTABLE_*`.
- **Dependencies:** QHT infrastructure.
- **Integration role:** Central storage for TB lookup table and maintenance counters.
- **Risks:** Global mutable state; synchronization correctness depends on surrounding callers.
- **Study notes:** Cross-reference users in `cpu-exec.c` and `tb-maint.c`.

## `sources/virtualization-containers/qemu/accel/tcg/tb-hash.h`
- **Purpose:** TB and jump-cache hashing utilities.
- **Important symbols/configuration:** `tb_jmp_cache_hash_func`, softmmu page-aware hash split (`TB_JMP_PAGE_BITS`), `tb_hash_func` via xxhash.
- **Dependencies:** page size constants, jump-cache constants.
- **Integration role:** Enables fast TB lookup and targeted jump-cache invalidation by page.
- **Risks:** Hash shape directly impacts hit rate and invalidation cost.
- **Study notes:** SoftMMU hash intentionally preserves page locality for partial cache clears.

## `sources/virtualization-containers/qemu/accel/tcg/tb-internal.h`
- **Purpose:** Internal TB maintenance declarations and low-level execution constants.
- **Important symbols/configuration:** `GETPC_ADJ`, page lock/unlock APIs, `tb_invalidate_phys_range_fast`, `tb_invalidate_phys_page_unwind`.
- **Dependencies:** user/system build-mode branches.
- **Integration role:** Common contract for TB invalidation, page locking, and return-address normalization.
- **Risks:** `GETPC_ADJ` assumptions are architecture-sensitive; wrong unwind/invalidate behavior breaks SMC correctness.
- **Study notes:** Understand `GETPC_ADJ` alongside `atomic_mmu_lookup` retaddr adjustment.

## `sources/virtualization-containers/qemu/accel/tcg/tb-jmp-cache.h`
- **Purpose:** Per-vCPU direct-mapped cache from virtual PC hash bucket to TB.
- **Important symbols/configuration:** `TB_JMP_CACHE_BITS/SIZE`, `CPUJumpCache.array[].tb/pc`.
- **Dependencies:** RCU-managed lifetime (`g_free_rcu` elsewhere).
- **Integration role:** First-level fast path before global TB hash lookup.
- **Risks:** Coherence relies on atomic updates/invalidations; stale entries must be nulled on TB invalidation/flush.
- **Study notes:** Compare fast-path checks in `tb_lookup()` with invalidation logic in `tb-maint.c`.

## `sources/virtualization-containers/qemu/accel/tcg/tb-maint.c`
- **Purpose:** TranslationBlock lifecycle management: indexing, linking, flushing, invalidation, and page association.
- **Important symbols/configuration:** `tb_htable_init`, `tb_link_page`, `tb_flush__exclusive_or_serial`, `do_tb_phys_invalidate`, `tb_jmp_unlink`, user-vs-system page tracking implementations.
- **Dependencies:** QHT, jump cache, page-protection, TLB code-dirty tracking, run-on-cpu/exclusive contexts.
- **Integration role:** Guarantees TB coherence under self-modifying code, mapping changes, and global flush events.
- **Risks:** Most concurrency-sensitive subsystem in this group; deadlock-avoidance and lock ordering in system mode are complex; invalidation must synchronize with currently running TB and jump chains.
- **Study notes:** Study separately by mode (`CONFIG_USER_ONLY` vs system) since data structures and locking strategies differ substantially.

