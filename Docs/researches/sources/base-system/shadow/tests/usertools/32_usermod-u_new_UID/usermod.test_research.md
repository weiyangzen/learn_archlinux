# Research: sources/base-system/shadow/tests/usertools/32_usermod-u_new_UID/usermod.test

Source group: `group-007434-e5b70a582328`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/32_usermod-u_new_UID/config.txt`

- **Purpose**: Declares test precondition: user `foo` must exist with UID `1000`.
- **Important config**: Single state requirement (`user foo exists, UID 1000`), likely consumed by shared test harness/setup logic.
- **Dependencies**: Implicit dependency on framework that parses `config.txt` and provisions account state before running `usermod.test`.
- **Integration role**: Baseline fixture for a UID-change test; ensures deterministic starting identity.
- **Risks**: If fixture parsing/setup differs across environments, test may become flaky (e.g., `foo` already present with different UID).
- **Study notes**: Confirm where `config.txt` is interpreted in `tests/common` to understand fixture lifecycle and conflict handling.

### `sources/base-system/shadow/tests/usertools/32_usermod-u_new_UID/usermod.test`

- **Purpose**: End-to-end test verifying `usermod -u` changes a user’s UID and only expected account DB files change.
- **Important symbols/configuration**:
  - `set -e`: fail fast on command errors.
  - `. ../../common/config.sh`, `. ../../common/log.sh`: imports shared environment/config and logging helpers.
  - `save_config` / `change_config` / `restore_config`: snapshot, mutate, and restore system account files.
  - `trap '...; restore_config' 0`: guarantees cleanup and failure logging on exit.
  - `usermod -u 4242 foo`: operation under test.
  - `compare_file.pl`: validates `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against expected fixtures.
- **Dependencies**: Shell runtime, `usermod` binary, Perl compare script, expected data files (`data/passwd`, `config/etc/*`), and elevated privileges to edit account databases.
- **Integration role**: Part of Shadow’s `usertools` regression suite; confirms UID update behavior and non-regression of unrelated files.
- **Risks**:
  - Host-coupled if isolation is weak (touches real `/etc/*` unless test harness remaps/sandboxes).
  - Hardcoded username/UID may collide with local policy.
  - If trap/restore fails, test can leave persistent system state drift.
- **Study notes**:
  - Verify whether `change_config` uses chroot/tempdir or direct host edits.
  - Check expected `data/passwd` diff semantics (only UID field change vs. broader normalization).
  - Review neighboring `usermod` tests to map consistency of cleanup and assertion style.

