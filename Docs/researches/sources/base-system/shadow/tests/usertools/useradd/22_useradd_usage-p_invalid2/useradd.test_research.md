# Research: sources/base-system/shadow/tests/usertools/useradd/22_useradd_usage-p_invalid2/useradd.test

Source group: `group-007781-83b72ae0da97`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/22_useradd_usage-p_invalid2/config.txt`

**Purpose**
- Defines the pre-test account/group fixture state for this `useradd` negative-usage test case.

**Important symbols/configuration**
- Comments document known credentials used by the broader testsuite:
  - root password: `rootF00barbaz`
  - myuser password: `myuserF00barbaz`
- Fixture user/group relationships for `foo` intentionally include edge placements:
  - Membership only in `/etc/group` (`users`)
  - Membership only in `/etc/gshadow` (`tty`)
  - Normal membership (`floppy`)
  - Group admin-only (`disk`)
  - Admin + member (`fax`)
  - Admin + member only in `/etc/gshadow` (`cdrom`)

**Dependencies**
- Consumed by the harness helpers (`save_config` / `change_config` / `restore_config`) sourced in the test script.
- Works with canonical config snapshots under `config/etc/*` used for post-run file comparisons.

**Integration role**
- Provides a nontrivial baseline so the test can verify that a malformed `useradd -p` invocation does **not** mutate account/group databases, even with mixed `/etc/group` vs `/etc/gshadow` state.

**Risks**
- Fixture complexity can obscure failures if someone assumes group and gshadow are always synchronized.
- Password comments are plaintext test credentials; safe for test-only, but should never leak into non-test contexts.

**Study notes**
- This fixture is best read as a “database integrity guardrail” setup for negative CLI parsing tests, not as a normal system state example.

---

## FILE: `sources/base-system/shadow/tests/usertools/useradd/22_useradd_usage-p_invalid2/useradd.test`

**Purpose**
- Validates that `useradd` rejects an invalid `-p` argument containing a newline and returns the expected usage/error behavior without changing system account files.

**Important symbols/configuration**
- `set -e`: fail-fast script behavior.
- Sources shared harness utilities:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - `trap 'log_status ... "FAILURE"; restore_config' 0` for cleanup on any exit path.
- Core test action:
  - `useradd -p 'no\nbody' nobody 2>tmp/usage.out`
  - Captures nonzero exit status in `status`; expects `3`.
- Output verification:
  - `diff -au data/usage.out tmp/usage.out` (exact usage/error text match).
- State integrity verification:
  - `compare_file.pl` checks `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against fixture snapshots.

**Dependencies**
- External command under test: `useradd`.
- Shared test infrastructure: logging/config helpers and `compare_file.pl`.
- Expected output artifact: `data/usage.out`.
- Writable `tmp/` directory for stderr capture.

**Integration role**
- One negative test in the `shadow` usertools `useradd` suite, specifically for invalid password argument formatting (`-p` usage validation).
- Reinforces CLI contract (exit code + usage output) and non-mutation guarantees on failure.

**Risks**
- Strict full-text diff of usage output is brittle across localization, wording tweaks, or version changes.
- Exit code `3` is asserted as a stable contract; upstream behavior shifts would fail this test even if rejection still occurs.
- Depends on harness correctly restoring files; trap handling is robust but still critical to avoid cross-test contamination.

**Study notes**
- The newline in the `-p` value is the key invalid-input trigger.
- Test design combines three checks: error code, message fidelity, and filesystem/account DB immutability.

