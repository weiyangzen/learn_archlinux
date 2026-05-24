# Research: sources/base-system/shadow/tests/grouptools/groupmod/23_groupmod_change_gid_and_group_name_and_password/groupmod.test

Source group: `group-006247-257d824f18dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/groupmod/23_groupmod_change_gid_and_group_name_and_password/groupmod.test`

**Purpose**
- End-to-end regression test for `groupmod` updating one group’s **name**, **GID**, and **password** in one command.
- Verifies resulting system account databases match expected fixtures.

**Important symbols / configuration**
- `set -e`: aborts on first failing command.
- `cd $(dirname $0)`: runs relative to test directory.
- Sources shared helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle/control:
  - `save_config`, `change_config`, `restore_config`
  - `log_start`, `log_status`
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0` ensures cleanup and failure logging on abnormal exit.
- Core action:
  - `groupmod -n foo3 -g 1001 -p toto foo`
- Validation:
  - `compare_file.pl` against expected fixture files for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

**Dependencies**
- Runtime tools/scripts: `groupmod`, POSIX `sh`, `compare_file.pl`, shared `common/*.sh`.
- Assumes writable test environment where `/etc/*` account files are redirected/sandboxed by `change_config`.

**Integration role**
- Part of shadow suite’s `grouptools/groupmod` cases; specifically covers combined multi-attribute mutation.
- Confirms consistency across all relevant databases, not just `/etc/group`.

**Risks / fragility**
- `-p toto` passes password material directly on command line (visible in process list in real systems); acceptable in test context but security-sensitive pattern.
- Uses `trap ... 0` style (EXIT trap); behavior is shell-dependent but generally supported in this project’s target shells.
- Test correctness depends heavily on `change_config` isolation; if isolation fails, it could touch real `/etc/*`.

**Study notes**
- Good example of shadow tests asserting full-file golden outputs rather than field-level assertions.
- The `/etc/passwd` comparison likely checks for **no unintended changes** from a group operation.
- Useful reference for understanding expected side effects of `groupmod` across `group` and `gshadow` (and non-effects elsewhere).

