# Research: sources/security/libcap/tests/libcap_launch_test.c

Source group: `group-026776-5a7b4b283a58`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/libcap/tests/.gitignore`
- **Purpose:** Excludes built test binaries/artifacts from version control for the `tests/` subtree.
- **Important symbols/config:** Entries match Makefile outputs: `psx_test`, `libcap_psx_test`, `libcap_launch_test`, `libcap_psx_launch_test`, `exploit`, `noexploit`, `uns_test`, `b219174`, plus `noop`.
- **Dependencies:** Indirectly coupled to target names in [`tests/Makefile`]( /home/sansha/Github/learn_archlinux/sources/security/libcap/tests/Makefile ).
- **Integration role:** Keeps repository clean during repeated security test runs.
- **Risks:** If new test binaries are added but not listed, accidental commits of generated executables can happen.
- **Study notes:** Use this as a quick inventory of expected test executables.

### `sources/security/libcap/tests/Makefile`
- **Purpose:** Builds and runs libcap/libpsx test programs, including privileged and multithreaded/security-regression scenarios.
- **Important symbols/config:** `DYNAMIC` selects shared vs static linking; `PTHREADS` gates libpsx-related tests; `SHARED` gates `b219174`; `FORCE_RPATH_LINKSO` sets runtime library path to `../libcap`; `sudotest` includes privileged runs.
- **Dependencies:** `../Make.Rules`; `../libcap` outputs (`libcap.so/.a`, `libpsx.so/.a`, `loader.txt`); `../progs/tcapsh-static`; system libs (`pthread`, `dl`).
- **Integration role:** Central orchestrator for validating capability semantics, launcher behavior, namespace exploit behavior, and pthread/process-wide security coherence.
- **Risks:** Test correctness depends on environment flags and privilege (`SUDO`), library order (`noexploit` note), and dynamic loader availability; static mode changes behavior significantly.
- **Study notes:** The exploit pair (`exploit` vs `noexploit`) and `b219174` flow encode key guarantees expected from libpsx.

### `sources/security/libcap/tests/b219174.c`
- **Purpose:** Regression test for kernel bug 219174 using a dynamically loaded threaded shared object.
- **Important symbols/config:** `dlopen("./weaver.so")`; `dlsym` for `weaver_*` functions; loop of `N_THREADS=37`; `psx_syscall6(SYS_prctl, PR_SET_KEEPCAPS, ...)`; expected totals `(2*(i+1))` or `(3*(i+1))`.
- **Dependencies:** `libdl`, `pthread`, `sys/psx_syscall.h`; runtime dependency on `weaver.so`.
- **Integration role:** Validates that `PR_SET_KEEPCAPS` updates remain coherent when interacting with threads launched from a shared object.
- **Risks:** Hard dependency on local `./weaver.so`; function pointer resolution is unchecked beyond null-handle; environment/link mode sensitivity.
- **Study notes:** Expected sum logic is the core pass/fail oracle; tie this with `weaver.c` behavior.

### `sources/security/libcap/tests/exploit.c`
- **Purpose:** Demonstrates per-thread capability-state escalation risk in multithreaded programs and why libpsx process-wide synchronization is needed.
- **Important symbols/config:** `handler()` reads caps via `cap_get_proc`/`cap_to_text`; `victim` thread remains privileged; main drops caps with `cap_set_proc(cap_init())`; `pthread_kill(peer, SIGRTMIN)` triggers handler on victim thread.
- **Dependencies:** `pthread`, `sigaction`, `libcap`.
- **Integration role:** Behavioral proof test used by Makefile’s `run_exploit_test` (`exploit` expected to succeed, `noexploit` expected to fail when linked with libpsx).
- **Risks:** Signal/thread timing assumptions; capability-string-length heuristic (`greatest_len`) is coarse but intentional for demonstration.
- **Study notes:** Compare link lines for `exploit` and `noexploit`; same source, different security outcome based on library set/order.

### `sources/security/libcap/tests/libcap_launch_test.c`
- **Purpose:** Table-driven test suite for `cap_launch` and launcher attribute APIs.
- **Important symbols/config:** `struct test_case_s` captures launch parameters (`chroot`, uid/gid/groups, iab text, mode, callback); sentinel `pass_on = NO_MORE`; `clean_out()` callback drops process caps; checks state restoration with `cap_compare(orig, final)`.
- **Dependencies:** `libcap` launcher/iab APIs, `waitpid`, optional `pthread` define path (`WITH_PTHREADS` compile-time switch exists but unused functionally here).
- **Integration role:** Verifies launcher behaviors for success/failure cases, privilege transitions, chroot/noop execution, and NOPRIV mode.
- **Risks:** Exit status compared as raw `waitpid` status integers (e.g., `256`), which is intentional but easy to misread; privileged/environment-dependent scenarios may vary.
- **Study notes:** The case matrix is the spec; each struct entry maps directly to one API combination and expected result.

### `sources/security/libcap/tests/libcap_psx_test.c`
- **Purpose:** Stress test for libcap+libpsx consistency across threads and forks while toggling `PR_SET_KEEPCAPS`.
- **Important symbols/config:** Worker `thread_fork_exit()` forks and toggles keepcaps in child; main loop creates 10 threads and alternates keepcaps with `cap_prctlw`.
- **Dependencies:** `pthread`, `libcap` prctl wrappers (`cap_prctl`, `cap_prctlw`), `sys/psx_syscall.h`, `waitpid`.
- **Integration role:** Confirms process-wide coherent security state under concurrent thread/fork activity.
- **Risks:** Timing-sensitive (`usleep`) and concurrency-heavy; failures may be intermittent on unusual schedulers.
- **Study notes:** Distinguish plain `cap_prctl` reads from `cap_prctlw` synchronized writes/checks.

### `sources/security/libcap/tests/noop.c`
- **Purpose:** Minimal static executable used in chroot launch test path.
- **Important symbols/config:** `main` immediately `exit(0)`.
- **Dependencies:** C runtime only.
- **Integration role:** Target binary for `cap_launcher_set_chroot` scenario in `libcap_launch_test`.
- **Risks:** None functionally; mostly a fixture.
- **Study notes:** Built `--static` by Makefile to run in chroot lacking shared libs.

### `sources/security/libcap/tests/psx_test.c`
- **Purpose:** Multithreaded/fork/exec test for psx-mediated propagation of `PR_SET_KEEPCAPS`.
- **Important symbols/config:** Shared state (`global_kept`, `step`, `replies`, `launched`, `started`) guarded by mutex/cond; `say_hello_expecting()` asserts per-thread keepcaps; parent alternates keepcaps across 10 iterations; early iterations add/join threads and one fork+exec child path.
- **Dependencies:** `pthread`, `prctl`, `psx_syscall`, `fork/execve/waitpid`.
- **Integration role:** Baseline unprivileged functional test (`run_psx_test`) for thread/process synchronization semantics.
- **Risks:** Complex synchronization and deliberate race pressure; output can duplicate around forks (commented in source).
- **Study notes:** The condition-variable choreography is central; wrong sequencing manifests as keepcaps mismatches.

### `sources/security/libcap/tests/uns_test.c`
- **Purpose:** Exploit-oriented test around user-namespace remapping and capability handling.
- **Important symbols/config:** Requires effective `CAP_SYS_ADMIN`; rotates uid/gid mapping via `/proc/<pid>/{uid_map,gid_map}` with `id_map`; child created using `clone(CLONE_NEWUSER|SIGCHLD)` and eventually `execv("/bin/bash")`.
- **Dependencies:** `libcap`, namespace syscalls (`clone`), `/proc` mapping files, pipes for parent/child coordination.
- **Integration role:** Privileged `sudotest` component validating whether namespace launch exploit path is possible; emits warning suggesting kernel upgrade if exploit works.
- **Risks:** Highly environment/kernel-policy dependent; may behave differently with namespace restrictions or mapping write rules.
- **Study notes:** Outcome is inverted from normal tests: exploit success is a security failure signal (`exit(1)`), blocked exploit is acceptable (`exit(0)` path via `bailok`).

### `sources/security/libcap/tests/weaver.c`
- **Purpose:** Threaded helper library/executable payload for `b219174` testing; measures aggregate keepcaps-derived totals across many threads.
- **Important symbols/config:** Global synchronization state (`primed`, `counter`, `total`, `trigger`); API surface `weaver_thread/setup/waitforit/terminate`; `SO_MAIN` entry (from `execable.h`) runs standalone shared-object mode test (`N_THREADS=10`, expected total `25`).
- **Dependencies:** `pthread`, `prctl`, local header [`weaver.h`]( /home/sansha/Github/learn_archlinux/sources/security/libcap/tests/weaver.h ), `../libcap/execable.h`.
- **Integration role:** Loaded by `b219174.c` via `dlopen`; also executable as shared-object entry during `run_b219174`.
- **Risks:** Synchronization protocol is subtle; signaling/waiting correctness is essential to avoid deadlocks or stale totals.
- **Study notes:** `total += PR_GET_KEEPCAPS + 2` drives expected arithmetic in both standalone and `b219174` callers.

### `sources/security/libcap/tests/weaver.h`
- **Purpose:** Public interface for weaver thread-control helpers.
- **Important symbols/config:** Declares `weaver_thread`, `weaver_setup`, `weaver_waitforit`, `weaver_terminate`.
- **Dependencies:** Requires `pthread_t` type at include sites.
- **Integration role:** Contract between `weaver.c` provider and `b219174` consumer (via `dlsym`-resolved equivalents).
- **Risks:** Header does not include `<pthread.h>` itself, so include-order discipline is required by users.
- **Study notes:** Minimal API, focused on lifecycle: setup -> spawn -> wait/collect -> terminate.

