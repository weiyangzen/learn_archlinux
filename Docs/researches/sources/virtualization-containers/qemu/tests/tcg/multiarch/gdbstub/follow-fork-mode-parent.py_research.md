# Research: sources/virtualization-containers/qemu/tests/tcg/multiarch/gdbstub/follow-fork-mode-parent.py

Source group: `group-036965-138aaff50c7c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/tcg/multiarch/gdbstub/catch-syscalls.py`
- Purpose: Validates GDB syscall catchpoints against QEMU gdbstub behavior (specific syscalls, deletion, catch-all).
- Important symbols/config: `check_state()`, `catch_syscalls_state`, `catch syscall pipe2 read`, `catch syscall`, `_exitcode`.
- Dependencies: GDB Python API (`gdb.execute`, `gdb.parse_and_eval`), shared harness (`test_gdbstub.main/report`), inferior exposing `catch_syscalls_state`, `main`, `end_of_main`.
- Integration role: Coverage for syscall-stop semantics and catchpoint lifecycle in multiarch gdbstub tests.
- Risks: Architecture-specific syscall catchpoint support; script handles this with SKIP on known GDB error text.
- Study notes: Verifies entry/exit stop sequence by counting two `continue` cycles per syscall.

## `sources/virtualization-containers/qemu/tests/tcg/multiarch/gdbstub/follow-fork-mode-child.py`
- Purpose: Tests `follow-fork-mode child` behavior, including child-following across many forks.
- Important symbols/config: `set follow-fork-mode child`, breakpoint `break_after_fork`, optional `catch syscall` for `fork/clone/clone2/clone3`, loop count `42`.
- Dependencies: GDB fork-following + syscall catchpoint support, harness `main/report`.
- Integration role: Ensures parent-side break/catch state is effectively not the active path when child-follow is enabled.
- Risks: Behavior varies by architecture and GDB syscall support; script soft-detects with `have_fork_syscall`.
- Study notes: Alternates `si`/`continue` on syscall entry to test that parent single-step state does not interfere.

## `sources/virtualization-containers/qemu/tests/tcg/multiarch/gdbstub/follow-fork-mode-parent.py`
- Purpose: Smoke test for `follow-fork-mode parent`.
- Important symbols/config: `set follow-fork-mode parent`, `_exitcode == 0`.
- Dependencies: GDB follow-fork setting, harness.
- Integration role: Baseline counterpart to child-follow test.
- Risks: Minimal assertions; may miss subtle fork event regressions.
- Study notes: Good sentinel test, not deep behavioral validation.

## `sources/virtualization-containers/qemu/tests/tcg/multiarch/gdbstub/interrupt.py`
- Purpose: Validates interrupt/resume thread consistency with scheduler locking.
- Important symbols/config: `check_interrupt(thread)`, `set scheduler-locking on`, `thr`, direct `$pc = loop`, async `gdb.post_event(...interrupt...)`.
- Dependencies: Multi-threaded inferior, GDB thread control, harness `gdb_exit/main/report`.
- Integration role: Exercises stop/resume correctness in threaded gdbstub flows.
- Risks: Direct PC manipulation assumes safe `loop` prologue; single-thread runs are skipped.
- Study notes: Intentionally minimizes side effects to avoid hiding gdbstub bugs.

## `sources/virtualization-containers/qemu/tests/tcg/multiarch/gdbstub/late-attach.py`
- Purpose: Tests attaching/continuing from a potentially late state and signaling inferior.
- Important symbols/config: `phase` variable (`start`/`sigwait`), breakpoint `sigwait`, `signal SIGUSR1`, `_exitcode`.
- Dependencies: Inferior state variable `phase`, signal handling path, harness.
- Integration role: Validates late-attach workflow and signal delivery via gdbstub.
- Risks: Assumes guest exposes `phase`; fallback handles missing symbol as pre-main.
- Study notes: Simple phase-machine assertion before delivering signal.

## `sources/virtualization-containers/qemu/tests/tcg/multiarch/gdbstub/memory.py`
- Purpose: Exercises stepping, breakpoints, and watchpoints on the multiarch memory test binary.
- Important symbols/config: `check_step()`, `check_break()`, `check_watches()`, watch types `WP_ACCESS/WP_READ/WP_WRITE`, backstop breakpoint `_exit`.
- Dependencies: GDB stepping/watchpoint support, symbols `main`, `test_data[128]`, harness.
- Integration role: Core system-debug behavior test for instruction and memory event handling.
- Risks: Symbol lookup result `ok` unused; assumptions about watchpoint support/timing can vary by target.
- Study notes: Uses `_exit` backstop to detect missed expected stops.

