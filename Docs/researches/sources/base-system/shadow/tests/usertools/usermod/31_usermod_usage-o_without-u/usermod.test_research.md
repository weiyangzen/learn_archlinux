# Research: sources/base-system/shadow/tests/usertools/usermod/31_usermod_usage-o_without-u/usermod.test

Source group: `group-008134-d7f1ec11a73d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/usermod/31_usermod_usage-o_without-u/config.txt`

**Purpose**
- Defines the pre-test account/group state used by this `usermod` negative-usage test case.

**Important symbols / configuration**
- Comments document known passwords (`root`, `myuser`) for the test fixture.
- User under test: `foo`.
- Deliberately mixed membership/admin presence across `/etc/group` vs `/etc/gshadow`:
  - `users` only in `/etc/group`
  - `tty` only in `/etc/gshadow`
  - `floppy` normal group membership
  - `disk` group admin
  - `fax` admin + member
  - `cdrom` admin + member only in `/etc/gshadow`

**Dependencies**
- Consumed by harness setup (`change_config`) to materialize `config/etc/*` fixture files.

**Integration role**
- Serves as a sensitive baseline so the test can prove `usermod -o foo` (invalid usage) causes **no account DB changes**.

**Risks**
- Fixture asymmetry between `group` and `gshadow` is intentional but fragile; accidental normalization could weaken no-op validation coverage.
- Password hints in comments are test-only but should remain confined to non-production fixtures.

**Study notes**
- This fixture is designed to catch unintended writes even in edge/inconsistent group metadata layouts.


### `sources/base-system/shadow/tests/usertools/usermod/31_usermod_usage-o_without-u/usermod.test`

**Purpose**
- Verifies `usermod` rejects `-o` when `-u` is not provided, with:
  1. exit status `2`
  2. expected usage text
  3. no mutation of passwd/group/shadow/gshadow files.

**Important symbols / flow**
- `set -e`: fail-fast shell behavior.
- `log_start`, `log_status`: standardized test logging.
- `save_config` / `restore_config`: fixture lifecycle.
- `trap '...FAILURE...restore_config' 0`: ensures cleanup/reporting on any early exit.
- Core assertion command: `usermod -o foo 2>tmp/usage.out && exit 1 || { status=$?; }`
  - Forces failure if command unexpectedly succeeds.
  - Captures failing exit code in `status`.
- `test "$status" = "2"`: required usage-error return code.
- `diff -au data/usage.out tmp/usage.out`: exact stderr usage-message regression check.
- `compare_file.pl ...`: confirms no filesystem-side effects in auth DB files.

**Dependencies**
- Shared test libs: `../../../common/config.sh`, `../../../common/log.sh`.
- Expected output fixture: `data/usage.out`.
- Comparator utility: `../../../common/compare_file.pl`.
- Writable temp path: `tmp/usage.out`.

**Integration role**
- Negative CLI contract test in Shadow’s usermod suite: enforces parser/option semantics and transactional safety on invalid invocation.

**Risks**
- Usage text diff is brittle to wording/format churn (can fail on harmless message edits).
- Hard-coded status `2` assumes stable exit-code convention.
- Trap-on-`0` pattern depends on explicit disarm (`trap '' 0`) at success; missing disarm would misreport.

**Study notes**
- This test is a strong pattern for invalid-option handling: assert error code + stderr + zero state drift.

