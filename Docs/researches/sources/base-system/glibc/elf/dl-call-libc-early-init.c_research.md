# Research: sources/base-system/glibc/elf/dl-call-libc-early-init.c

Source group: `group-002273-73e7fd947edc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/elf/Makefile`
- **Purpose:** Central build/test orchestration for glibc `elf/` (runtime linker `ld.so`, dynamic-loader routines, `ldconfig`, helper tools, and an extensive loader test matrix).
- **Important symbols/config:** `dl-routines`, `rtld-routines`, `elide-routines.os`, `shared-only-routines`, conditional gates (`build-shared`, `run-built-tests`, `have-*` feature probes), and many per-target `CFLAGS/LDFLAGS` overrides (`-z now/lazy`, `--no-as-needed`, PIE, stack-protector elision).
- **Dependencies:** Pulls from global make infra (`../Makeconfig`, `../Rules`), scripts in `../scripts` (ELF checks/generators), architecture sysdeps variables, and generated headers/artifacts (`trusted-dirs.h`, `librtld.mk`, `ld.so`, test modules).
- **Integration role:** Encodes loader ABI checks, security-property checks (RELRO, execstack, W^X, localplt/textrel), and complex dependency graphs used to validate `dlopen/dlclose`, TLS, IFUNC, auditing, hwcaps, namespace behavior.
- **Risks/study notes:** High coupling and many feature-condition branches; small flag changes can silently alter test intent. Critical to track special-link rules (underlinked/no-libc modules) because they intentionally violate normal build hygiene to test loader edge behavior.

### `sources/base-system/glibc/elf/Versions`
- **Purpose:** Symbol version map for exported interfaces from `libc` and `ld` in this subsystem.
- **Important symbols/config:** Public versions (`GLIBC_2.0`, `2.1`, `2.2.4`, `2.35`, `GLIBC_ABI_DT_RELR`) and private/internal namespace (`GLIBC_PRIVATE`) containing loader-libc glue (`_dl_*`, `__libc_enable_secure`, `_rtld_global*`).
- **Dependencies:** Consumed by linker version-script processing and compatibility macros (`EXPORT_UNWIND_FIND_FDE` branches).
- **Integration role:** ABI contract boundary for debugger/runtime consumers and libc↔rtld internal call surface.
- **Risks/study notes:** Changes here are ABI-sensitive; accidental export/move between public/private versions can break compatibility or security assumptions.

### `sources/base-system/glibc/elf/argv0test.c`
- **Purpose:** Regression test for `ld.so --argv0`.
- **Important symbols/config:** `do_test`, `TEST_COMPARE_STRING(argv[0], "test-argv0")`, `support/test-driver.c`.
- **Dependencies:** glibc support test harness; invoked by Makefile script wrapper.
- **Integration role:** Validates runtime linker argument rewriting before transferring control to program.
- **Risks/study notes:** Narrow assertion; useful only when run through correct test launcher path.

### `sources/base-system/glibc/elf/cache.c`
- **Purpose:** `ldconfig` cache writer/reader implementation (`ld.so.cache` plus auxiliary cache).
- **Important symbols/config:** `print_cache`, `save_cache`, `add_to_cache`, hwcaps extension handling (`glibc_hwcaps_subdirectory`, `assign_glibc_hwcaps_indices`, `compute_hwcap_value`), aux cache hash table (`AUX_CACHEMAGIC`, `search_aux_cache`, `save_aux_cache`).
- **Dependencies:** `dl-cache.h`, `ldconfig.h`, `stringtable`, filesystem/mmap syscalls, cache extension helpers.
- **Integration role:** Produces/consumes runtime loader index used by `dl-cache.c`; preserves old/new cache format compatibility and extension metadata.
- **Risks/study notes:** On-disk layout/alignment is fragile; mixed-format writing and index offsets are easy regression points. Sorting semantics must stay consistent with loader-side binary search.

### `sources/base-system/glibc/elf/chroot_canon.c`
- **Purpose:** Canonicalize absolute paths as if inside a given chroot prefix.
- **Important symbols/config:** `chroot_canon`, manual component resolution (`.`, `..`), symlink expansion, loop cap via `MIN_ELOOP_THRESHOLD`.
- **Dependencies:** `lstat`, `readlink`, `alloca`, `xmalloc/xrealloc` from ldconfig support layer.
- **Integration role:** Supports `ldconfig` path handling in chroot-like contexts.
- **Risks/study notes:** Uses fixed-size stack buffers (`PATH_MAX`) for symlink handling and manual path growth logic; subtle ENAMETOOLONG/ELOOP cases merit fuzz-style coverage.

