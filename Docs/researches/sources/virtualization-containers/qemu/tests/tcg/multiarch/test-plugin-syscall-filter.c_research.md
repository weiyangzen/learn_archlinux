# Research: sources/virtualization-containers/qemu/tests/tcg/multiarch/test-plugin-syscall-filter.c

Source group: `group-036963-09805a7cce0f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/tcg/multiarch/Makefile.target`
- **Purpose:** Build/run orchestration for multiarch TCG linux-user tests; included by parent `tests/tcg/Makefile.target`.
- **Key symbols/config:** `MULTIARCH_SRC`, `MULTIARCH_SRCS`, `MULTIARCH_TESTS`, `TESTS`, `EXTRA_RUNS`; feature gates on `TARGET` (`%-linux-user`), `CONFIG_PLUGIN`, `CONFIG_ARM_COMPATIBLE_SEMIHOSTING`, `GDB`, `GITLAB_CI`.
- **Dependencies:** `run-test`, `skip-test`, `conditional-diff-out` macros from parent makefiles; QEMU binary/options; plugin libs/scripts; `tests/guest-debug/run-test.py`.
- **Integration role:** Central point that adds per-test CFLAGS/LDFLAGS (`-lm`, `-pthread`, `-lrt`), special run targets (gdbstub, plugin, semihosting), and CI-specific skips.
- **Risks/study notes:** Heavy conditional behavior can hide regressions (tests silently skipped in CI/no-GDB/no-plugin modes); local reproduction requires matching env vars and toolchain features.

### `sources/virtualization-containers/qemu/tests/tcg/multiarch/README`
- **Purpose:** Minimal descriptor: “Multi-architecture linux-user tests.”
- **Integration role:** Documents directory intent only.
- **Risk/study notes:** No operational guidance; real behavior must be learned from `Makefile.target` and test sources.

### `sources/virtualization-containers/qemu/tests/tcg/multiarch/catch-syscalls.c`
- **Purpose:** Exercise syscall catchpoint behavior for gdbstub tests.
- **Important symbols:** Global `catch_syscalls_state` transitions through `"pipe2"`, `"write"`, `"read"`, `"check"`, `"close"`, `"end"`; `end_of_main()` marker.
- **Dependencies:** `pipe2`, `read`, `write`, `close`; used by `run-gdbstub-catch-syscalls`.
- **Integration role:** Provides deterministic syscall sequence/state visible to debugger scripts.
- **Risks/study notes:** State string is test-observable ABI; changing labels/order can break Python gdb tests.

### `sources/virtualization-containers/qemu/tests/tcg/multiarch/float_convd.c`
- **Purpose:** Validate double-to-float/int conversion behavior and FP exception flags under multiple rounding modes.
- **Important symbols/config:** `round_flags[]`; macro-generated `convert_double_to_{int32,uint32,int64,uint64}`; uses `feclearexcept`, `fesetround`.
- **Dependencies:** `float_helpers.h` API (`get_f64`, `fmt_f32/f64`, `fmt_flags`), math/fenv libs (`-lm` via make rules).
- **Integration role:** Cross-arch numeric-conversion conformance signal for TCG.
- **Risks/study notes:** Host/libc fenv support differs; output formatting is part of reference comparison.

### `sources/virtualization-containers/qemu/tests/tcg/multiarch/float_convs.c`
- **Purpose:** Same pattern as `float_convd.c` but single-to-double/int conversions.
- **Important symbols/config:** `round_flags[]`, macro-generated integer conversion helpers; commented `convert_single_to_half`.
- **Dependencies:** `float_helpers.h`, fenv/math runtime.
- **Integration role:** Complements conversion matrix coverage for FP paths.
- **Risks/study notes:** Unsigned print format uses signed `PRId*` in macros, so interpretation is test-format driven, not semantic unsigned display.

### `sources/virtualization-containers/qemu/tests/tcg/multiarch/float_helpers.h`
- **Purpose:** Shared float test helper API and portability shim for missing FP exception macros.
- **Important symbols:** `get_num_f{16,32,64}`, `get_f{16,32,64}`, `fmt_f{16,32,64}`, `fmt_flags`.
- **Dependencies:** Implementation in `libs/float_helpers.c` (compiled explicitly in make rule).
- **Integration role:** Normalizes test data generation/printing across FP test binaries.
- **Risks/study notes:** Defining missing `FE_*` to `0` can mask unsupported exceptions; tests should be interpreted with that portability behavior in mind.

