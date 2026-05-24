# Research: sources/base-system/glibc/gmon/tst-mcount-overflow-check.sh

Source group: `group-002288-fc20222bf478`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/gmon/Makefile`
- **Purpose:** Build/test orchestration for glibc `gmon` profiling support (`gmon`, `mcount`, `profil`, `sprofil`, frequency helper).
- **Important symbols/config:** `headers`, `routines`, conditional `tests` (`tst-gmon*`, `tst-mcount-overflow`, `tst-profile-static`), per-target `CFLAGS-*` with `-pg` and `-fno-omit-frame-pointer`, custom `CRT-*`, `GMON_OUT_PREFIX` env setup.
- **Dependencies:** Top-level `../Makeconfig` and `../Rules`; toolchain capabilities (`have-fpie`, `build-shared`, `enable-static-pie`, clang profile-link support), `GPROF`, shell scripts.
- **Integration role:** Connects source files to libc build graph, enforces profiling-specific compile/link behavior, and wires post-run validation (`tests-special`) including gprof output checks.
- **Risks:** Profiling behavior is highly build-mode dependent (PIE/static/static-PIE); fragile assumptions around frame pointers and `-pg`; stale `.data.*` files could corrupt test determinism without cleanup rules.
- **Study notes:** `noprof` object-link rule is key: avoids recursive profiling in `mcount`/`profil` paths by reusing normal `.o` as `.op`.

### `sources/base-system/glibc/gmon/Versions`
- **Purpose:** Symbol version map for exported `gmon`/profiling APIs in `libc`.
- **Important symbols/config:** `GLIBC_2.0` exports `_mcount`, `__monstartup`, `_mcleanup`, `__profile_frequency`, `monstartup`, `profil`, `profil_counter`; later adds `moncontrol` (`2.2`) and `sprofil` (`2.2.3`).
- **Dependencies:** glibc symbol-versioning/linker scripts.
- **Integration role:** Preserves ABI compatibility for profiling entry points across glibc releases.
- **Risks:** Version-map edits are ABI-sensitive; removing/moving symbols can break old binaries.
- **Study notes:** Empty `GLIBC_2.31` block suggests reserved/version-history continuity rather than new gmon exports here.

### `sources/base-system/glibc/gmon/gmon.c`
- **Purpose:** Core runtime for gprof-style profiling lifecycle: init, start/stop sampling, and `gmon.out` emission.
- **Important symbols/config:** global `_gmonparam`, `__bb_head`; control APIs `__monstartup`, `__moncontrol`, `_mcleanup`; writers `write_hist`, `write_call_graph`, `write_bb_counts`, `write_gmon`; tunables `glibc.gmon.minarcs/maxarcs`.
- **Dependencies:** `sys/gmon*.h`, `__profil`, `__profile_frequency`, nocancel I/O (`__open_nocancel`, `__writev_nocancel_nostatus`, etc.), PIE base discovery via `__dl_iterate_phdr` under `PIC`.
- **Integration role:** Bridges instrumentation (`mcount`) data structures to on-disk `gmon.out` format consumed by `gprof`; handles secure/non-secure filename behavior (`GMON_OUT_PREFIX`).
- **Risks:** Memory allocation failure transitions to `GMON_PROF_ERROR`; call-graph overflow blocks output; structure layout checks `abort()` on mismatch; misuse/re-entry scenarios are partially guarded.
- **Study notes:** Critical invariant: hashfraction logic must stay in sync with `mcount.c`; load-address subtraction enables PIE-correct addresses in output.

### `sources/base-system/glibc/gmon/mcount.c`
- **Purpose:** Hot-path call-graph edge accounting for functions compiled with profiling instrumentation.
- **Important symbols/config:** `_MCOUNT_DECL(frompc,selfpc)` implementation, `MCOUNT` definition hookup from `machine-gmon.h`, `_gmonparam` state machine (`ON/BUSY/ERROR`), arc chains in `froms/tos`.
- **Dependencies:** arch-specific profiling macro layer (`machine-gmon.h`), atomic primitive `atomic_compare_and_exchange_bool_acq`, `HASHFRACTION` contract with `gmon.c`.
- **Integration role:** Captures dynamic call arcs that `gmon.c` later serializes into `GMON_TAG_CG_ARC` records.
- **Risks:** Overflow of `tos` pool sets permanent error and disables output; correctness depends on frame-pointer/prologue conventions and build flags; lock-free state change is minimal but sensitive.
- **Study notes:** Uses move-to-front optimization on arc chains for locality/common-edge speed.

### `sources/base-system/glibc/gmon/prof-freq.c`
- **Purpose:** Generic estimation of profiling tick frequency for header metadata.
- **Important symbols/config:** `__profile_frequency()` via `__setitimer(ITIMER_REAL, ...)` round-trip.
- **Dependencies:** timer syscalls/wrappers and `libc_hidden_def`.
- **Integration role:** Supplies histogram `prof_rate` field when writing `gmon.out`.
- **Risks:** Returns `0` on failure/degenerate interval, which downstream tools must tolerate.
- **Study notes:** Intentionally conservative fallback (`0` as “impossible hertz”).

### `sources/base-system/glibc/gmon/profil.c`
- **Purpose:** Stub `__profil` implementation for targets lacking functional kernel/user support in this generic file.
- **Important symbols/config:** if `scale==0`, treat as disable and succeed; otherwise `ENOSYS`.
- **Dependencies:** errno machinery, weak alias `profil`, `stub_warning`.
- **Integration role:** Provides linkable baseline; sysdeps can override with real implementation.
- **Risks:** Profiling enable requests silently unavailable except for disable path.
- **Study notes:** `_mcleanup`/`gmon` logic may still run, but sampling activation can be nonfunctional on stubbed platforms.

### `sources/base-system/glibc/gmon/sprofil.c`
- **Purpose:** Stub implementation of `sprofil` multi-buffer statistical profiling API.
- **Important symbols/config:** `__sprofil(profp, profcnt, tvp, flags)` returns success only for `profcnt==0` (disable), else `ENOSYS`.
- **Dependencies:** `sys/profil.h`, `sys/time.h`, errno.
- **Integration role:** ABI presence with graceful disable behavior; sysdeps expected for real support.
- **Risks:** Callers must handle `ENOSYS`; tests account for this.
- **Study notes:** Mirrors `profil.c` stub semantics pattern.

### `sources/base-system/glibc/gmon/tst-gmon-gprof.sh`
- **Purpose:** Validate dynamic/PIE gprof call-count output from crafted test binary/data.
- **Important symbols/config:** parses `gprof -C` output via `awk`, compares sorted `(func,count)` pairs to expected sets; alternate expected names with dot-prefix for powerpc descriptors.
- **Dependencies:** `gprof`, POSIX shell tools (`awk`, `sort`, `cmp`, `diff`, `mktemp`).
- **Integration role:** Post-processing validator used by Makefile `tests-special`.
- **Risks:** Output-format coupling to `gprof` text; locale dependence mitigated by `LC_ALL=C`.
- **Study notes:** Pass condition allows either descriptor-style or normal symbol names.

### `sources/base-system/glibc/gmon/tst-gmon-pie.c`
- **Purpose:** PIE-specific wrapper test source.
- **Important symbols/config:** just `#include "tst-gmon.c"`.
- **Dependencies:** compile flags from Makefile (`PIE`, `-pg`, frame pointer).
- **Integration role:** Reuses same logic with different link/runtime mode.
- **Risks:** Behavior differences are toolchain/loader-mode sensitive, not source-level.
- **Study notes:** Pattern avoids code duplication across mode variants.

