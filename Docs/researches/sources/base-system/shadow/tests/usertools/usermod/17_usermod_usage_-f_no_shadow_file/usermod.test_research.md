# Research: sources/base-system/shadow/tests/usertools/usermod/17_usermod_usage_-f_no_shadow_file/usermod.test

Source group: `group-008078-9ecb1e59b928`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/usermod/17_usermod_usage_-f_no_shadow_file/config.txt`

**Purpose**
Defines the test fixture state for account/group data used by the `usermod -f` missing-shadow-file scenario.

**Important symbols / configuration**
- Comments document known passwords for `root` and `myuser` and that there is no testsuite password.
- Group membership/admin matrix for `foo` is intentionally asymmetric across files:
  - `users`: only in `/etc/group`
  - `tty`: only in `/etc/gshadow`
  - `floppy`: regular membership
  - `disk`: admin only
  - `fax`: admin + member
  - `cdrom`: admin + member only in `/etc/gshadow`
- This asymmetry is useful for verifying no unintended rewrites of group databases.

**Dependencies**
- Consumed indirectly by test harness setup (`save_config`/`change_config` from common scripts) and later file comparisons in the test script.

**Integration role**
Acts as canonical pre/post baseline data for `/etc/group` and `/etc/gshadow` integrity checks after `usermod` failure.

**Risks**
- If fixture semantics drift from expected parser behavior (especially “only in one file” cases), false failures or missed regressions can occur.
- Password comments may be stale documentation if hashing/credential setup changes elsewhere.

**Study notes**
- This fixture is designed more for *non-modification guarantees* than for password aging logic itself.


## `sources/base-system/shadow/tests/usertools/usermod/17_usermod_usage_-f_no_shadow_file/usermod.test`

**Purpose**
Validates that `usermod -f` fails cleanly when `/etc/shadow` is absent, with correct exit status and usage/error output, and without mutating account/group files.

**Important symbols / configuration**
- `set -e`: hard-fail on unexpected command errors.
- Common harness imports:
  - `../../../common/config.sh` (environment/fixture lifecycle)
  - `../../../common/log.sh` (structured test logging)
- Safety/cleanup:
  - `save_config`, `change_config`, `restore_config`
  - `trap '... restore_config' 0` to restore system-like files on any exit path.
- Core assertions:
  - Delete `/etc/shadow`
  - Run `usermod -f 10 foo`, expect failure (`&& exit 1 || status=$?`)
  - Require `status == 2`
  - `diff -au data/usage.out tmp/usage.out` for exact diagnostics
  - Verify `/etc/passwd`, `/etc/group`, `/etc/gshadow` unchanged
  - Verify `/etc/shadow` still absent

**Dependencies**
- External binary: `usermod`
- Harness scripts and Perl comparator: `../../../common/compare_file.pl`
- Golden output file: `data/usage.out`
- Writable `tmp/` directory for captured stderr.

**Integration role**
Regression test in shadow’s usermod suite for argument/feature gating when required backend file (`/etc/shadow`) is missing; protects CLI behavior and data safety invariants.

**Risks**
- Exact stderr diff is brittle across wording/localization changes.
- Exit code `2` is contract-sensitive; upstream behavior changes can break test even if failure remains valid.
- Relies on filesystem paths and permissions that must mimic test harness expectations.

**Study notes**
- This is a negative-path safety test: emphasis is on deterministic failure + zero side effects.
- The combined file-integrity checks make it a guard against partial writes during early command validation.