### `sources/virtualization-containers/qemu/tests/tcg/multiarch/float_madds.c`
- **Purpose:** Test fused multiply-add single-precision behavior across rounding modes.
- **Important symbols:** `do_madds()` uses `__builtin_fmaf`; round loop + special Launchpad bug vectors (`# LP184149`).
- **Dependencies:** `float_helpers.h`, fenv.
- **Integration role:** Stresses FMA precision/exception handling and historical regression cases.
- **Risks/study notes:** Includes boundary literals and relies on exact textual output; sensitive to compiler/libm/FENV differences.

### `sources/virtualization-containers/qemu/tests/tcg/multiarch/fnmsub.c`
- **Purpose:** Validate downward-rounding fused negative multiply-subtract result bit pattern.
- **Important symbols/config:** Arch-specific inline asm for `loongarch`, `ppc64` (fallback `-fma` expression otherwise); checks `r.l == 0xdfefffffffffffff`.
- **Dependencies:** `fenv.h`, `math.h`, arch instruction support.
- **Integration role:** Targeted correctness probe for fused op lowering/translation.
- **Risks/study notes:** Skipped effectively when `FE_DOWNWARD` unavailable; inline asm paths are architecture-conditional and brittle to compiler constraints.

### `sources/virtualization-containers/qemu/tests/tcg/multiarch/follow-fork-mode.c`
- **Purpose:** GDB follow-fork-mode behavior test using a chain of forks.
- **Important symbols:** `break_after_fork()` marker; depth `42`; parent/child byte pipe handshake; exit-status decrement chain.
- **Dependencies:** `fork`, `pipe`, `waitpid`, `assert`.
- **Integration role:** Backend program for `run-gdbstub-follow-fork-mode-{child,parent}` scripts.
- **Risks/study notes:** Highly debugger-script coupled (breakpoint placement and process selection semantics).

### `sources/virtualization-containers/qemu/tests/tcg/multiarch/late-attach.c`
- **Purpose:** Test debugger late attach and signal injection handling.
- **Important symbols/config:** `phase` global (`"sigwait"` marker); guarded `sigwait` under env `LATE_ATTACH_PY`; post-check `sigpending`.
- **Dependencies:** POSIX signals, environment variable coordination from runner.
- **Integration role:** Used by `run-gdbstub-late-attach` with `--no-suspend`.
- **Risks/study notes:** Depends on orchestrated external signal timing; race-sensitive if run outside intended harness.

### `sources/virtualization-containers/qemu/tests/tcg/multiarch/munmap-pthread.c`
- **Purpose:** Detect race between executable `mmap/munmap` and thread creation.
- **Important symbols:** `thread_mmap_munmap`, `thread_dummy`, template code from `nop_func`.
- **Dependencies:** `pthread`, `mmap/munmap`, RWX pages, `nop_func.h`.
- **Integration role:** Concurrency stress for TB lifecycle and memory map updates.
- **Risks/study notes:** Architecture coverage depends on `nop_func` availability; otherwise test exits success (no coverage).

### `sources/virtualization-containers/qemu/tests/tcg/multiarch/noexec.c.inc`
- **Purpose:** Shared harness for arch-specific execute-fault (`PROT_NONE`) tests.
- **Important symbols:** `struct noexec_test`; arch hooks `arch_mcontext_pc/arg/flush`; `handle_segv()` validates `si_addr`, PC, argument.
- **Dependencies:** `sigaction(SIGSEGV)`, `mprotect`, `ucontext/mcontext` arch decoding supplied by including source.
- **Integration role:** Reusable core for per-arch no-exec fault validation and TB invalidation checks.
- **Risks/study notes:** Pointer arithmetic on `void *` and mcontext interpretation are non-portable by design; correctness depends on arch-specific companion code.

### `sources/virtualization-containers/qemu/tests/tcg/multiarch/nop_func.h`
- **Purpose:** Architecture-specific no-op/return instruction byte templates safe to copy/execute.
- **Important symbols:** `static const char nop_func[]` with ISA-conditional opcodes.
- **Dependencies:** Compile-time arch macros (`__aarch64__`, `__x86_64__`, etc.).
- **Integration role:** Shared executable payload for mmap/protection/thread race tests.
- **Risks/study notes:** Unsupported arch yields zero-length array, causing dependent tests to no-op pass.

### `sources/virtualization-containers/qemu/tests/tcg/multiarch/overflow.c`
- **Purpose:** Verify overflow builtins (`__builtin_{add,sub}_overflow`) for 32/64-bit signed operations.
- **Important symbols:** `overflow_add_32/64`, `overflow_sub_32/64`; boundary globals near `INT_MIN`/`LLONG_MIN`.
- **Dependencies:** Compiler builtin semantics.
- **Integration role:** Checks translated arithmetic overflow detection behavior.
- **Risks/study notes:** Uses constants like `-9223372036854775808ULL`; conversion rules are subtle and compiler warnings may vary.