### `sources/base-system/glibc/elf/circleload1.c`
- **Purpose:** Test circular shared-library dependency loading/unloading behavior under `RTLD_LAZY`/`RTLD_NOW`.
- **Important symbols/config:** `_r_debug.r_map` traversal, `check_loaded_objects`, `load_dso`, checks for expected undefined-symbol failure path.
- **Dependencies:** `dlopen/dlsym/dlclose`, `link_map` internals.
- **Integration role:** Exercises loader map bookkeeping and lazy-vs-now symbol resolution in circular dependency graphs.
- **Risks/study notes:** Relies on internal link-map visibility and error-string matching (brittle across message changes/locales).

### `sources/base-system/glibc/elf/circlemod1.c`
- **Purpose:** Simple module in circular chain calling `circlemod2`.
- **Important symbols/config:** `circlemod1`.
- **Dependencies:** External `circlemod2`.
- **Integration role:** Part of circular dependency test topology.
- **Risks/study notes:** Minimal; behavior defined by linker resolution graph, not local logic.

### `sources/base-system/glibc/elf/circlemod1a.c`
- **Purpose:** Alternate variant reusing `circlemod1.c`.
- **Important symbols/config:** `#include "circlemod1.c"`.
- **Dependencies:** Same as `circlemod1`.
- **Integration role:** Provides “working” circular set variant without intentional undefined symbol.
- **Risks/study notes:** Include-based source reuse can hide variant differences at build-rule level.

### `sources/base-system/glibc/elf/circlemod2.c`
- **Purpose:** Circular module with intentional undefined reference trigger.
- **Important symbols/config:** `circlemod2_undefined()` call inside `circlemod2`.
- **Dependencies:** `circlemod3`, unresolved symbol.
- **Integration role:** Forces `RTLD_NOW` failure path while allowing `RTLD_LAZY` load in test.
- **Risks/study notes:** Test semantics depend on relocation mode and toolchain defaults (`-z now/lazy` interactions).

### `sources/base-system/glibc/elf/circlemod2a.c`
- **Purpose:** Non-failing variant of `circlemod2`.
- **Important symbols/config:** `circlemod2` returns `circlemod3()`.
- **Dependencies:** `circlemod3`.
- **Integration role:** Positive-control counterpart for circular-load test.
- **Risks/study notes:** None beyond dependency ordering.

### `sources/base-system/glibc/elf/circlemod3.c`
- **Purpose:** Final node in circular test graph; provides base return and combined-call function.
- **Important symbols/config:** `circlemod3` returns constant `3`; `circlemod3a` calls `circlemod1 + circlemod2`.
- **Dependencies:** extern refs to `circlemod1/2`.
- **Integration role:** Verifies circular invocation works when graph is resolvable.
- **Risks/study notes:** `circlemod3a` amplifies circular-call correctness.

### `sources/base-system/glibc/elf/circlemod3a.c`
- **Purpose:** Reuse wrapper for `circlemod3.c`.
- **Important symbols/config:** include-based build variant.
- **Dependencies:** same as `circlemod3`.
- **Integration role:** Alternate test module build.
- **Risks/study notes:** Same include-reuse caveat as other `*a` variants.

### `sources/base-system/glibc/elf/constload1.c`
- **Purpose:** Test constructor-triggered late dependency and unload behavior.
- **Important symbols/config:** `mtrace`, `dlopen("constload2.so", RTLD_GLOBAL|RTLD_LAZY)`, `dlsym(foo)`, `dlclose`.
- **Dependencies:** constload2/3 modules and malloc tracing.
- **Integration role:** Validates loader behavior when hidden dependency is introduced by runtime `dlopen` from constructor.
- **Risks/study notes:** Comment notes intentionally non-obvious unload semantics; easy to misread as leak/bug.