### `sources/base-system/glibc/gmon/tst-gmon-static-gprof.sh`
- **Purpose:** Validate static-binary gprof output (includes `main` call count expectation).
- **Important symbols/config:** same parsing flow as dynamic script, but expected set adds `main 1`; powerpc dot-symbol variant supported.
- **Dependencies:** same shell/gprof toolchain.
- **Integration role:** Ensures static profiling path emits coherent symbols/counts.
- **Risks:** Same formatting fragility as other gprof parser scripts.
- **Study notes:** Distinct expectation captures static startup/call-graph differences.

### `sources/base-system/glibc/gmon/tst-gmon-static-pie.c`
- **Purpose:** static-PIE test wrapper.
- **Important symbols/config:** includes shared `tst-gmon.c`.
- **Dependencies:** static-PIE enablement in build config.
- **Integration role:** exercises profiling under static-PIE startup/runtime.
- **Risks:** availability guarded in Makefile due to platform/toolchain support variability.
- **Study notes:** Pure build-mode probe.

### `sources/base-system/glibc/gmon/tst-gmon-static.c`
- **Purpose:** static (non-PIE) test wrapper.
- **Important symbols/config:** includes shared `tst-gmon.c`.
- **Dependencies:** static CRT/profiling link path.
- **Integration role:** validates static profiling baseline.
- **Risks:** mostly in toolchain/startfile behavior, not test logic.
- **Study notes:** same call graph as base `tst-gmon`.