## `sources/virtualization-containers/qemu/tests/tcg/multiarch/gdbstub/prot-none.py`
- Purpose: Ensures GDB can read/write memory in `PROT_NONE`-related scenarios.
- Important symbols/config: `probe_proc_self_mem()`, breakpoint `break_here`, dereference `*(char[2] *)q`, write `set *(char[3] *)q = "24"`.
- Dependencies: `/proc/self/mem` usability, inferior symbol `q`, harness `gdb_exit/main/report`.
- Integration role: Validates memory access path through gdbstub under protection edge case.
- Risks: Host/container permissions can disable `/proc/self/mem`; script skips accordingly.
- Study notes: Includes environmental probe to avoid false negatives.

## `sources/virtualization-containers/qemu/tests/tcg/multiarch/gdbstub/registers.py`
- Purpose: Deep register-path validation: XML target description, remote-register listing, readability, and end-of-run diffs.
- Important symbols/config: `fetch_xml_regmap()`, `crosscheck_remote_xml()`, `initial_register_read()`, `complete_and_diff()`, GDB maintenance commands `maint print xml-tdesc` and `maint print remote-registers`.
- Dependencies: XML tdesc support, register APIs (`frame.read_register`), `_exit/_Exit` breakpoint workaround, harness.
- Integration role: Broad compatibility/integrity test for gdbstub register metadata and access.
- Risks: Fragile parsing of `remote-registers` text format; architecture quirks (hidden/pseudo regs, Microblaze `_Exit` fallback).
- Study notes: Strongest structural test in this set; tracks hidden vs seen registers explicitly.

## `sources/virtualization-containers/qemu/tests/tcg/multiarch/gdbstub/sha1.py`
- Purpose: Smoke test for source-level debugging of SHA1 test binary.
- Important symbols/config: breakpoint `SHA1Init`, `next` stepping, checks `context->state[0/1]` constants, `info registers`.
- Dependencies: Debug symbols/source mapping, harness.
- Integration role: Verifies practical source stepping and expression evaluation.
- Risks: `next` count depends on GDB prologue behavior; test already compensates with double `next`.
- Study notes: Combines control-flow stop with semantic data assertions.

## `sources/virtualization-containers/qemu/tests/tcg/multiarch/gdbstub/test-proc-mappings.py`
- Purpose: Confirms `info proc mappings` works via gdbstub path.
- Important symbols/config: architecture gate for `m68k`, command `info proc mappings`.
- Dependencies: GDB OSABI capabilities (`GDB_OSABI_LINUX` requirement), harness `gdb_exit/main/report`.
- Integration role: Coverage for proc-info transfer plumbing.
- Risks: Limited assertion depth (string type only); binary-name check is disabled due to page-size mismatch issue.
- Study notes: Explicitly documents known cross-page-size limitation.

## `sources/virtualization-containers/qemu/tests/tcg/multiarch/gdbstub/test-qxfer-auxv-read.py`
- Purpose: Tests auxv retrieval through gdbstub (`qXfer:auxv:read` path).
- Important symbols/config: `info auxv`, check for `"sha1"` marker.
- Dependencies: GDB auxv support, harness.
- Integration role: Verifies auxiliary vector transfer exposure.
- Risks: `report(auxv.find("sha1"), ...)` uses `str.find()` directly; `-1` is truthy in Python, so missing marker may incorrectly pass.
- Study notes: Should use `("sha1" in auxv)` or `auxv.find("sha1") != -1`.

## `sources/virtualization-containers/qemu/tests/tcg/multiarch/gdbstub/test-qxfer-siginfo-read.py`
- Purpose: Tests `Xfer:siginfo:read` by triggering SIGSEGV and inspecting `$_siginfo`.
- Important symbols/config: `continue`, `print/x $_siginfo`, expected `si_addr = 0xdeadbeef`.
- Dependencies: Inferior crash scenario, GDB special var `$_siginfo`, harness.
- Integration role: Validates signal metadata propagation through gdbstub.
- Risks: Same `str.find()` truthiness bug pattern (`-1` truthy), so missing address may still report success.
- Study notes: Replace with substring containment boolean check.

## `sources/virtualization-containers/qemu/tests/tcg/multiarch/gdbstub/test-thread-breakpoint.py`
- Purpose: Checks breakpoint hit in a threaded context.
- Important symbols/config: breakpoint `thread1_func`, `selected_frame().function()`.
- Dependencies: Threaded test binary with symbol `thread1_func`, harness.
- Integration role: Basic thread-aware breakpoint routing validation.
- Risks: `sym, ok = gdb.lookup_symbol(...)` result unused; assertion is function-name string only.
- Study notes: Good lightweight sanity check, but not thread-ID specific.

