# Research: sources/base-system/shadow/tests/usertools/useradd/17_useradd_usage-f_invalid2/useradd.test

Source group: `group-007761-b288b46a8479`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/17_useradd_usage-f_invalid2/config.txt`

- **Purpose**: Defines the fixture state for this `useradd` negative-usage test case. It describes expected account/group baseline before and after running the invalid command.
- **Important symbols/configuration**:
  - Commented credentials indicate known test passwords for `root` and `myuser` in the test harness context.
  - `user foo` is deliberately distributed across `/etc/group` and `/etc/gshadow` in asymmetric ways:
    - membership only in `/etc/group` (`users`)
    - membership only in `/etc/gshadow` (`tty`)
    - normal membership/admin combinations (`floppy`, `disk`, `fax`, `cdrom`)
  - This unusual matrix is likely intentional to catch accidental normalization/rewrites.
- **Dependencies**: Consumed by shared test setup/restore utilities (from `common/config.sh`) that materialize `config/etc/*` snapshots used for comparisons.
- **Integration role**: Serves as the expected “no mutation” baseline when `useradd` exits on invalid `-f` input.
- **Risks**:
  - Subtle fixture semantics (group vs gshadow-only membership) are easy to misread and may cause false debugging assumptions.
  - Password comments could be mistaken as runtime secrets; they are test-only metadata.
- **Study notes**:
  - The key learning value is the cross-file group state asymmetry; track this when interpreting compare failures.
  - Pair this file with final `compare_file.pl` checks in the test script.

---

### `sources/base-system/shadow/tests/usertools/useradd/17_useradd_usage-f_invalid2/useradd.test`

- **Purpose**: Verifies `useradd` error handling for invalid inactivity value: `useradd -f '-2' nobody`.
- **Important symbols/configuration**:
  - `set -e` enforces fail-fast behavior.
  - Shared libs: `../../../common/config.sh`, `../../../common/log.sh`.
  - Lifecycle controls:
    - `save_config` before mutation.
    - `trap '... restore_config' 0` for failure-safe cleanup.
    - `change_config` to enter isolated test config.
    - final `restore_config` + `trap '' 0` on success.
  - Core assertion:
    - command must fail, capture `status`, require `status == 3`.
    - stderr must exactly match golden file: `diff -au data/usage.out tmp/usage.out`.
  - Non-regression assertions: compare `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against fixture copies.
- **Dependencies**:
  - Shell environment with `useradd`, `diff`, and test harness scripts/tools.
  - Golden output at `data/usage.out`.
  - `../../../common/compare_file.pl` for canonical file comparisons.
- **Integration role**: One case in `shadow`’s usertools regression suite ensuring invalid CLI usage returns the expected code/message and leaves account DB files untouched.
- **Risks**:
  - Exit code `3` and usage text are strict; upstream wording/code changes can break test even if behavior is still acceptable.
  - Locale/translation differences may affect stderr matching if environment is not normalized.
  - Assumes consistent temporary path handling (`tmp/usage.out`) and writable test workspace.
- **Study notes**:
  - This is both a **behavior** test (invalid `-f` rejected) and a **state integrity** test (no file mutations).
  - The `&& exit 1 || { status=$?; }` pattern is intentional to invert success/failure expectations for a negative test.

