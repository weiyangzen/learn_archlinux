# Research: sources/base-system/glibc/manual/resource.texi

Source group: `group-002421-727759791ccd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/manual/resource.texi`

- **Purpose:** Documents glibc interfaces for process resource accounting/limits, CPU scheduling/priority, CPU affinity, memory-resource querying, and processor-count/load querying.
- **Important symbols/configuration:** `getrusage`, `struct rusage`; `getrlimit/setrlimit` and `getrlimit64/setrlimit64`; resource constants like `RLIMIT_CPU`, `RLIMIT_NOFILE`, `RLIM_INFINITY`; scheduler APIs in `sched.h` (`sched_setscheduler`, `sched_setparam`, `sched_setattr`, `sched_yield`); affinity types/macros (`cpu_set_t`, `CPU_*`, `CPU_*_S`, `CPU_ALLOC*`); sysconf keys (`_SC_PAGESIZE`, `_SC_PHYS_PAGES`, `_SC_NPROCESSORS_ONLN`).
- **Dependencies:** `sys/resource.h`, `sched.h`, `unistd.h`, `sys/sysinfo.h`, `stdlib.h`; behavior depends heavily on Linux kernel semantics/capabilities (`CAP_SYS_NICE`), and in places on Hurd vs Unix implementation paths.
- **Integration role:** Core reference chapter connecting kernel-facing runtime controls (limits/scheduling/affinity) with higher-level application tuning guidance (memory sizing, CPU pinning, load-aware parallelism).
- **Risks/pitfalls:** 
  - Portability mismatch: POSIX process ID language vs Linux thread-ID behavior for `sched_*`.
  - Privilege-sensitive operations (`setrlimit`, realtime policies, nice lowering) fail with `EPERM/EACCES`.
  - Historical APIs (`ulimit`, `vlimit`) are legacy and less safe.
  - Affinity macros may evaluate CPU arguments multiple times and require strict bounds handling.
  - Several statements are Linux/version-specific and may age (e.g., fixed RR timeslice claim).
- **Study notes:** Treat this chapter as policy + API contract: map each operation to required privilege, failure modes, and Linux-vs-portable semantics before using it in production tuning code.

## `sources/base-system/glibc/manual/search.texi`

- **Purpose:** Covers generic search/sort facilities: linear search (`lfind/lsearch`), binary search (`bsearch`), sorting (`qsort`), hash tables (`hsearch*`), and balanced tree APIs (`tsearch*`, `twalk*`).
- **Important symbols/configuration:** `comparison_fn_t`; `bsearch` C23 qualifier-generic behavior; `qsort` comparator requirements (total ordering, no element mutation, instability on equal keys); hash types `ENTRY`, `ACTION`, `struct hsearch_data`; tree traversal enum `VISIT` (`preorder`, `postorder`, `endorder`, `leaf`).
- **Dependencies:** Mostly `stdlib.h` and `search.h`; APIs rely on caller-provided comparator correctness and external memory ownership/lifetime.
- **Integration role:** Provides reusable algorithmic primitives used by application/runtime code for table lookup and ordered traversal without binding to concrete element types.
- **Risks/pitfalls:**
  - `qsort` is not stable; equal-key order is unspecified.
  - Comparator bugs (non-total order, address-dependent logic, NaN mishandling) can break search/sort correctness.
  - `lsearch` requires spare capacity in caller-managed array.
  - Non-reentrant hash APIs (`hcreate/hsearch/hdestroy`) support only one global table.
  - `hsearch*` keys are NUL-terminated strings only; not binary-safe.
  - `tsearch` stores pointers, not deep copies; object lifetime must outlive tree usage.
- **Study notes:** Choose API by mutation pattern and ownership model: arrays for simple cases, `_r` hash/tree variants for multi-table/threaded designs, and explicit tie-break keys when stable ordering is needed.

## `sources/base-system/glibc/manual/setjmp.texi`

- **Purpose:** Explains non-local control transfer (`setjmp/longjmp`), signal-mask-aware variants (`sigsetjmp/siglongjmp`), and broader System V context APIs (`getcontext/makecontext/setcontext/swapcontext`).
- **Important symbols/configuration:** `jmp_buf`, `sigjmp_buf`, `ucontext_t`; `setjmp` macro usage constraints; `longjmp` return-value rule (`0` becomes `1`); feature-test macro impact on signal-mask behavior; context fields `uc_link`, `uc_sigmask`, `uc_stack`, `uc_mcontext`.
- **Dependencies:** `setjmp.h` for jump APIs; `ucontext.h` for full-context control; behavior depends on OS/arch support and platform-specific stack conventions.
- **Integration role:** Provides escape-hatch control-flow tools for deep call stacks and coroutine-like scheduling, complementing normal return-based error propagation.
- **Risks/pitfalls:**
  - Non-local exits skip intermediate cleanup unless explicitly handled.
  - Jumping to an expired frame (function already returned) is undefined/disastrous.
  - Automatic locals modified after `setjmp` are indeterminate unless `volatile`.
  - Signal-mask semantics vary (`setjmp` POSIX vs BSD behavior); use `sigsetjmp` when required.
  - `ucontext` portability is weak and stack setup requirements are platform-sensitive.
  - Context switching can interact badly with async signals/cancellation and thread cleanup state.
- **Study notes:** Use `setjmp/longjmp` sparingly for controlled recovery points; reserve `ucontext` for specialized runtime/control-flow machinery and gate with configure-time detection.

