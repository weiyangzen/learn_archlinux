# Research: sources/base-system/shadow/tests/usertools/useradd/34_useradd_default_GROUP_GID/useradd.test

Source group: `group-007829-8ce143660786`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt` (scenario fixture)

**Purpose**
Defines the pre-test account/group state assumptions for the `useradd` testcase that validates default `GROUP`/GID behavior when creating a user without a private user group (`-N`).

**Important symbols / configuration**
- Commented credentials indicate test-lab accounts exist (`root`, `myuser`) but are not actively used in this script.
- Core fixture lines describe `foo` appearing across group databases with intentional asymmetry:
  - In `users` only via `/etc/group`
  - In `tty` only via `/etc/gshadow`
  - In `floppy` (normal membership)
  - Admin of `disk`
  - Admin+member of `fax`
  - Admin+member of `cdrom` only in `/etc/gshadow`
- This implies the test exercises reconciliation/expected output across both `/etc/group` and `/etc/gshadow`, including edge conditions where membership/admin entries are split.

**Dependencies**
- Consumed by the surrounding shadow test harness (likely via `change_config` / fixture installation from common scripts).
- Depends on NSS/group semantics of shadow-utils test environment.

**Integration role**
Acts as declarative input for expected group metadata before/after `useradd -N foo`, complementing expected files under `config/etc/*` and `data/*`.

**Risks**
- Human-readable prose format is fragile if parsers are strict.
- Asymmetric `/etc/group` vs `/etc/gshadow` entries can be distro/tool-version sensitive.
- Credential comments could become stale/misleading if environment changes.

**Study notes**
- Track how this fixture is transformed into `config/etc/group` and `config/etc/gshadow`.
- Confirm whether “admin” maps to gshadow administrators field and whether useradd should preserve it untouched.

---

## `useradd.test` (executable testcase)

**Purpose**
Automates verification that `useradd` honors configured default `GROUP` when invoked with `-N` (no usergroup creation), and does not unexpectedly alter group/shadow state.

**Important symbols / flow**
- `set -e`: fail-fast on command errors.
- Sources shared harness utilities:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle:
  1. `save_config`
  2. `trap '... restore_config' 0` for cleanup-on-exit/failure logging
  3. `change_config` to install testcase fixture
  4. `useradd -N foo`
  5. Compare actual files to expected fixtures via `compare_file.pl`:
     - `data/passwd` vs `/etc/passwd`
     - `config/etc/group` vs `/etc/group`
     - `data/shadow` vs `/etc/shadow`
     - `config/etc/gshadow` vs `/etc/gshadow`
  6. Log success, restore config, clear trap.

**Dependencies**
- Shadow test harness (`config.sh`, `log.sh`, `compare_file.pl`).
- System commands/files: `useradd`, `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- Requires privileged or isolated test environment that permits modifying system account DB files.

**Integration role**
This is a regression/behavior test in `shadow/tests/usertools/useradd`, validating account creation semantics against fixture snapshots as part of repository-wide user management correctness.

**Risks**
- Operates on real `/etc/*` paths; unsafe outside controlled sandbox/chroot/container.
- `set -e` can mask intermediate diagnostics unless logs are sufficient.
- Behavior may vary with build/runtime defaults, PAM/NSS configuration, or shadow-utils version differences.

**Study notes**
- Inspect `change_config` implementation to see exactly how defaults (especially `GROUP`) are injected.
- Review neighboring `useradd` tests to map coverage boundaries (`-N`, default group selection, gshadow admin preservation).
- Verify whether trap-on-`EXIT` (`0`) plus explicit `restore_config` can cause double-restore side effects in harness implementation.

