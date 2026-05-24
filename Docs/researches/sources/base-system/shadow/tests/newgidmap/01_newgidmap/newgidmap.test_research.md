# Research: sources/base-system/shadow/tests/newgidmap/01_newgidmap/newgidmap.test

Source group: `group-006586-c5601d029e60`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newgidmap/01_newgidmap/config.txt`

- **Purpose**
  - Empty in this work item; likely a placeholder for per-test configuration overrides consumed by shared test helpers.

- **Important symbols/configuration**
  - No content, so no direct variables or settings are defined here.

- **Dependencies**
  - Indirect only: if test harness expects this file’s presence, behavior depends on harness logic outside this snippet.

- **Integration role**
  - Sits alongside `newgidmap.test` in a numbered test case directory, suggesting convention-based grouping in the Shadow test suite.

- **Risks**
  - If harness expects required keys in this file, emptiness could cause implicit defaults that are easy to miss.

- **Study notes**
  - Verify in `../../common/config.sh` whether empty `config.txt` is intentional and how defaults are resolved.

---

### `sources/base-system/shadow/tests/newgidmap/01_newgidmap/newgidmap.test`

- **Purpose**
  - Integration test for `newgidmap` in unprivileged user namespace flows.
  - Verifies successful GID map setup for a matching primary group and expected failure when process ownership/group context differs.

- **Important symbols/configuration**
  - `set -e`: aborts on unhandled command failure.
  - `save_config`, `change_config`, `restore_config`: shared harness configuration lifecycle.
  - `unpriv_userns=$(sysctl -n kernel.unprivileged_userns_clone)`: captures original kernel setting.
  - `trap ... 0`: cleanup/restoration on script exit (status log, config restore, temp cleanup, sysctl restore).
  - `/tmp/test-gidmap`: scratch directory for artifacts/errors.
  - `base=$(id -g foo)`: expected base GID for mapping.
  - Success path map: `newgidmap $pid 0 $base 1 1 1000000 1000`, then compare `/proc/$pid/gid_map` against `data/gid_map`.
  - Failure path: `runuser foo -g bar ...` expects `newgidmap` rejection and specific error text.
  - `log_start`/`log_status`: structured test logging.

- **Dependencies**
  - Shell/tools: `sh`, `sysctl`, `runuser`, `unshare`, `newgidmap`, `id`, `grep`, `cat`, `kill`, `mkdir`, `rm`.
  - Harness scripts: `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`.
  - Runtime prerequisites: users/groups `foo` and `bar` must exist; kernel must support user namespaces and `/proc/<pid>/gid_map`.

- **Integration role**
  - Part of Shadow’s `newgidmap` test suite; validates both positive and negative behavior around namespace GID mapping authorization.
  - Exercises interaction between userspace helper (`newgidmap`) and kernel namespace mapping interfaces.

- **Risks**
  - Global kernel knob mutation (`kernel.unprivileged_userns_clone`) can affect concurrent tests/processes.
  - Hardcoded `/tmp/test-gidmap` may conflict with parallel runs.
  - Timing sensitivity (`sleep 2`) before mapping may be flaky on slow/loaded systems.
  - Cleanup reliability depends on trap execution path and command availability.
  - Possible bug in status check: `test "status" != 0` compares literal string, not `$status`.

- **Study notes**
  - Confirm whether the literal `test "status" != 0` is intentional or a typo; likely should reference `$status`.
  - Check expected `data/gid_map` to understand exact mapping semantics being asserted.
  - Review `newgidmap` ownership checks to tie the failure message to internal authorization logic.

