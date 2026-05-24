# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/07_chgpasswd_usage_bad_option/chgpasswd.test

Source group: `group-005675-0c7ecabddfec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/07_chgpasswd_usage_bad_option/chgpasswd.test`

**Purpose**
- Regression test for `chgpasswd` CLI error handling: verifies behavior when passed an unrecognized option (`--foo`).
- Confirms correct failure status, exact usage output, and no mutation of account databases.

**Important symbols / configuration**
- `set -e`: aborts on unexpected command failures.
- `log_start`, `log_status`: test harness logging from `../../../common/log.sh`.
- `save_config` / `restore_config` / `change_config`: environment snapshot + sandbox setup from `../../../common/config.sh`.
- `trap '... restore_config' 0`: ensures cleanup on any exit path.
- Captures stderr to `tmp/usage.out`; expects exit code `2`.
- Compares usage output with golden file `data/usage.out` via `diff -au`.
- Verifies `/etc/{passwd,group,shadow,gshadow}` unchanged using `../../../common/compare_file.pl` against `config/etc/*`.

**Dependencies**
- Shell test harness scripts: `common/config.sh`, `common/log.sh`.
- Perl comparator: `common/compare_file.pl`.
- Fixture files under `config/etc/` and expected output file `data/usage.out`.
- `chgpasswd` binary in PATH.

**Integration role**
- Part of Shadow suite `tests/grouptools/chgpasswd`, specifically negative-option/usage coverage.
- Guards CLI contract (status + usage text) and side-effect safety for invalid invocation paths.

**Risks / brittleness**
- Exact-output diff can be fragile across localization, formatting tweaks, or minor upstream message wording changes.
- Assumes `chgpasswd` returns `2` for bad option; implementation changes may break test semantics.
- Writes/reads real `/etc/*` during test flow (mitigated by harness backup/restore); failures in harness cleanup could be high impact.

**Study notes**
- This test is explicitly about parser/usage behavior, not password update logic.
- The strongest invariant here is “invalid option must not alter account files.”

---

### FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/07_chgpasswd_usage_bad_option/config.txt`

**Purpose**
- Human-readable fixture description for account/group topology used by this test directory.

**Important symbols / configuration**
- Notes include:
  - “no testsuite password”
  - Known sample credentials for `root` and `myuser`
  - User/group edge cases for `foo` (membership/admin splits, and intentional inconsistencies between `/etc/group` and `/etc/gshadow` for some groups).

**Dependencies**
- Consumed indirectly by test fixture generation/setup tooling (not shown in provided snippet).
- Corresponds to `config/etc/*` files validated in `chgpasswd.test`.

**Integration role**
- Documents the baseline identity database state to make test outcomes interpretable and reproducible.
- Supports broader `chgpasswd` tests that may rely on nuanced group/admin mappings.

**Risks / brittleness**
- If comments drift from actual generated `config/etc/*`, maintainers may misread test intent.
- Presence of plaintext sample passwords in comments may be acceptable for fixtures but should stay confined to test data.

**Study notes**
- The mixed `/etc/group` vs `/etc/gshadow` membership/admin cases suggest the suite intentionally exercises synchronization/consistency edge conditions, even though this specific bad-option test mainly checks for no side effects.

