# Research: sources/base-system/shadow/tests/usertools/useradd/62_useradd-p/useradd.test

Source group: `group-007941-b5ce698ed927`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/62_useradd-p/config.txt`

**Purpose**
- Scenario fixture description for `useradd -p` test case.
- Documents initial account/group assumptions and expected group topology around user `foo`.

**Important symbols / configuration**
- Password comments:
  - testsuite password intentionally absent.
  - root password marker: `rootF00barbaz`.
  - `myuser` password marker: `myuserF00barbaz`.
- Group membership/admin matrix for `foo`:
  - `users` only in `/etc/group`.
  - `tty` only in `/etc/gshadow`.
  - `floppy` normal membership.
  - `disk` admin only.
  - `fax` admin + member.
  - `cdrom` admin + member only in `/etc/gshadow`.

**Dependencies**
- Consumed indirectly by test harness helpers (`change_config`/restore flow in common scripts), not by shell logic in this file itself.
- Relies on shadow test framework conventions for parsing plain-text config descriptors.

**Integration role**
- Defines baseline/edge-state for passwd/group/shadow/gshadow before `useradd` execution.
- Supports validation that password option handling does not corrupt group-related files with asymmetric `/etc/group` vs `/etc/gshadow` entries.

**Risks**
- Human-readable format; correctness depends on parser behavior elsewhere (not shown here).
- Mismatch between comment intent and actual fixture-generation logic could silently invalidate expectations.

**Study notes**
- Useful as a compact map of pathological group states.
- Cross-check with generated `data/*` expected files to confirm how these declarations materialize.

---

### `sources/base-system/shadow/tests/usertools/useradd/62_useradd-p/useradd.test`

**Purpose**
- End-to-end regression test verifying `useradd -p` sets a supplied password and preserves expected account database outputs.

**Important symbols / configuration**
- `set -e`: fail-fast on command errors.
- Harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Logging hooks:
  - `log_start`, `log_status`.
- Environment lifecycle:
  - `save_config`, `change_config`, `restore_config`.
  - `trap '...FAILURE...restore_config' 0` for cleanup-on-exit.
- Core action:
  - `useradd -p fooPass foo`
- Assertions:
  - `compare_file.pl` against expected fixtures:
    - `data/passwd` vs `/etc/passwd`
    - `data/group` vs `/etc/group`
    - `data/shadow` vs `/etc/shadow`
    - `data/gshadow` vs `/etc/gshadow`

**Dependencies**
- External command: `useradd`.
- Perl comparator script: `../../../common/compare_file.pl`.
- Shared test framework shell libraries for config mutation and logging.

**Integration role**
- Part of shadow’s usertools test suite; validates CLI option behavior at file-output level across all four auth/group databases.
- Ensures test environment restoration regardless of pass/fail to keep suite isolation.

**Risks**
- Uses plaintext `-p fooPass`; if `useradd` expects encrypted hashes, behavior may be implementation-specific (test intentionally captures that behavior).
- Full-file comparison is strict; unrelated formatting/order differences can fail test even if semantics are acceptable.
- Trap set to `0` (EXIT) means cleanup runs on all exits; correct but easy to misread as signal-specific handling.

**Study notes**
- Good reference pattern for other useradd option tests: setup, mutate state, execute command, compare all account files, cleanup.
- Investigate companion `data/*` fixtures for exact expected encoding of password field in `/etc/shadow` and passwd entries.

