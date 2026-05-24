# Research: sources/base-system/shadow/tests/usertools/useradd/42_useradd_default_default_CREATE_MAIL_SPOOL/useradd.test

Source group: `group-007861-bed7ea8feed8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt` — fixture narrative for account/group state
**Purpose**
- Documents the pre-test identity/group fixture used by this test case, especially intentionally inconsistent group metadata across `/etc/group` and `/etc/gshadow`.

**Important symbols / configuration**
- Commented credentials indicate known test passwords for root/myuser (likely for broader harness setup).
- Declares `user foo` with mixed membership/admin relationships:
  - In `users` only via `/etc/group`
  - In `tty` only via `/etc/gshadow`
  - Member of `floppy`
  - Admin of `disk`
  - Admin+member of `fax`
  - Admin+member of `cdrom` only via `/etc/gshadow`

**Dependencies**
- Depends on harness logic that materializes this textual scenario into `config/etc/*` fixture files.

**Integration role**
- Serves as human-readable scenario intent for the corresponding `useradd` test fixture set under `config/etc/{passwd,group,shadow,gshadow}`.

**Risks**
- Cross-file inconsistencies are deliberate but easy to misread as fixture corruption.
- Password comments may normalize insecure patterns if copied outside test context.

**Study notes**
- Useful as a map when diff failures occur in group/gshadow comparisons.
- Verify how this text is transformed (if at all) by fixture generation scripts.

---

## `useradd.test` — regression test for `useradd -D` defaults + no state mutation
**Purpose**
- Verifies `useradd -D` output matches expected defaults and does not mutate account databases during the check.

**Important symbols / configuration**
- `set -e`: fail-fast behavior.
- `. ../../../common/config.sh` and `. ../../../common/log.sh`: shared harness functions.
- `save_config` / `restore_config` / `change_config`: setup/teardown and fixture activation.
- `trap '...FAILURE...restore_config' 0`: ensures cleanup on exit path.
- `useradd -D > tmp/defaults` then `diff -au data/defaults tmp/defaults`: asserts default-report output.
- `compare_file.pl` checks exact equality for:
  - `config/etc/passwd` vs `/etc/passwd`
  - `config/etc/group` vs `/etc/group`
  - `config/etc/shadow` vs `/etc/shadow`
  - `config/etc/gshadow` vs `/etc/gshadow`

**Dependencies**
- Shell environment with `useradd`, `diff`, Perl, and writable `tmp/`.
- Test harness files in `../../../common/`.
- Expected baseline file `data/defaults`.

**Integration role**
- Part of Shadow’s `usertools/useradd` suite; this case protects default-report behavior and confirms read-only semantics for `useradd -D`.

**Risks**
- Title/log string says “SKEL ... set to empty,” but script path references `CREATE_MAIL_SPOOL`; naming mismatch can confuse intent traceability.
- Exact-text diff on `useradd -D` is brittle across distro/patch-level output changes.
- Relies on host-like `/etc/*` replacement/overlay behavior from harness; isolation failures can cause false positives/negatives.

**Study notes**
- If failures occur, first inspect `tmp/defaults` drift vs `data/defaults` for version-specific output changes.
- Confirm `change_config` isolation model before interpreting `/etc/*` diffs as functional regressions.

