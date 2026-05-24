# Research: sources/base-system/shadow/tests/usertools/userdel/02_userdel_usage_invalid_option/userdel.test

Source group: `group-007981-384103274998`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/userdel/02_userdel_usage_invalid_option/config.txt`

**Purpose**
Defines the pre-test account/group fixture state for a `userdel` negative-usage test, including edge-case group membership/admin combinations for user `foo`.

**Important symbols / configuration**
- Commented credentials note test account passwords (`root`, `myuser`) used by the broader test harness.
- Fixture statements for `user foo`:
- Present only in `/etc/group` for `users`.
- Present only in `/etc/gshadow` for `tty`.
- Member of `floppy`.
- Admin of `disk`.
- Admin+member of `fax`.
- Admin+member of `cdrom` only in `/etc/gshadow`.

**Dependencies**
- Consumed by harness setup (`change_config`) to materialize `config/etc/*` into live `/etc/*`.
- Relies on shadow test framework conventions for parsing fixture text.

**Integration role**
Provides a deliberately nontrivial group/gshadow topology so the test can prove invalid `userdel` invocation does not mutate any account database files.

**Risks**
- Ambiguous “only in …” entries can be misread by new contributors.
- Fixture drift vs expected `config/etc/*` snapshots could create false failures.

**Study notes**
- This file is about state preservation under error paths, not deletion semantics.
- The mixed `/etc/group` vs `/etc/gshadow` presence is intentional to catch accidental write-side effects.

---

## FILE: `sources/base-system/shadow/tests/usertools/userdel/02_userdel_usage_invalid_option/userdel.test`

**Purpose**
Validates that `userdel` called with an invalid option (`--foo`) exits with status `2`, prints the expected usage text, and leaves passwd/group/shadow/gshadow unchanged.

**Important symbols / configuration**
- `set -e`: fail-fast script behavior.
- `log_start`, `log_status`: standardized test logging.
- `save_config` / `change_config` / `restore_config`: harness lifecycle for system file fixtureing.
- `trap '...FAILURE...restore_config' 0`: ensures cleanup and failure reporting on premature exit.
- `status=$?` captured from failed `userdel --foo`.
- `diff -au data/usage.out tmp/usage.out`: exact usage-output assertion.
- `compare_file.pl config/etc/* /etc/*`: postcondition checks for no file mutation.

**Dependencies**
- `../../../common/config.sh`
- `../../../common/log.sh`
- `../../../common/compare_file.pl`
- Expected output file: `data/usage.out`
- Writable `tmp/` directory for captured stderr.

**Integration role**
Acts as a regression guard for CLI argument parsing behavior in shadow’s `userdel` tool, specifically the “invalid option” path and its non-destructive guarantees.

**Risks**
- Full-text `diff` on usage output is brittle across formatting/help-text changes.
- Assumes exit code `2` is stable contract for invalid options.
- Requires sufficient privileges/environment to stage and compare `/etc/*` safely.

**Study notes**
- The test checks stderr (`2>tmp/usage.out`), confirming usage text is emitted as an error path.
- Post-run integrity checks are the core safety assertion: parser failure must not touch account databases.


