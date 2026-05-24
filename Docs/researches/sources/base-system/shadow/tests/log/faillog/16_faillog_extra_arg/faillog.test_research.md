# Research: sources/base-system/shadow/tests/log/faillog/16_faillog_extra_arg/faillog.test

Source group: `group-006355-a92b94b41f3a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/faillog/16_faillog_extra_arg/config.txt`

**Purpose**
- Test fixture metadata for the `faillog` extra-argument test case.
- Documents account/group layout and passwords expected by the broader test harness configuration workflow.

**Important Symbols / Configuration**
- Commented credential hints:
  - `root password: rootF00barbaz`
  - `myuser password: myuserF00barbaz`
- User/group topology for `foo`, including intentionally split membership/admin data across:
  - `/etc/group` only
  - `/etc/gshadow` only
  - both files
- Edge-case group entries (e.g., admin-only vs admin+member) suggest this config is reused across log/account tool tests, not only strict argument parsing.

**Dependencies**
- Consumed indirectly by shared test helpers (`change_config` / `save_config` / `restore_config`) sourced in test scripts.
- Depends on shadow test harness conventions for building temporary passwd/group/gshadow state.

**Integration Role**
- Provides deterministic identity/group context before invoking `faillog`.
- Even though this specific test checks CLI argument handling, consistent fixture setup keeps behavior reproducible across suite runs.

**Risks**
- If harness parsing of this config format changes, fixture semantics may silently drift.
- Password hints in plaintext comments are test-only but still sensitive if copied outside isolated environments.

**Study Notes**
- This file is descriptive, not executable.
- The unusual split between `/etc/group` and `/etc/gshadow` is likely deliberate for regression coverage of NSS/shadow edge cases across neighboring tests.

---

### FILE: `sources/base-system/shadow/tests/log/faillog/16_faillog_extra_arg/faillog.test`

**Purpose**
- Verifies `faillog` rejects an unexpected positional argument (`faillog foo`), returning exit code `1` and emitting the expected usage text.

**Important Symbols / Configuration**
- `set -e`: fail fast on unexpected command failures.
- `log_start`, `log_status`: standardized test logging.
- `save_config`, `change_config`, `restore_config`: environment snapshot/mutation lifecycle.
- `trap '... restore_config' 0`: guarantees cleanup on any exit path.
- Core assertions:
  - command must fail (`&& exit 1` if it unexpectedly succeeds),
  - captured `status` must equal `"1"`,
  - stderr must match golden file via `diff -au data/usage.out tmp/usage.out`.

**Dependencies**
- Shell includes:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Runtime binary: `faillog` from shadow utilities under test.
- Test artifacts:
  - output sink `tmp/usage.out`
  - expected output `data/usage.out`
- Standard tools: `diff`, `cat`, POSIX shell builtins.

**Integration Role**
- Negative CLI contract test in shadow’s `tests/log/faillog` suite.
- Guards parser behavior and user-facing usage messaging for invalid invocation forms.

**Risks**
- Usage-text assertion is brittle: minor wording/format changes in `faillog` help output will fail test even if behavior is acceptable.
- Hard-coded expected status `1` may break if upstream normalizes error codes differently across platforms/build options.
- Relies on stable stderr ordering/content.

**Study Notes**
- Pattern `cmd && exit 1 || { status=$?; }` is intentional to assert failure while preserving actual nonzero status.
- Cleanup discipline is strong: trap + explicit restore + trap reset at end avoids fixture leakage into subsequent tests.