### `sources/virtualization-containers/qemu/tests/tcg/multiarch/prot-none.c`
- **Purpose:** Ensure debugger can inspect/modify data in `PROT_NONE` pages.
- **Important symbols:** `break_here(q)` marker; env guard `PROT_NONE_PY` expects content mutated from `"42"` to `"24"`.
- **Dependencies:** `mmap`, `mprotect`, gdbstub script `prot-none.py`.
- **Integration role:** Program side of disabled/conditional `run-gdbstub-prot-none`.
- **Risks/study notes:** Explicitly marked bitrotted in Makefile comments; CI behavior differs (forced skip on GitLab).

### `sources/virtualization-containers/qemu/tests/tcg/multiarch/segfault.c`
- **Purpose:** Minimal deliberate segfault generator for debugger tests.
- **Important symbols:** Reads from `0xdeadbeef` when `-s` arg passed.
- **Dependencies:** Used by gdbstub siginfo test target.
- **Integration role:** Controlled crash endpoint.
- **Risks/study notes:** `main` lacks explicit return in non-crash path (benign in C but style issue).

### `sources/virtualization-containers/qemu/tests/tcg/multiarch/sha1.c`
- **Purpose:** Embedded SHA-1 implementation + workload to produce deterministic hash output.
- **Important symbols:** `SHA1{Init,Update,Final,Transform}`; main hashes 4096-byte patterned buffer 1000 times and prints `SHA1=...`.
- **Dependencies:** Endianness macros (`BYTE_ORDER`, `LITTLE_ENDIAN/BIG_ENDIAN`), libc memory ops.
- **Integration role:** Used both as computation test and gdbstub target binary in multiple debugger scenarios.
- **Risks/study notes:** Legacy imported code with suppression flags in Makefile (`-Wno-stringop-overread`); maintain as borrowed reference rather than refactor target.

### `sources/virtualization-containers/qemu/tests/tcg/multiarch/sha512.c`
- **Purpose:** Self-contained SHA-512 implementation plus TAP-style vector tests.
- **Important symbols:** SHA core (`Transform`, `Round`, `sha512_*`), hex encode/decode helpers, minimal TAP framework (`plan_tests`, `ok1`, `exit_status`), static NIST vectors.
- **Dependencies:** Endianness handling, asserts, libc; no external test framework required.
- **Integration role:** Validates arithmetic/bitwise correctness across target translation.
- **Risks/study notes:** Final two message-schedule rounds use `w14 + ...` / `w15 + ...` without assignment unlike previous `+=`, which is worth close review when debugging mismatches.

### `sources/virtualization-containers/qemu/tests/tcg/multiarch/sigbus.c`
- **Purpose:** Trigger/validate SIGBUS on unaligned access where architecture enforces alignment.
- **Important symbols:** Global misaligned pointer `p`; SA_SIGINFO handler asserts `si_code`/`si_addr`; arch-specific atomic/load asm paths.
- **Dependencies:** ISA-specific instructions; `BYTE_ORDER` for fallback value check.
- **Integration role:** Signal semantics and alignment-fault behavior check.
- **Risks/study notes:** Fallback path sets `allow_fail=1` and accepts no-signal behavior; coverage differs significantly by ISA.

### `sources/virtualization-containers/qemu/tests/tcg/multiarch/signals.c`
- **Purpose:** Stress linux-user signal delivery with realtime timer + multithreading.
- **Important symbols:** TLS `__thread signal_count`; shared `total_signal_count`; `sig_alarm` increments atomic counter; threads observe counts.
- **Dependencies:** `pthread`, POSIX timers (`timer_create/settime/delete`), `SIGRTMIN`.
- **Integration role:** Broader signal/timer/thread interaction regression test.
- **Risks/study notes:** Uses non-atomic loop condition reads in threads (`while (total_signal_count < job->count)`), acceptable for stress test but timing-sensitive/flaky potential.

### `sources/virtualization-containers/qemu/tests/tcg/multiarch/sigreturn-sigmask.c`
- **Purpose:** Verify `sigreturn` preserves blocked signal mask.
- **Important symbols:** `seen_sig`, handler for `SIGUSR1`, blocked `SIGUSR2`, `sigwait` on worker-triggered signal.
- **Dependencies:** `pthread`, `sigaction`, `sigprocmask`, `sigwait`.
- **Integration role:** Targeted correctness check for signal frame restore logic.
- **Risks/study notes:** Assert-driven; failures abort immediately without rich diagnostics.