### `sources/base-system/glibc/elf/constload2.c`
- **Purpose:** Module whose constructor dynamically loads `constload3.so` and destructor unloads it.
- **Important symbols/config:** constructor `init`, destructor `fini`, exported `foo`/`baz`.
- **Dependencies:** `dlopen/dlclose`, `bar` from constload3.
- **Integration role:** Creates indirect relocation/dependency scenario for constload test.
- **Risks/study notes:** Constructor/destructor side effects are order-sensitive and can mask reference-count issues.

### `sources/base-system/glibc/elf/constload3.c`
- **Purpose:** Helper module providing `bar` using `baz` from other module.
- **Important symbols/config:** `bar() = -21 + baz()`.
- **Dependencies:** external `baz`.
- **Integration role:** Cross-DSO dependency target for constload chain.
- **Risks/study notes:** Behavior depends on symbol visibility/global scope from previous loads.

### `sources/base-system/glibc/elf/dblload.c`
- **Purpose:** Test loading two DSOs with shared dependency and symbol call path.
- **Important symbols/config:** dual `dlopen`, `dlsym("foo")`, close both handles.
- **Dependencies:** `dblloadmod1/2/3`, mtrace.
- **Integration role:** Exercises refcounting and shared-dependency retention while multiple handles exist.
- **Risks/study notes:** Contains likely typo check (`if (p1 == NULL)` after second `dlopen`), but test still mostly valid if first load succeeded.

### `sources/base-system/glibc/elf/dblloadmod1.c`
- **Purpose:** Primary exported function module for double-load tests.
- **Important symbols/config:** `foo() = 10 + bar()`.
- **Dependencies:** external `bar`.
- **Integration role:** Entry point called by `dblload`.
- **Risks/study notes:** None locally.

### `sources/base-system/glibc/elf/dblloadmod2.c`
- **Purpose:** Secondary module in double-load tests.
- **Important symbols/config:** exports `baz` and `xyzzy` (`10 + bar()`).
- **Dependencies:** external `bar`.
- **Integration role:** Keeps shared dependency alive and later callable in unload-order test.
- **Risks/study notes:** Validates symbol resolution still works after other handle is closed.

### `sources/base-system/glibc/elf/dblloadmod3.c`
- **Purpose:** Shared dependency module.
- **Important symbols/config:** `bar() = 32 + baz()`.
- **Dependencies:** `baz` from mod2.
- **Integration role:** Common dependency node for dblload/dblunload scenarios.
- **Risks/study notes:** Circular-ish dependency expectations rely on link order/rpath as set in Makefile.

### `sources/base-system/glibc/elf/dblunload.c`
- **Purpose:** Test that symbol lookup from remaining handle works after closing another handle.
- **Important symbols/config:** close `p1`, then `dlsym(p2, "xyzzy")`.
- **Dependencies:** same dblload modules.
- **Integration role:** Validates object lifetime accounting and dependency pinning.
- **Risks/study notes:** Good regression target for premature unload bugs.

### `sources/base-system/glibc/elf/dep1.c`
- **Purpose:** Constructor/destructor ordering test module.
- **Important symbols/config:** constructor writes `"3"`, destructor writes `"6"`, `dep1` calls `dep4-dep2`.
- **Dependencies:** dep2/dep4.
- **Integration role:** Participates in deterministic init/fini order output checks (`order` tests).
- **Risks/study notes:** Uses raw `write` to avoid stdio buffering skew.

### `sources/base-system/glibc/elf/dep2.c`
- **Purpose:** Same ordering-test family.
- **Important symbols/config:** writes `"2"` on init, `"7"` on fini; `dep2 = dep3-dep4`.
- **Dependencies:** dep3/dep4.
- **Integration role:** Middle node in dependency chain.
- **Risks/study notes:** Output sequencing encodes expected loader topological behavior.

### `sources/base-system/glibc/elf/dep3.c`
- **Purpose:** Base node for ordering tests.
- **Important symbols/config:** init writes `"0"`, fini writes `"9\n"`, `dep3` returns `42`.
- **Dependencies:** none (within set).
- **Integration role:** Root dependency anchor and terminator marker.
- **Risks/study notes:** newline in destructor output used by cmp-based expected files.

### `sources/base-system/glibc/elf/dep4.c`
- **Purpose:** Additional dependency node for ordering tests.
- **Important symbols/config:** init `"1"`, fini `"8"`, `dep4()` delegates to `dep3`.
- **Dependencies:** dep3.
- **Integration role:** Helps create non-trivial constructor/destructor ordering.
- **Risks/study notes:** Sequencing assumptions tightly coupled to linker dependency graph.

