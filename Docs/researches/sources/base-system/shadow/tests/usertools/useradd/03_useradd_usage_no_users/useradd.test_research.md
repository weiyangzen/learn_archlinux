# Research: sources/base-system/shadow/tests/usertools/useradd/03_useradd_usage_no_users/useradd.test

Source group: `group-007705-15c218050a99`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config.txt` (test fixture description)

**Purpose**
- Documents the synthetic account/group state used by this `useradd` test scenario (`03_useradd_usage_no_users`).

**Important symbols/configuration**
- Password comments:
  - `root password: rootF00barbaz`
  - `myuser password: myuserF00barbaz`
  - `no testsuite password` indicates no generic suite password fallback.
- Group membership/admin matrix for user `foo`, including intentionally split entries:
  - Only in `/etc/group`: `users`
  - Only in `/etc/gshadow`: `tty`
  - Normal/member/admin combinations: `floppy`, `disk` (admin), `fax` (admin+member), `cdrom` (admin+member, only in `/etc/gshadow`)

**Dependencies**
- Consumed by test harness/config-generation logic (not shown here) that materializes `config/etc/{passwd,group,shadow,gshadow}` fixtures.

**Integration role**
- Provides edge-case group/gshadow topology to ensure tests run against nontrivial account metadata, even when the tested command path is expected to fail early.

**Risks**
- Fixture drift risk: if generated `config/etc/*` no longer matches these notes, diagnostics become misleading.
- Split group/gshadow entries may hide assumptions in tooling that expects strict parity.

**Study notes**
- This file is descriptive, not executable; treat it as intent documentation for fixture state validation when debugging failures in this directory.

---

### `useradd.test` (negative-path CLI behavior test)

**Purpose**
- Verifies `useradd` behavior when invoked incorrectly (`useradd -f 12` without username):
  - exits with status `2`
  - emits expected usage text
  - does **not** mutate account databases.

**Important symbols/configuration**
- `set -e`: aborts on unexpected command failure.
- Harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - failure trap: `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Assertions:
  - capture stderr to `tmp/usage.out`
  - require `status == 2`
  - `diff -au data/usage.out tmp/usage.out`
  - file integrity checks via `../../../common/compare_file.pl` for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

**Dependencies**
- External binaries/scripts: `useradd`, `diff`, `cat`, Perl script `compare_file.pl`.
- Test data paths: `data/usage.out`, `config/etc/*`, writable `tmp/`.

**Integration role**
- Part of `shadow` usertools regression coverage; specifically enforces CLI contract and no-side-effects guarantees for malformed invocation.

**Risks**
- Usage-message diff is brittle across localization/build-option/version changes.
- Hard-coded expected exit code (`2`) assumes stable upstream CLI semantics.
- Test writes/reads live `/etc/*` within a controlled harness; misconfigured isolation could be dangerous outside test environment.

**Study notes**
- Core invariant is twofold: user-facing error contract + filesystem/account DB immutability.
- If this test fails, first distinguish “output-format drift” (`diff`) from “state mutation” (`compare_file.pl`) to triage severity quickly.