### `sources/virtualization-containers/qemu/tests/tcg/multiarch/tb-link.c`
- **Purpose:** Ensure a spinning translated block is invalidated after code patching, allowing thread exit.
- **Important symbols:** ISA opcode constants `READY/LOOP/RETURN/NOP`; runtime code buffer; `hold` flag cleared by generated code.
- **Dependencies:** RWX `mmap`, `pthread`, `__builtin___clear_cache`, ISA-specific machine code constants.
- **Integration role:** Direct TB linking/invalidation regression test.
- **Risks/study notes:** Only active on listed ISAs; includes `alarm(2)` guard, indicating potential hang risk if invalidation fails.

### `sources/virtualization-containers/qemu/tests/tcg/multiarch/test-aes-main.c.inc`
- **Purpose:** Generic AES round-transform verifier using NIST FIPS 197 intermediate state vectors.
- **Important symbols:** `State`, `Round`, `rounds[]`; external test hooks (`test_SB_SR`, `test_MC`, inverse variants); `verify`.
- **Dependencies:** Arch/impl-specific functions provided by includer; fixed test corpus.
- **Integration role:** Shared main/harness for AES instruction or helper-specific test binaries.
- **Risks/study notes:** Functions return `bool` to indicate availability; missing operations may silently skip checks.

### `sources/virtualization-containers/qemu/tests/tcg/multiarch/test-mmap.c`
- **Purpose:** Comprehensive mmap/mremap behavior test suite for linux-user emulation.
- **Important symbols/config:** `pagesize`, `pagemask`, `fail_unless`; many scenario functions (anonymous/file/fixed/eof/invalid/shrink/beyond-address-space).
- **Dependencies:** `mmap/munmap/mremap`, temp file backing (`mkstemp`), page-size assumptions.
- **Integration role:** High-coverage memory-mapping semantics regression guard.
- **Risks/study notes:** Legacy style and broad assumptions (power-of-two pages, host behaviors); some known failing case left disabled (`collide_with_host`).

### `sources/virtualization-containers/qemu/tests/tcg/multiarch/test-plugin-syscall-filter.c`
- **Purpose:** Validate plugin-based syscall interception/rewriting.
- **Important symbols/config:** magic syscall `4096` with arg `0x66CCFF` expecting return `0xFFCC66`; compile-time `SKIP` path if plugin unavailable.
- **Dependencies:** Plugin implementation in `tests/tcg/plugins/syscall.c`; Linux `syscall()`.
- **Integration role:** Consumer test for plugin instrumentation pipeline.
- **Risks/study notes:** ISA syscall-number quirks documented in source; fragile if kernel/ABI starts using syscall 4096.

### `sources/virtualization-containers/qemu/tests/tcg/multiarch/testthread.c`
- **Purpose:** Simple pthread behavior smoke test with concurrent writers.
- **Important symbols:** `thread1_func`, `thread2_func`, `checked_write`.
- **Dependencies:** `pthread`, `usleep`, stdout writes.
- **Integration role:** Used by generic threading checks and gdbstub thread-breakpoint test target.
- **Risks/study notes:** Output interleaving is expected; no strict ordering guarantees.

### `sources/virtualization-containers/qemu/tests/tcg/multiarch/threadcount.c`
- **Purpose:** Thread creation/accounting stress test (not semantics-heavy).
- **Important symbols:** `max_threads` (default 10, argv override), per-thread delay arg, join-all pattern.
- **Dependencies:** `pthread`, heap allocation.
- **Integration role:** Reproduces/guards against thread indexing/accounting regressions affecting plugins.
- **Risks/study notes:** Limited error checking (`pthread_create` return ignored); primarily workload generator.

### `sources/virtualization-containers/qemu/tests/tcg/multiarch/vma-pthread.c`
- **Purpose:** Stress concurrent VMA permission mutations with simultaneous read/write/execute activity.
- **Important symbols/config:** Region/page bit masks (`PAGE_IDX_*`), `struct context`, 5-thread model (read/write/execute + 2 mutators), `mutator_count` as stop condition.
- **Dependencies:** `pthread`, `mprotect`, RWX mappings, `/dev/null`, `nop_func.h`.
- **Integration role:** Detects races in VMA tracking, syscall permission checks, and executable mapping transitions.
- **Risks/study notes:** Marked flaky in CI (`Makefile` skips on GitLab); high timing sensitivity and architecture dependence (empty `nop_func` short-circuits test).

