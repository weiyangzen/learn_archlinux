# Research: sources/base-system/util-linux/tests/ts/enosys/seccomp

Source group: `group-009417-b99a63e44e81`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/util-linux/tests/ts/enosys/enosys`

**Purpose**
- End-to-end test driver for util-linux `enosys` behavior injection, validating syscall/ioctl fault simulation and list output.
- Exercises baseline execution plus injected failures for `fallocate`, `execve`, and `ioctl`.

**Important symbols / configuration**
- `TS_TOPDIR`, `TS_DESC`: test metadata and harness root.
- `functions.sh` + `ts_init/ts_finalize`: shared test harness lifecycle.
- `TS_HELPER_ENOSYS`: helper binary/script that performs specific operations (`fallocate`, `exec`, `ioctl` modes).
- `TS_CMD_ENOSYS`: command under test, invoked with:
  - `--syscall <name>` and `--syscall <name>:<errno|number>`
  - `--ioctl <name|number>` and `--ioctl <name>:<errno|number>`
  - `--list`, `--list-ioctl`

**Dependencies**
- Harness functions from `tests/ts/functions.sh`.
- Runtime tools used in one path: `grep`, `awk` (for resolving numeric ioctl ID from `--list-ioctl` output).
- Kernel/userspace support for tested syscalls and ioctl constants.

**Integration role**
- Fits into util-linux test suite as behavioral verification for `enosys` fault-injection semantics.
- Validates both symbolic and numeric selector paths, mixed selector ordering, and per-subtest logging to `TS_OUTPUT`/`TS_ERRLOG`.

**Risks / fragility**
- Parsing `--list-ioctl` with `grep FIOCLEX | awk '{print $1}'` is output-format sensitive.
- No explicit assertions on command exit codes/output per invocation; relies on harness/logging side effects.
- Environment-dependent syscall/ioctl availability may vary across kernels/architectures.

**Study notes**
- Subtests are logically partitioned: `basic`, `exec`, `ioctl`, `list`.
- Useful as a usage matrix for `enosys` CLI combinations, including errno by name (`ENOMEM`) and numeric (`12`).

---

## FILE: `sources/base-system/util-linux/tests/ts/enosys/seccomp`

**Purpose**
- Verifies that an `enosys`-generated seccomp filter dump can be applied to a child process via `setpriv`, and that filter count increases.

**Important symbols / configuration**
- `TS_DESC="seccomp-filter"` identifies this scenario.
- Required commands checked up front:
  - `TS_CMD_ENOSYS`
  - `TS_CMD_SETPRIV`
  - `mktemp`, `awk`
- `ts_skip_exitcode_not_supported` after a smoke run of `"$TS_CMD_ENOSYS" true`.
- `SECCOMP_FILTER_FILE`: temp artifact created in harness output directory.
- Key metric read from `/proc/self/status`: `Seccomp_filters`.

**Dependencies**
- Linux `/proc/self/status` exposing `Seccomp_filters`.
- `setpriv --seccomp-filter <file>` support.
- Shell utilities: `awk`, `tr`, `mktemp`, `rm`.

**Integration role**
- Connects `enosys --dump` output format to a real consumer (`setpriv`), acting as cross-tool compatibility and runtime-application test.
- Guards optional platform support with skips instead of hard failures where unavailable.

**Risks / fragility**
- Assumes `Seccomp_filters` exists and is monotonic/comparable in this context.
- Comparison is purely numeric-count based; it does not validate functional syscall filtering behavior.
- Temp file handling is manual; cleanup only at end (would leak on abrupt termination).

**Study notes**
- Test logic is “export filter -> import filter in child -> compare `Seccomp_filters` count”.
- Good reference for minimal seccomp integration flow using util-linux tooling.