### `sources/base-system/glibc/elf/dl-addr-obj.c`
- **Purpose:** Utility to test whether address lies in any PT_LOAD segment of a DSO.
- **Important symbols/config:** `_dl_addr_inside_object`, unsigned normalized range check `reladdr - p_vaddr < p_memsz`.
- **Dependencies:** `link_map` program headers, `PT_LOAD`.
- **Integration role:** Used by address-to-object resolution logic and tests.
- **Risks/study notes:** Unsigned arithmetic is intentional; changing to signed checks can reintroduce overflow/ordering bugs.

### `sources/base-system/glibc/elf/dl-addr.c`
- **Purpose:** Core `dladdr` backend: map address to containing object and nearest symbol.
- **Important symbols/config:** `_dl_addr`, `determine_info`, GNU-hash and SysV-hash symbol scans, `DL_ADDR_SYM_MATCH`.
- **Dependencies:** loader internals (`ldsodefs.h`), link-map metadata, `dl_load_lock`.
- **Integration role:** Runtime introspection API path used by libc consumers/debugging frameworks.
- **Risks/study notes:** Must handle malformed/partial symbol tables safely; lock discipline is critical against concurrent unload.

### `sources/base-system/glibc/elf/dl-audit.c`
- **Purpose:** Common audit hook dispatch for loader events and symbol binding (la_* interface).
- **Important symbols/config:** `_dl_audit_activity_*`, `_dl_audit_objsearch/open/close/preinit`, `_dl_audit_symbind*`, `_dl_audit_pltenter/pltexit`.
- **Dependencies:** `GLRO(dl_audit)` chain, per-map audit state, architecture PLT hook macros.
- **Integration role:** Bridges rtld internals to LD_AUDIT modules for tracing/policy/interposition.
- **Risks/study notes:** Complex per-auditor flag propagation (`enterexit`, `LA_SYMB_*`) and alt-value rewriting; subtle bugs can cause wrong call targets or missing audit callbacks.

### `sources/base-system/glibc/elf/dl-brk.c`
- **Purpose:** rtld-local wrapper around generic `brk` implementation.
- **Important symbols/config:** hidden `__curbrk`, `#include <brk.c>`.
- **Dependencies:** shared `brk.c` code.
- **Integration role:** Provides program-break management with rtld symbol-visibility constraints.
- **Risks/study notes:** Include-based code sharing means behavior tracks generic file; visibility assumptions are key.

### `sources/base-system/glibc/elf/dl-cache.c`
- **Purpose:** Runtime loader side reader/searcher for `ld.so.cache`.
- **Important symbols/config:** cache mmap state (`cache`, `cache_new`, `cachesize`), `search_cache` binary search, `_dl_cache_libcmp`, `_dl_load_cache_lookup`, SHARED-only hwcaps-priority merge.
- **Dependencies:** `dl-cache.h`, cache extension loader, hwcaps/ISA compatibility helpers, scratch buffer allocator.
- **Integration role:** Fast-path library path resolution during dynamic loading.
- **Risks/study notes:** Must be robust against corrupted cache and reentrant `malloc`/`dlopen` interactions (hence scratch+double copy). Format fallback logic is security-sensitive.

### `sources/base-system/glibc/elf/dl-call-libc-early-init.c`
- **Purpose:** Locate and invoke libc private early-init hook from loader.
- **Important symbols/config:** `_dl_call_libc_early_init`, direct lookup of `__libc_early_init` in `GLIBC_PRIVATE` with precomputed hashes.
- **Dependencies:** `link_map`, `_dl_lookup_direct`, `libc-early-init.h`.
- **Integration role:** Early libc runtime setup coordination point during startup/loading.
- **Risks/study notes:** Hard assertion on symbol presence; version/name mismatch is fatal.

### `sources/base-system/glibc/elf/dl-call_fini.c`
- **Purpose:** Execute DSO destructors (`DT_FINI_ARRAY` reverse order, then `DT_FINI`).
- **Important symbols/config:** `_dl_call_fini`, `map->l_init_called = 0`, debug logging via `DL_DEBUG_IMPCALLS`.
- **Dependencies:** `link_map` dynamic section pointers.
- **Integration role:** Core unload/finalization step used by `dlclose` and shutdown paths.
- **Risks/study notes:** Ordering and idempotence are crucial; double-calls guarded by `l_init_called`.

