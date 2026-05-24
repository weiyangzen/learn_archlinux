# Research: sources/base-system/shadow/tests/grouptools/groupadd/25_groupadd_no_gshadow/groupadd.test

Source group: `group-006106-73fdbb8da270`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/25_groupadd_no_gshadow/config.txt`

**Purpose**
- Human-readable test fixture notes for the `groupadd` no-`/etc/gshadow` scenario.

**Important symbols / configuration**
- Documents known credentials and baseline user/group context:
  - `root` password hint
  - `myuser` password hint
  - `user foo, in group users`
- No executable logic; this is metadata for the test environment.

**Dependencies**
- Indirectly depends on the surrounding test harness interpreting/maintaining the described baseline state.

**Integration role**
- Acts as scenario context for `groupadd.test`, helping explain expected file comparisons and preconditions.

**Risks**
- Credential hints in plaintext are sensitive if reused outside isolated test systems.
- Drift risk: comments can become stale if fixture/account setup changes.

**Study notes**
- Treat this as documentation-only; correctness is enforced by `groupadd.test` + fixture files (`config/etc/*`, `data/group`), not by this file itself.

---

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/25_groupadd_no_gshadow/groupadd.test`

**Purpose**
- Verifies `groupadd` succeeds when `/etc/gshadow` is absent and does not recreate it.

**Important symbols / configuration**
- `set -e`: fail fast on command errors.
- `log_start`, `log_status`: structured test logging.
- `save_config` / `restore_config`: snapshot and restore system account files.
- `trap '... restore_config' 0`: cleanup on any exit path.
- `change_config`: applies test fixture state before mutation.
- Core assertions:
  - `rm -f /etc/gshadow`
  - `groupadd foo`
  - Compare `/etc/passwd`, `/etc/group`, `/etc/shadow` to fixtures via `compare_file.pl`
  - `test ! -f /etc/gshadow` ensures file remains absent.

**Dependencies**
- Shell + core utils (`rm`, `test`).
- Shadow tool under test: `groupadd`.
- Test harness scripts:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
  - `../../../common/compare_file.pl`
- Fixture files:
  - `config/etc/passwd`
  - `config/etc/shadow`
  - `data/group`

**Integration role**
- Scenario-specific regression test under `grouptools/groupadd`; validates behavior in degraded auth-file conditions (`/etc/gshadow` missing).

**Risks**
- Writes to real `/etc/*`; requires strict isolation (container/VM/chroot) and privileges.
- `trap ... 0` depends on reliable `restore_config`; harness failure could leave system modified.
- Exact-file comparison is brittle if default account-file formatting/policies differ across environments.

**Study notes**
- This test checks both functional success and side effects on account databases.
- Key semantic expectation: `groupadd` must operate without `gshadow` and must not silently regenerate it in this scenario.

