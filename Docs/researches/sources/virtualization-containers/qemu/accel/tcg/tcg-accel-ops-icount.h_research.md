# Research: sources/virtualization-containers/qemu/accel/tcg/tcg-accel-ops-icount.h

Source group: `group-036066-ec51976f8269`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/accel/tcg/tcg-accel-ops-icount.c`
- **Purpose:** Implements instruction-counting control flow for single-threaded TCG vCPU execution (budgeting, timer deadline handling, replay coupling).
- **Important symbols/config:** `icount_get_limit`, `icount_percpu_budget`, `icount_prepare_for_run`, `icount_process_data`, `icount_handle_interrupt`; behavior branches on `replay_mode` and `icount_enabled`.
- **Dependencies:** Replay (`replay_mutex_*`, `replay_get_instructions`, `replay_account_executed_instructions`), clocks/timers (`qemu_clock_deadline_ns_all`, `qemu_clock_notify`), CPU accounting fields (`cpu->neg.icount_decr`, `cpu->icount_extra`).
- **Integration role:** Called from RR loop before/after `tcg_cpu_exec` to enforce deterministic instruction budgets and synchronize virtual time with timer processing.
- **Risks / study notes:** Locking and thread-context assumptions are strict (BQL vs replay mutex vs vCPU thread assertions); incorrect counter reset/order can break determinism or stall timers.

### FILE: `sources/virtualization-containers/qemu/accel/tcg/tcg-accel-ops-icount.h`
- **Purpose:** Public interface for icount-specific TCG accel ops used by RR/common accel wiring.
- **Important symbols/config:** Declarations for deadline handling, per-CPU budget, run preparation/finalization, and icount-aware interrupt path.
- **Dependencies:** `CPUState` and `int64_t` consumers in RR/common accel code.
- **Integration role:** Contract boundary between `tcg-accel-ops.c`/`tcg-accel-ops-rr.c` and icount implementation.
- **Risks / study notes:** Thin header; correctness depends entirely on call ordering in RR loop.

### FILE: `sources/virtualization-containers/qemu/accel/tcg/tcg-accel-ops-mttcg.c`
- **Purpose:** Starts and runs one host thread per vCPU for MTTCG mode.
- **Important symbols/config:** `mttcg_cpu_thread_fn`, `mttcg_start_vcpu_thread`, RCU force notifier (`MttcgForceRcuNotifier`), `tcg_cpu_exec` loop with exception handling (`EXCP_DEBUG`, `EXCP_ATOMIC`, `EXCP_HALTED`).
- **Dependencies:** BQL, RCU registry/notifiers, CPU event processing, board SMP config (`current_machine->smp.max_cpus`), thread startup/random seeding.
- **Integration role:** Selected by `tcg-accel-ops.c` when `qemu_tcg_mttcg_enabled()`; provides the MT execution engine counterpart to RR mode.
- **Risks / study notes:** Sensitive lock transitions around `tcg_cpu_exec`/atomic step; notifier path avoids deadlock via async run-on-cpu, worth tracing with RCU internals.

### FILE: `sources/virtualization-containers/qemu/accel/tcg/tcg-accel-ops-mttcg.h`
- **Purpose:** Declares MTTCG vCPU thread bootstrap entrypoint.
- **Important symbols/config:** `mttcg_start_vcpu_thread`.
- **Dependencies:** `CPUState` lifecycle and accel ops dispatch table.
- **Integration role:** Used by common TCG accel ops init to bind `create_vcpu_thread`.
- **Risks / study notes:** Minimal; behavior/risk is in `.c`.

### FILE: `sources/virtualization-containers/qemu/accel/tcg/tcg-accel-ops-rr.c`
- **Purpose:** Implements single-threaded round-robin TCG scheduling for all vCPUs (with optional icount).
- **Important symbols/config:** Kick timer (`TCG_KICK_PERIOD`, `rr_kick_vcpu_timer`), scheduler state (`rr_current_cpu`), main loop `rr_cpu_thread_fn`, CPU count cache (`rr_cpu_count`), unplug cleanup.
- **Dependencies:** CPU list APIs, timers/main-loop, atomics/memory barriers, replay mutex, icount helpers, BQL/condvars.
- **Integration role:** Default non-MTTCG execution backend; central place where icount is integrated into execution/run-budget path.
- **Risks / study notes:** Concurrency correctness depends on atomic ordering (`qatomic_set_mb`, acquire loads) and timer wakeups; starvation/fairness behavior tied to kick period and exit-request races.

### FILE: `sources/virtualization-containers/qemu/accel/tcg/tcg-accel-ops-rr.h`
- **Purpose:** RR mode public constants/API.
- **Important symbols/config:** `TCG_KICK_PERIOD`, `rr_kick_vcpu_thread`, `rr_start_vcpu_thread`.
- **Dependencies:** Clock constants and CPU thread management in RR implementation.
- **Integration role:** Used by common accel ops wiring and external CPU kick paths.
- **Risks / study notes:** `TCG_KICK_PERIOD` tuning affects responsiveness vs overhead.

### FILE: `sources/virtualization-containers/qemu/accel/tcg/tcg-accel-ops.c`
- **Purpose:** Common TCG accel-ops glue shared by MTTCG/RR/icount; registers per-mode function table.
- **Important symbols/config:** `tcg_cpu_init_cflags`, `tcg_handle_interrupt`, gdb breakpoint/watchpoint helpers, `tcg_accel_ops_init`.
- **Dependencies:** Accel class/ops framework, CPU breakpoint/watchpoint APIs, `qemu_tcg_mttcg_enabled`, `icount_enabled`.
- **Integration role:** Mode switchboard: picks `create_vcpu_thread`, kick, interrupt handler, and virtual clock hooks based on MTTCG/icount.
- **Risks / study notes:** Misconfigured cflags (`CF_CLUSTER_SHIFT`, `CF_PARALLEL`, `CF_USE_ICOUNT`) can cause TB correctness issues across clusters/features.

### FILE: `sources/virtualization-containers/qemu/accel/tcg/tcg-accel-ops.h`
- **Purpose:** Shared declarations for common TCG CPU ops used across accel implementations.
- **Important symbols/config:** `tcg_cpu_exec`, `tcg_handle_interrupt`, `tcg_cpu_init_cflags`, `tcg_kick_vcpu_thread`.
- **Dependencies:** `system/cpus.h` and CPU execution lifecycle.
- **Integration role:** Base interface consumed by RR/MTTCG/user execution paths.
- **Risks / study notes:** Header-only surface; semantics enforced by call contexts.

### FILE: `sources/virtualization-containers/qemu/accel/tcg/tcg-all.c`
- **Purpose:** Defines TCG accelerator object/class and runtime properties; initializes TCG backend for machine.
- **Important symbols/config:** `TCGState` (`mttcg_enabled`, `splitwx_enabled`, `tb_size`, `one_insn_per_tb`), property setters/getters (`thread`, `tb-size`, `split-wx`, `one-insn-per-tb`), `tcg_init_machine`.
- **Dependencies:** Accel core/object model, target CPU class capabilities (`mttcg_supported`), icount/replay state, TB/prologue init.
- **Integration role:** Global config/control plane deciding single vs multi-thread mode and core codegen parameters before vCPUs run.
- **Risks / study notes:** Explicit incompatibility of MTTCG with icount; property changes influence determinism/perf/security (e.g., `split-wx`, TB cache size).

### FILE: `sources/virtualization-containers/qemu/accel/tcg/tcg-runtime-gvec.c`
- **Purpose:** Runtime helper implementations for generic vector (gvec) operations used by translated guest SIMD IR.
- **Important symbols/config:** Large `HELPER(gvec_*)` family for arithmetic/logic/shift/rotate/compare/minmax/saturating ops; `clear_high` zeroes inactive lanes based on `simd_maxsz/simd_oprsz`.
- **Dependencies:** Helper ABI (`exec/helper-proto-common.h`), descriptor decoding (`tcg-gvec-desc.h`), host-utils (`rol/ror`, saturating/overflow helpers).
- **Integration role:** Fallback/portable execution path when backend doesn’t inline/specialize all vector ops.
- **Risks / study notes:** Heavy macro and pointer-cast usage; lane-width correctness and signedness edge cases are the key verification targets.

### FILE: `sources/virtualization-containers/qemu/accel/tcg/tcg-runtime.c`
- **Purpose:** Scalar runtime helpers for arithmetic/bit operations and atomic-exit path used by generated TCG code.
- **Important symbols/config:** `HELPER(div/rem* i32/i64)`, `muluh/mulsh`, bit count helpers (`clz/ctz/clrsb/ctpop`), `HELPER(exit_atomic)`.
- **Dependencies:** Host utility primitives and CPU loop exit helpers (`cpu_loop_exit_atomic`, `GETPC()`).
- **Integration role:** Implements helper-call targets declared in `tcg-runtime.h` and referenced in translated IR.
- **Risks / study notes:** Division helpers rely on caller/translator to handle trap semantics; atomic exit helper is control-flow critical.

### FILE: `sources/virtualization-containers/qemu/accel/tcg/tcg-runtime.h`
- **Purpose:** Central helper prototype/flag registry for TCG runtime calls (scalar, atomic, and gvec).
- **Important symbols/config:** Extensive `DEF_HELPER_FLAGS_*` declarations; call side-effect flags (`TCG_CALL_NO_RWG_SE`, `TCG_CALL_NO_WG`, etc.); macro-generated atomic helper sets.
- **Dependencies:** Helper generator includes and target/backend code emitting helper calls.
- **Integration role:** ABI contract between translator/TCG IR and C helper implementations.
- **Risks / study notes:** Flag mismatches can cause wrong optimizer assumptions (reordering/elision bugs); high-change surface when adding helpers.

### FILE: `sources/virtualization-containers/qemu/accel/tcg/tcg-stats.c`
- **Purpose:** Produces TCG diagnostics/stats (TB cache usage, hash occupancy, flush counts, icount drift).
- **Important symbols/config:** `tcg_get_stats`, `dump_exec_info`, `print_qht_statistics`, `tlb_flush_counts`, `dump_drift_info`.
- **Dependencies:** TB context/hash (`tb_ctx`, qht stats), CPU timer/icount globals (`max_delay`, `max_advance`), accel properties.
- **Integration role:** Backend introspection for monitor/debug tooling and performance tuning.
- **Risks / study notes:** Pure reporting path but reads many shared counters; interpret results with understanding of sampling timing and mode (icount vs non-icount).

### FILE: `sources/virtualization-containers/qemu/accel/tcg/tlb-bounds.h`
- **Purpose:** Defines bounds/default for dynamic TLB sizing bits in softmmu TCG.
- **Important symbols/config:** `CPU_TLB_DYN_MIN_BITS`, `CPU_TLB_DYN_MAX_BITS`, `CPU_TLB_DYN_DEFAULT_BITS`.
- **Dependencies:** `TARGET_PAGE_BITS` compile-time target config.
- **Integration role:** Compile-time knobs used by TLB allocation/config logic.
- **Risks / study notes:** `MAX_BITS` formula (`32 - TARGET_PAGE_BITS`) implies assumptions on index space; target page-size changes affect capacity limits.

### FILE: `sources/virtualization-containers/qemu/accel/tcg/trace-events`
- **Purpose:** Declares tracepoints for TCG execution, TB generation/flush, and atomic fallback paths.
- **Important symbols/config:** `exec_tb*`, `translate_block`, `tb_gen_code_buffer_overflow`, `tb_flush`, `load/store_atom*_fallback`.
- **Dependencies:** QEMU trace generation pipeline and per-backend trace consumers.
- **Integration role:** Observability hooks for profiling/debugging scheduler/codegen/memory behavior.
- **Risks / study notes:** Trace coverage is selective; fallback tracepoints are useful to detect unexpected slow paths.

### FILE: `sources/virtualization-containers/qemu/accel/tcg/trace.h`
- **Purpose:** Local include shim exposing generated trace APIs for accel/tcg.
- **Important symbols/config:** Includes `trace/trace-accel_tcg.h`.
- **Dependencies:** Build-generated trace headers.
- **Integration role:** Shared include used by TCG source files needing trace macros/functions.
- **Risks / study notes:** Minimal; build-system generation ordering matters.

### FILE: `sources/virtualization-containers/qemu/accel/tcg/translate-all.c`
- **Purpose:** Core TB generation/publishing pipeline and host-PC-to-guest-state unwind support.
- **Important symbols/config:** `tb_gen_code`, `encode_search`/`decode_sleb128`, `cpu_restore_state[_from_tb]`, `cpu_io_recompile`, `tcg_flush_jmp_cache`, global `TBContext tb_ctx`.
- **Dependencies:** TCG codegen buffers/context, TB hash/tree infra, mmap lock, perf/log/trace, icount cflags/unwind metadata.
- **Integration role:** Central translation engine for system/user TCG; mediates code cache lifecycle, overflow recovery, TB linking, and exception rewind.
- **Risks / study notes:** Complex restart paths (`-1/-2/-3`), page-lock ordering, and code-buffer overflow handling are high-risk; unwind metadata correctness is critical for precise exceptions/debug.

### FILE: `sources/virtualization-containers/qemu/accel/tcg/translator.c`
- **Purpose:** Generic translator loop framework used by target-specific translators.
- **Important symbols/config:** `translator_loop`, `gen_tb_start/end`, `translator_io_start`, `translator_use_goto_tb`, instruction fetch helpers (`translator_ld*`), fake-record path.
- **Dependencies:** `TranslatorOps` callbacks, plugin instrumentation (`plugin_gen_*`), TCG op emission, TB/page locking assumptions.
- **Integration role:** Orchestrates per-insn decode/emit lifecycle, icount decrement checks, IRQ exit generation, and can_do_io toggling.
- **Risks / study notes:** Control-flow contracts (`db->is_jmp`, max insn limits, plugin start/end pairing) are subtle; page-crossing and MMIO fetch fallback logic is a frequent bug surface.

### FILE: `sources/virtualization-containers/qemu/accel/tcg/user-exec-stub.c`
- **Purpose:** Stubbed implementations for unsupported features in user-mode builds without softmmu/replay/watchpoint support.
- **Important symbols/config:** No-op CPU lifecycle helpers; watchpoint APIs return `-ENOSYS`; replay helpers return fixed booleans.
- **Dependencies:** User-mode build configuration and shared interfaces.
- **Integration role:** Satisfies link/interface requirements while disabling system-mode-only behavior.
- **Risks / study notes:** Easy to misread as functional code; callers must handle `ENOSYS` and stub semantics correctly.

### FILE: `sources/virtualization-containers/qemu/accel/tcg/user-exec.c`
- **Purpose:** User-mode execution/memory subsystem for TCG: signal-fault handling, page protection/TB invalidation, direct guest-host memory access, atomic/load-store helpers.
- **Important symbols/config:** `adjust_signal_pc`, `handle_sigsegv_accerr_write`, page-interval tree (`PageFlagsNode`, `page_set_flags`, `page_unprotect`, `page_check_range`), memory probe helpers, `cpu_memory_rw_debug`, atomic/MMU load-store paths.
- **Dependencies:** mmap lock, interval tree + RCU, TB invalidation APIs, guest-host address translation (`g2h_*`), helper return-address tracking (`helper_retaddr`).
- **Integration role:** User-mode analogue to softmmu memory/TLB behavior, enabling self-modifying code handling and safe fault-to-guest exception mapping.
- **Risks / study notes:** Very high complexity in lockless lookup + signal-context behavior; incorrect page flag transitions or TB invalidation ordering can cause infinite fault loops or stale code execution.

### FILE: `sources/virtualization-containers/qemu/accel/tcg/vcpu-state.h`
- **Purpose:** Small helper abstraction to fetch `TaskState` from `CPUState` in user-only builds.
- **Important symbols/config:** `get_task_state(const CPUState *cs)` returning `cs->opaque` under `CONFIG_USER_ONLY`.
- **Dependencies:** CPU core type layout and user-mode task embedding.
- **Integration role:** Convenience accessor to avoid repeated cast/field knowledge.
- **Risks / study notes:** Assumes `CPUState::opaque` ownership/type discipline.

### FILE: `sources/virtualization-containers/qemu/accel/tcg/watchpoint.c`
- **Purpose:** Implements CPU watchpoint matching, hit processing, and debug/exit behavior in TCG.
- **Important symbols/config:** `cpu_watchpoint_address_matches`, `cpu_check_watchpoint`, internal overlap check, replay-aware handling, `BP_STOP_BEFORE_ACCESS` and `BP_HIT_SHIFT` flows.
- **Dependencies:** Breakpoint/watchpoint queues, CPU interrupt/exit APIs, replay debug hooks, TB invalidation/restore (`tb_check_watchpoint`), optional target hook `debug_check_watchpoint`.
- **Integration role:** Bridges memory access instrumentation to guest-visible debug exceptions and TB restart semantics.
- **Risks / study notes:** Interaction with replay and `can_do_io`/single-step forcing is delicate; wrong ordering can break deterministic reverse debugging or deliver late/duplicate watchpoint traps.

