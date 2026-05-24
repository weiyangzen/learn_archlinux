# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/12_chgpasswd_usage-s_invalid/chgpasswd.test

Source group: `group-005687-90ac9ae92594`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/12_chgpasswd_usage-s_invalid/chgpasswd.test`

**Purpose**
- Negative CLI test for `chgpasswd`: verifies invalid `--sha-rounds` input (`12foo`) with `-c SHA512` is rejected.
- Confirms failure behavior is clean: correct exit code, expected usage text, and no account database mutation.

**Important symbols / configuration**
- `set -e`: aborts on unexpected command failure.
- `log_start`, `log_status`: test lifecycle logging from shared harness.
- `save_config` / `restore_config` / `change_config`: sandbox/fixture management for `/etc/{passwd,group,shadow,gshadow}`.
- `trap '... restore_config' 0`: ensures restoration even on failure.
- Core assertion:
  - `echo 'nobody:test' | chgpasswd --sha-rounds 12foo -c SHA512`
  - expects non-zero and specifically `status=2`.
- Output assertion: `diff -au data/usage.out tmp/usage.out`.
- State integrity assertions: `compare_file.pl` against all four account files.

**Dependencies**
- Shell harness files: `../../../common/config.sh`, `../../../common/log.sh`.
- Utilities: `chgpasswd`, `diff`, `cat`, `test`, Perl script `compare_file.pl`.
- Fixture file: `data/usage.out` (expected stderr text).

**Integration role**
- Part of `shadow` grouptools/chgpasswd regression suite.
- Guards argument validation contract and prevents regressions that could silently accept malformed rounds values.

**Risks**
- Usage-message diff is brittle to formatting/text changes (locale/version-dependent).
- Assumes `chgpasswd` exit code `2` is stable API behavior.
- Writes `tmp/usage.out`; parallel execution may conflict if tmp paths are shared.
- Test validity depends on harness correctly isolating `/etc` state.

**Study notes**
- This is a strong “no side effects on invalid input” test pattern.
- Captures stderr-only behavior and explicitly checks full system-account file invariance.
- Good reference for testing CLI parsing errors in privileged account-management tools.

---

## FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/12_chgpasswd_usage-s_invalid/config.txt`

**Purpose**
- Declares synthetic account/group topology used by this test fixture set.
- Documents intended `/etc/group` vs `/etc/gshadow` asymmetries to exercise edge cases in group metadata handling.

**Important symbols / configuration**
- Comments indicate no testsuite password and known sample passwords for `root`/`myuser`.
- User/group scenarios for `foo`:
  - membership only in `/etc/group` (`users`)
  - membership only in `/etc/gshadow` (`tty`)
  - normal membership (`floppy`)
  - admin-only (`disk`)
  - admin+member (`fax`)
  - admin+member only in `/etc/gshadow` (`cdrom`)

**Dependencies**
- Consumed by shared test harness tooling that materializes fixture `/etc/*` files for each test directory.
- Indirectly tied to `change_config`/`save_config` behavior in test scripts.

**Integration role**
- Provides a reusable, intentionally irregular baseline to detect unintended edits or normalization across passwd/group/shadow/gshadow files.

**Risks**
- If parser semantics for this DSL change, fixture generation may drift silently.
- Password comment values may become stale relative to actual fixture hashes.
- Cross-file inconsistency is intentional; future maintainers may misinterpret as corruption and “fix” it.

**Study notes**
- Treat as declarative fixture metadata, not executable logic.
- The asymmetric group definitions are likely designed to stress reconciliation paths and preserve-file-contents checks in negative tests.