### `sources/base-system/glibc/elf/dl-catch.c`
- **Purpose:** Internal exception/error propagation framework for loader operations.
- **Important symbols/config:** `struct rtld_catch`, `_dl_signal_error/_dl_signal_exception`, `_dl_catch_exception`, `_dl_catch_error`, `setjmp/longjmp`, optional continuable receiver path in rtld.
- **Dependencies:** thread-local loader state (`THREAD_GETMEM/SETMEM`), `_dl_exception_create`, TLS-init state.
- **Integration role:** Converts deep loader failures into manageable control flow for APIs like `dlopen`, `dlerror`, NSS/iconv loader paths.
- **Risks/study notes:** Very sensitive to TLS-not-ready bootstrapping and non-local jumps; misuse can leak state or skip cleanup.

### `sources/base-system/glibc/elf/dl-close.c`
- **Purpose:** Implements `dlclose` and unload garbage collection for loaded DSOs.
- **Important symbols/config:** `_dl_close`, `_dl_close_worker`, dependency mark/sweep (`l_map_used/l_idx`), destructor invocation, TLS slot cleanup (`remove_slotinfo`), debugger/audit notifications, namespace/global-scope maintenance.
- **Dependencies:** loader locks (`dl_load_lock`, TLS/write locks), audit hooks, debug state updates, unmap helpers, TLS bookkeeping.
- **Integration role:** Central lifecycle teardown logic for dynamic objects.
- **Risks/study notes:** Highly concurrency-sensitive; comments note known hard case (bug 20990) around stale/freed map detection. Small ordering changes can break TLS, audit, or debugger visibility guarantees.

### `sources/base-system/glibc/elf/dl-compat.c`
- **Purpose:** Defines compatibility placeholder symbol in `ld` namespace.
- **Important symbols/config:** `__rtld_version_placeholder_1`, `compat_symbol(... __rtld_version_placeholder, GLIBC_2_34)`, `OTHER_SHLIB_COMPAT`.
- **Dependencies:** `shlib-compat.h`.
- **Integration role:** Maintains expected versioned symbol presence across ports/releases.
- **Risks/study notes:** Pure ABI shim; removal can break older binaries/linker expectations.

### `sources/base-system/glibc/elf/dl-debug-symbols.S`
- **Purpose:** Defines `_r_debug` and `_r_debug_extended` storage/aliasing for debugger handshake.
- **Important symbols/config:** object sizes/alignment from `rtld-sizes.h`, `.bss` zeroed block, hidden def.
- **Dependencies:** architecture/sysdep assembler macros.
- **Integration role:** Low-level data anchor read by GDB and runtime debug-state code.
- **Risks/study notes:** Layout must exactly match C-side struct expectations and ABI sizes.

### `sources/base-system/glibc/elf/dl-debug.c`
- **Purpose:** Maintains `r_debug` state across namespaces and notifies debugger-facing structures.
- **Important symbols/config:** member offset static check, `_dl_debug_initialize`, `_dl_debug_update`, `_dl_debug_change_state`, `_dl_debug_post_relocate`, `_r_debug_array`.
- **Dependencies:** `ldsodefs.h`, `_dl_debug_state` hook, shared-mode copy-relocation handling.
- **Integration role:** Synchronizes loader map/state transitions with debugger protocol (`RT_ADD/RT_DELETE/RT_CONSISTENT` semantics via caller).
- **Risks/study notes:** Namespace list linking and copy-relocated `_r_debug` dual-update are subtle compatibility points.

### `sources/base-system/glibc/elf/dl-debug_state.c`
- **Purpose:** Dedicated no-op hook function for debugger breakpoints.
- **Important symbols/config:** `_dl_debug_state` symbol, explicitly non-inlined intent.
- **Dependencies:** called by debug state transitions.
- **Integration role:** Stable breakpoint target discoverable through `r_brk` (and historically by symbol name in some GDB behavior).
- **Risks/study notes:** Seemingly trivial but ABI/tooling-critical; inlining/removal would break debugger attach workflow.