### `sources/base-system/glibc/gmon/tst-gmon.c`
- **Purpose:** Deterministic call-graph generator for gprof validation.
- **Important symbols/config:** weak + optimization-barrier functions `f1`, `f2`, `f3`; `f3(1000)` drives predictable counts; inline asm blocks tail-call elimination.
- **Dependencies:** compiler attributes from `<sys/cdefs.h>`, profiling compile flags.
- **Integration role:** canonical workload reused by PIE/static/static-PIE wrappers and gprof check scripts.
- **Risks:** optimization changes could skew counts; barriers mitigate but are compiler-contract dependent.
- **Study notes:** Expected counts map to known structure: `f1` twice per loop via `f2` plus direct calls.

### `sources/base-system/glibc/gmon/tst-mcleanup.c`
- **Purpose:** Regression test for double `_mcleanup()` invocation safety.
- **Important symbols/config:** explicit `_mcleanup()` call, then implicit atexit invocation.
- **Dependencies:** `sys/gmon.h` and runtime cleanup registration.
- **Integration role:** verifies robustness under API misuse (no crash/double-free).
- **Risks:** test intentionally relies on undefined/incorrect usage pattern.
- **Study notes:** Validates recent safety reset behavior in `_mcleanup`.

### `sources/base-system/glibc/gmon/tst-mcount-overflow-check.sh`
- **Purpose:** Assert overflow-path diagnostics and absence of generated profiling data files.
- **Important symbols/config:** `grep` checks for two exact messages; fails if any `$1.data.*` exists.
- **Dependencies:** prior redirected test output file (`$program.out`) from Makefile ARGS redirection.
- **Integration role:** verifies tunable misconfiguration warning + `mcount` tolimit overflow handling.
- **Risks:** exact message-text coupling (wording changes break test).
- **Study notes:** Ensures failure mode is explicit and non-silent.

### `sources/base-system/glibc/gmon/tst-mcount-overflow.c`
- **Purpose:** Generate dense/varied call graph to force `mcount` arc-buffer exhaustion under low arc tunables.
- **Important symbols/config:** macro-expanded families `f1_*`, `f2_*`, looped `f3`; `REPS` fan-out pattern; optimization barriers and tail-call prevention.
- **Dependencies:** profiling instrumentation and tunables set in Makefile (`minarcs/maxarcs`).
- **Integration role:** stress workload for overflow error-path and no-output guarantee.
- **Risks:** Depends on optimizer preserving intended call shape; barriers reduce but do not eliminate compiler variance risk.
- **Study notes:** Combined with tunables intentionally sets `maxarcs < minarcs` to test both warning and overflow behavior.

### `sources/base-system/glibc/gmon/tst-profile-static.c`
- **Purpose:** Basic static `-profile` link-mode smoke test.
- **Important symbols/config:** `do_test()` prints text; integrated via `TEST_FUNCTION` and shared `test-skeleton.c`.
- **Dependencies:** test harness infrastructure and linker `-profile` availability (gated away for clang case in Makefile).
- **Integration role:** checks static profiling startup/runtime path is buildable/runnable.
- **Risks:** very shallow functional coverage (mostly linkage/smoke).
- **Study notes:** primarily guards regression in special static profiling link mode.

### `sources/base-system/glibc/gmon/tst-sprofil.c`
- **Purpose:** Exerciser for `sprofil` API across multiple profiling buffers/ranges and overflow slot behavior.
- **Important symbols/config:** `struct prof` array setup with varied offsets/sizes, overflow counter entry, recursive `fac()` workload, runtime dump of nonzero bins.
- **Dependencies:** `sprofil`, `gettimeofday`, `timersub`, `errno` handling of `ENOSYS`.
- **Integration role:** functional test for platforms with real `sprofil`; graceful pass (`exit 0`) on stubbed `ENOSYS`.
- **Risks:** target/address assumptions are architecture-sensitive; output is informational and not strict golden-checked here.
- **Study notes:** demonstrates expected call pattern: enable -> run workload for ~1000 ticks -> disable -> inspect counters/overflow.

