# Research: sources/base-system/systemd/test/udev-dmi-memory-id-test.sh

Source group: `group-008899-4db47edcb1bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/test/test-udev.py`

- **Purpose**
  - End-to-end pytest harness for udev rule evaluation using a fake `/sys` + `/dev` tree on tmpfs.
  - Validates both `add` and `remove` phases for many rule semantics (matching, substitution, tags, permissions, priorities, continuations, IMPORT/PROGRAM behavior, etc.).

- **Important symbols/configuration**
  - `UDEV_BIN`: rule-runner binary from `UDEV_RULE_RUNNER` env, fallback `manual/test-udev-rule-runner`.
  - Global paths initialized by fixture: `UDEV_RUN`, `UDEV_RULES`, `UDEV_DEV`, `UDEV_SYS`.
  - `SYSTEMD_DEVICE_VERIFY_SYSFS=0`: disables strict sysfs verification for fake sysfs.
  - `Device` dataclass: expected node, links, perms, major/minor; has `check_add()` / `check_remove()`.
  - `Rules` dataclass + `RULES` list: table-driven test definitions; supports `repeat`, `delay`, and dynamic `device_generator`.
  - `udev_setup` fixture: mounts tmpfs, creates device nodes, builds fake sysfs via `sys-script.py`, runs `UDEV_BIN check`.
  - `test_udev`: parametrized over all `RULES`, runs add/remove and asserts filesystem outcomes.

- **Dependencies**
  - Python stdlib (`subprocess`, `tempfile`, `pathlib`, `pwd/grp/stat`, etc.) + `pytest`.
  - External commands/tools: `mount`, `umount`, `rm`, `systemd-detect-virt`.
  - Requires root privileges and a non-container/non-chroot runtime.
  - Depends on sibling script `sys-script.py` and the udev runner binary.

- **Integration role**
  - Acts as a high-coverage behavioral contract for udev rule parsing/execution and device-node/link management.
  - Used both in pytest runs and standalone (`__main__` uses `pytest.main`).

- **Risks / gotchas**
  - Highly environment-sensitive: root, mount capability, `mknod`, virtualization detection.
  - Large static `RULES` table is powerful but difficult to maintain/debug.
  - Global mutable state (`UDEV_*`) couples helper methods to fixture ordering.
  - `check_major_minor()` uses confusing variable names (`minor, major = ...`) even though resulting `makedev` call matches expected input ordering.

- **Study notes**
  - Add coverage by appending a `Rules.new(...)` entry; this is the intended extension point.
  - Focus areas worth tracing: `fork_and_run_udev()` concurrency/termination logic, `repeat`/`delay` timing tests, and symlink-priority conflict cases.

---

## `sources/base-system/systemd/test/test.service.in`

- **Purpose**
  - Template systemd service unit used by tests, with token placeholders for scenario-specific injection.

- **Important symbols/configuration**
  - Placeholders: `@wants@`, `@after@`, `@unit@`, `@command@`, `@memory-accounting@`, `@env@`, `@service@`.
  - Unit ordering: always `Wants`/`After` on `basic.target` and `network.target` plus injected deps.
  - Service behavior: `Type=oneshot`, cleanup pre-step (`rm -f /failed /testok`), fixed post-step script, controlled environment and unset `JOURNAL_STREAM`.

- **Dependencies**
  - systemd unit parser/runtime.
  - `/usr/lib/systemd/tests/testdata/units/post.sh`.
  - Upstream templating/substitution stage (likely build/test harness).

- **Integration role**
  - Reusable baseline unit for many test cases while allowing controlled variation through placeholders.

- **Risks / gotchas**
  - Placeholder substitution quality is critical; malformed injected fragments can produce invalid units.
  - Hardcoded filesystem paths (`/failed`, `/testok`) assume expected test filesystem context.

- **Study notes**
  - Track where this `.in` file is rendered and how placeholder inputs are sanitized/constructed.

---

## `sources/base-system/systemd/test/udev-dmi-memory-id-test.sh`

- **Purpose**
  - Small shell harness to validate `dmi_memory_id` output against a golden file via `diff -u`.

- **Important symbols/configuration**
  - Positional args: `$1` binary path, `$2` input file, `$3` expected output file.
  - Temporary output file via `mktemp --tmpdir`.
  - `trap` cleans temp file on exit/signals.
  - Subshell runs command with `set -x` for traceability, then diffs output.

- **Dependencies**
  - POSIX shell, `mktemp`, `diff`.
  - The tested binary (`dmi_memory_id`) supporting `-F <input>`.

- **Integration role**
  - Golden-test wrapper likely invoked by broader test orchestration for DMI memory ID parsing behavior.

- **Risks / gotchas**
  - Strict `set -e` means any command failure aborts quickly (good for CI, less diagnostic context if not logged externally).
  - Assumes GNU-like `mktemp --tmpdir` availability.

- **Study notes**
  - Useful as a pattern for other tiny golden-output CLI tests: isolate output, diff, always cleanup.

