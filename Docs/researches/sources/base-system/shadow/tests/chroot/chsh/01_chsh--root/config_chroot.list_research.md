# Research: sources/base-system/shadow/tests/chroot/chsh/01_chsh--root/config_chroot.list

Source group: `group-004678-53fef31b17f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/chroot/chsh/01_chsh--root/chsh.test`

**Purpose**
- End-to-end test that verifies `chsh --root <chroot>` changes a target user shell inside the chroot, without mutating host account DB files.
- Specifically exercises changing `root` shell to `/bin/dash` in `tmp/root`.

**Important symbols / configuration**
- `set -e`: fail-fast on any command error.
- Shared harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle/harness functions used: `log_start`, `save_config`, `change_config`, `prepare_chroot`, `clean_chroot`, `restore_config`, `log_status`.
- Failure trap:
  - `trap 'log_status ... FAILURE; clean_chroot; restore_config' 0`
  - Ensures cleanup + restore on any exit path until disabled at end.
- Core test action:
  - `chsh --root $PWD/tmp/root -s /bin/dash root`
- Verification uses `compare_file.pl` against expected snapshots:
  - Host `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` vs `config/etc/*`
  - Chroot files vs expected (`data/passwd` and `config_chroot/etc/*`)

**Dependencies**
- External binary under test: `chsh` (shadow suite).
- Perl helper: `../../../common/compare_file.pl`.
- Prebuilt fixture trees/files under `config`, `config_chroot`, `data`, `tmp/root`.
- Shell availability for `/bin/dash` in chroot (also reflected by `config_chroot.list`).

**Integration role**
- Part of the chroot-focused `chsh` regression set (`tests/chroot/chsh/...`).
- Validates both functional behavior (shell update in chroot passwd) and non-regression on unrelated DB files, across host and chroot boundaries.

**Risks / edge observations**
- Uses absolute host paths (`/etc/*`) for comparison; assumes harness has prepared/restored host-side fixture state safely.
- Cleanup explicitly removes lock/backup files (`.pwd.lock`, `passwd-`, etc.); stale artifacts may still affect runs if flow is interrupted before cleanup.
- Assumes `root` entry and `/bin/dash` are valid in fixture/chroot data.

**Study notes**
- Good reference for shadow test harness conventions: trap-based cleanup, dual host/chroot assertions, and file-level regression checks.
- Notably verifies that `group/shadow/gshadow` remain unchanged in chroot for this operation, while passwd changes as expected.

---

## `sources/base-system/shadow/tests/chroot/chsh/01_chsh--root/config.txt`

**Purpose**
- Human-readable fixture metadata/comments for this test scenario.

**Important symbols / configuration**
- Documents test-password policy note and sample passwords for `root`/`myuser`.
- Describes expected group/admin relationships for user `foo`, including intentionally split membership/admin presence between `/etc/group` and `/etc/gshadow`.

**Dependencies**
- Indirectly tied to generated fixture files consumed by harness (`config/etc/*`, `config_chroot/etc/*`), but this file itself is descriptive text.

**Integration role**
- Serves as scenario documentation for maintainers; helps interpret why certain group/gshadow expectations exist in snapshot comparisons.

**Risks**
- Comments can drift from real fixture content if not maintained alongside generated configs.

**Study notes**
- The “only in /etc/group” vs “only in /etc/gshadow” annotations suggest tests are designed to catch subtle DB consistency/merge handling behavior.

---

## `sources/base-system/shadow/tests/chroot/chsh/01_chsh--root/config_chroot.list`

**Purpose**
- Declares required chroot-side binary/resource list for this test setup.

**Important symbols / configuration**
- Contains one entry: `/bin/dash`.

**Dependencies**
- Used by harness setup (likely `prepare_chroot` path population logic from shared scripts) to ensure `chsh -s /bin/dash` target shell exists in chroot environment.

**Integration role**
- Minimal chroot provisioning contract for this specific case; keeps fixture focused on one shell change target.

**Risks**
- If chroot assembly logic changes or `/bin/dash` is unavailable/relocated, test may fail for environment reasons rather than `chsh` logic.

**Study notes**
- Confirms the test’s shell-change expectation is intentionally pinned to `dash`, not default `/bin/sh`.

