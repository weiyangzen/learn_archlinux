# Research: sources/base-system/shadow/tests/usertools/usermod/32_usermod_usage-m_without-d/usermod.test

Source group: `group-008138-1c1f10cb5d1f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/32_usermod_usage-m_without-d/config.txt`

**Purpose**
- Defines the account/group fixture state for this `usermod` test case.
- Documents intentional inconsistencies across `/etc/group` vs `/etc/gshadow` to stress group-handling edge cases.

**Important symbols / configuration**
- Commented credentials indicate expected test identities (`root`, `myuser`) used by broader suite setup.
- Primary fixture subject: `user foo`.
- Group membership/admin matrix:
  - `users`: only in `/etc/group`
  - `tty`: only in `/etc/gshadow`
  - `floppy`: regular member
  - `disk`: admin only
  - `fax`: admin + member
  - `cdrom`: admin + member, only in `/etc/gshadow`

**Dependencies**
- Consumed by suite config tooling (`change_config`/fixture provisioning from common scripts).
- Paired with `config/etc/*` baseline files referenced later by `compare_file.pl`.

**Integration role**
- Provides a non-trivial pre-state so the test can verify `usermod -m` failure is non-mutating even with mixed group metadata.

**Risks**
- Fixture relies on nuanced `/etc/group` and `/etc/gshadow` divergence; if setup scripts normalize these files, test intent can be weakened.
- Commented password metadata may drift from real fixture credentials if not maintained.

**Study notes**
- This file is specification-like documentation of expected identity topology, not executable logic.
- Useful for understanding why full file integrity checks are performed after command failure.

---

### FILE: `sources/base-system/shadow/tests/usertools/usermod/32_usermod_usage-m_without-d/usermod.test`

**Purpose**
- Verifies `usermod` rejects `-m` when `-d` is missing (`usermod -m foo`), returning usage error and leaving account DB files unchanged.

**Important symbols / flow**
- `set -e`: aborts on unexpected command failures.
- Sources:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle:
  - `log_start`
  - `save_config`
  - `trap ... restore_config` on exit/failure
  - `change_config` to install fixture
- Core assertion:
  - Run `usermod -m foo 2>tmp/usage.out`
  - Expect non-zero; capture `status`
  - Require `status == 2`
- Output assertion:
  - `diff -au data/usage.out tmp/usage.out`
- Non-mutation assertions:
  - `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`
- Success path:
  - `log_status ... SUCCESS`, `restore_config`, disable trap.

**Dependencies**
- External binaries/scripts: `usermod`, `diff`, `cat`, `rm`, `compare_file.pl`.
- Common harness behavior from `config.sh`/`log.sh` (not shown here).
- Golden output file: `data/usage.out`.
- Fixture directory: `config/etc/*`.

**Integration role**
- Negative CLI-usage regression test within shadow’s usermod test suite.
- Confirms both interface contract (exit code + message) and transactional safety (no partial writes).

**Risks**
- Brittle against wording/format changes in usage text (`diff` exact match).
- Assumes exit code `2` remains stable across versions/build options.
- Depends on harness correctly restoring privileged system files.

**Study notes**
- Pattern is reusable for argument-validation tests: invalid invocation, exact stderr check, then full DB immutability verification.
- The explicit `trap` + restore sequence suggests this suite runs with potentially destructive privileges and must be fail-safe.

