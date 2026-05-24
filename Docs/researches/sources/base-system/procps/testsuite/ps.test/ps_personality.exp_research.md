# Research: sources/base-system/procps/testsuite/ps.test/ps_personality.exp

Source group: `group-004401-9ed89a1f1749`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [ps_hugetlb.exp](/home/sansha/Github/learn_archlinux/sources/base-system/procps/testsuite/ps.test/ps_hugetlb.exp)
- **Purpose:** Validates `ps -o htprv` reports private HugeTLB memory for a known test process.
- **Important symbols/config:** `ps`, `hugetlb` binary path, `kbytes=2048`, `/proc/meminfo` probe, `HugePages_Free` gate.
- **Dependencies:** DejaGnu/Expect helpers (`spawn`, `expect_pass`, `kill_process`, `unsupported`), kernel HugeTLB support, compiled `test-hugetlb`.
- **Integration role:** Environment-gated functional test; only runs assertion when host has free huge pages.
- **Risks:** Host-state sensitivity (huge pages unavailable); strict regex expects exact `2048`; script does not close `meminfo` FD explicitly.
- **Study notes:** Good example of capability detection before asserting behavior.

### [ps_output.exp](/home/sansha/Github/learn_archlinux/sources/base-system/procps/testsuite/ps.test/ps_output.exp)
- **Purpose:** Broad regression suite for `ps` output-format options, alias fields, AIX descriptors, option conflicts, and delimiter behavior.
- **Important symbols/config:** Regex libraries (`ps_digit`, `ps_state`, `ps_time`, `ps_class`), `flag_match` table-driven tests, AIX parse error checks, `-a/-d/-ad` session-leader exclusion checks.
- **Dependencies:** `id`, `stat`, `/proc`, DejaGnu helpers (`make_testproc`, `kill_testproc`, `expect_pass/fail`), `pscommand`.
- **Integration role:** Core coverage file for output formatting/parsing semantics and CLI error paths.
- **Risks:** Regex-heavy and locale/time-format sensitive; potential kernel/procfs variation; `stat -c %s /proc/$pid/fd` assumes directory size maps to expected `fds` count behavior.
- **Study notes:** The `flag_match` matrix is the main structure to extend when adding new output fields.

### [ps_personality.exp](/home/sansha/Github/learn_archlinux/sources/base-system/procps/testsuite/ps.test/ps_personality.exp)
- **Purpose:** Confirms `PS_PERSONALITY` environment variable changes default `ps` header format.
- **Important symbols/config:** `pers_match` map for `bsd`, `linux`, `old`; temporary `env(PS_PERSONALITY)` override; reset to empty at end.
- **Dependencies:** `pscommand`, Expect harness.
- **Integration role:** Guards compatibility modes that affect default columns and user-facing output style.
- **Risks:** Header regex includes carriage return expectations (`\r`), which can be sensitive to terminal/pty behavior.
- **Study notes:** Small but high-value compatibility check for historical personalities.

### [ps_sched_batch.exp](/home/sansha/Github/learn_archlinux/sources/base-system/procps/testsuite/ps.test/ps_sched_batch.exp)
- **Purpose:** Verifies `ps` class/nice reporting for a `SCHED_BATCH` process.
- **Important symbols/config:** `nice_val=18`, `-o comm,cls,nice -ax`, expected class `B`.
- **Dependencies:** Harness helper lifecycle (`make_schedbatch_proc`, `kill_schedbatch_proc`), `test-schedbatch` helper binary.
- **Integration role:** Links scheduler policy introspection from kernel state to `ps` formatted output.
- **Risks:** Scheduler/priority changes may fail under restricted permissions or container policy; test assumes helper setup succeeded.
- **Study notes:** Focuses on one policy path; complements broader output checks in `ps_output.exp`.

### [ps_zombie.exp](/home/sansha/Github/learn_archlinux/sources/base-system/procps/testsuite/ps.test/ps_zombie.exp)
- **Purpose:** Ensures zombie processes are shown correctly across `cmd`/`comm`, Linux-style options, and BSD personality.
- **Important symbols/config:** `zombie_cmd` (`[test-zombie] <defunct>`), `zombie_comm`, `zombie_state` (`Z...`), `make_zombie_proc` gate, temporary `PS_PERSONALITY=bsd`.
- **Dependencies:** Zombie helper process creation/cleanup (`make_zombie_proc`, `kill_zombie_proc`), `pscommand`.
- **Integration role:** Validates process-state rendering for an important edge case (`defunct` tasks).
- **Risks:** TTY/time regex may vary by platform; timing races possible if zombie lifecycle is short or setup fails.
- **Study notes:** Good cross-personality state-format regression target.

### [test-hugetlb.c](/home/sansha/Github/learn_archlinux/sources/base-system/procps/testsuite/ps.test/test-hugetlb.c)
- **Purpose:** Creates a long-lived process with HugeTLB-backed mapping so `ps` can report hugepage-private usage.
- **Important symbols/config:** `mmap(... MAP_HUGETLB ...)`, CLI arg `size` in KB, infinite `getchar()` loop to keep process alive.
- **Dependencies:** Linux hugepage kernel support, `<sys/mman.h>`, runtime hugepage availability.
- **Integration role:** Fixture binary used by `ps_hugetlb.exp`.
- **Risks:** `atoi` parsing is loose; mapping may fail unless size/alignment/environment match hugepage constraints; unused `LENGTH` macro; potential indefinite hang by design.
- **Study notes:** Intentional “hold-open” test fixture pattern, not production memory-management code.

### [test-schedbatch.c](/home/sansha/Github/learn_archlinux/sources/base-system/procps/testsuite/ps.test/test-schedbatch.c)
- **Purpose:** Spawns a persistent process configured for `SCHED_BATCH` with a chosen nice value.
- **Important symbols/config:** `SCHED_BATCH` fallback define, `sched_setscheduler`, `setpriority(PRIO_PROCESS, 0, nice)`, infinite `getchar()` loop.
- **Dependencies:** Linux scheduler APIs (`<sched.h>`, `<sys/resource.h>`), permission to adjust scheduler/priority.
- **Integration role:** Fixture binary used by `ps_sched_batch.exp`.
- **Risks:** Error check `if (setpriority(...) || errno)` can misreport due to stale `errno`; no exit on setup failures, so tests may proceed with partially applied policy.
- **Study notes:** Designed for observability by `ps`, not strict failure semantics.

### [test-zombie.c](/home/sansha/Github/learn_archlinux/sources/base-system/procps/testsuite/ps.test/test-zombie.c)
- **Purpose:** Produces a zombie child (`fork` + child immediate exit) while parent remains alive.
- **Important symbols/config:** `fork`, child `exit(EXIT_SUCCESS)`, parent prints `Zombie pid: %d` and sleeps forever.
- **Dependencies:** POSIX process APIs (`fork`, `sleep`), runtime process table visibility.
- **Integration role:** Fixture binary behind zombie detection tests in `ps_zombie.exp`.
- **Risks:** Persistent parent/zombie if cleanup path fails; unreachable `(void)argc/(void)argv` after `return`; long-running loop by design.
- **Study notes:** Minimal deterministic zombie generator for state-rendering tests.

