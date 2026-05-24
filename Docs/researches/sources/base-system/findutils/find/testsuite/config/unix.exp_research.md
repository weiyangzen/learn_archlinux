# Research: sources/base-system/findutils/find/testsuite/config/unix.exp

Source group: `group-002081-ce8adfb7b3d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/base-system/findutils/find/testsuite/config/unix.exp](/home/sansha/Github/learn_archlinux/sources/base-system/findutils/find/testsuite/config/unix.exp)

**Purpose**
- DejaGNU/Tcl test harness glue for GNU `find` tests on Unix-like systems.
- Locates the built `find` binary (`FTSFIND`), defines shared test helpers, runs tests across optimization levels, and normalizes/compares output.

**Important symbols and configuration**
- `FTSFIND`: path to test binary, discovered near `base_dir` and validated.
- `FINDFLAGS`: extra global flags passed to `find` (default `""`).
- `GNU_FINDUTILS_FD_LEAK_CHECK=1`: exported via `env` to enable FD leak checks in tested program.
- `OPTIMISATION_LEVELS`: optional override for levels; default `{0 1 2 3}`.
- `SKIP_NEW`: can skip running the “new” binary path in `find_start`.

**Key procedures**
- `find_version`: runs `find --version` and logs first line.
- `find_start`: main entry for tests; validates setup and iterates `-O0..-O3` (or overridden levels).
- `do_find_start`: executes command, checks expected pass/fail semantics (`p/f/xp/xf`), sorts output, compares against expected `.xo`.
- `find_exit`: cleanup for temporary files.
- Safety/utility helpers: `safe_path`, `path_setting_is_unsafe`, `fs_superuser`, `touch`, `mkdir`.

**Dependencies**
- DejaGNU primitives: `verbose`, `which`, `clone_output`, `setup_xfail`, `pass`, `fail`, `untested`, `send_log`, `send_user`.
- External tools invoked via `exec`: `sed`, `sort`, `diff -u`, `rm`, `mkdir`, `chmod`.
- Filesystem conventions: expected `.xo` baseline files and optional `inputs/` directory relative to test script location.

**Integration role**
- Central reusable test runtime layer for individual `find` test scripts.
- Encodes expected-result workflow: run command, normalize ordering, locale-tolerant comparison.
- Provides environment guards (`PATH` sanity, superuser detection) to avoid false results in fragile tests.

**Risks and caveats**
- Uses shell-like command strings and `eval` in places; generally test-controlled, but fragile if parameters contain special characters.
- Heavy reliance on external Unix utilities can cause platform variance.
- Sorting output intentionally hides traversal order differences; good for determinism but may mask order-sensitive regressions.
- Temporary file names (`find.out`, `cmp.out`, `tmp000`) are global and could collide in parallel runs.

**Study notes**
- Pass/fail mode parsing (`p/f/xp/xf`) is core to understanding expected outcomes and xfail behavior.
- Read `do_find_start` carefully for the full lifecycle: command execution, return-code assertion, output normalization, expected-output diff.
- `safe_path` and `fs_superuser` explain why some tests may report `untested` instead of pass/fail.

