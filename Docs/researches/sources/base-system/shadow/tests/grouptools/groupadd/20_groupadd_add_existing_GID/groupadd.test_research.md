# Research: sources/base-system/shadow/tests/grouptools/groupadd/20_groupadd_add_existing_GID/groupadd.test

Source group: `group-006086-f19159ac347a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/20_groupadd_add_existing_GID/config.txt`

### Purpose
Defines the fixture state assumptions for this test case (`groupadd` with an already-used GID). It documents user/group relationships expected in the prepared `/etc/*` test files.

### Important symbols / configuration
- Password comments indicate known credentials for test identities (not used directly in this script, but part of shared test fixture conventions).
- User/group mapping notes include intentionally asymmetric states:
  - membership only in `/etc/group`
  - membership/admin only in `/etc/gshadow`
  - admin+member combinations
- These asymmetries likely stress consistency handling across `group` vs `gshadow`.

### Dependencies
- Consumed indirectly by shared test harness (`change_config`/fixture setup) rather than parsed by `groupadd.test` itself.

### Integration role
- Human-readable fixture contract for this test directory.
- Helps explain why “no file changes” checks matter after failed `groupadd`.

### Risks
- Drift risk: comments can become stale if actual `config/etc/{group,gshadow}` fixture files change.
- Security hygiene risk in real repos: plaintext password hints (even test-only) can normalize unsafe patterns.

### Study notes
- Verify whether this text is only documentation or also machine-consumed by shared tooling.
- Cross-check with `config/etc/group` and `config/etc/gshadow` for the exact pre-existing GID targeted by the test (`1000`).

---

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/20_groupadd_add_existing_GID/groupadd.test`

### Purpose
Validates that `groupadd -g 1000 bar` fails when GID `1000` is already in use, with:
- expected exit status `4`
- expected error text
- no mutation of `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`

### Important symbols / configuration
- `set -e`: abort on unexpected command failures.
- `log_start`, `log_status`: test lifecycle logging from shared harness.
- `save_config` / `change_config` / `restore_config`: snapshot, apply fixture, and rollback.
- `trap '...; restore_config' 0`: ensures cleanup on exit/failure.
- Failure capture pattern:
  - `groupadd ... && exit 1 || { status=$?; }`
  - Forces test failure if `groupadd` unexpectedly succeeds.
- Assertions:
  - `test "$status" = "4"`
  - `diff -au data/groupadd.err tmp/groupadd.err`
  - `compare_file.pl` for all four account databases.

### Dependencies
- Shell + coreutils (`diff`, `cat`, `rm`).
- System `groupadd`.
- Shared scripts:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
  - `../../../common/compare_file.pl`
- Fixture files under `config/` and expected stderr under `data/groupadd.err`.

### Integration role
- One negative-path regression test within Shadow’s `grouptools/groupadd` suite.
- Guards semantic contract: duplicate GID should be rejected deterministically and non-destructively.

### Risks
- Exit code portability: assumes `groupadd` duplicate-GID maps to status `4` on all targeted builds.
- Error-message brittleness: exact stderr diff can fail under localization or wording changes.
- Trap usage on signal `0` (EXIT) is portable in practice but still shell-behavior-sensitive in edge environments.
- Test depends on fixture precondition (GID `1000` already present); hidden fixture drift can produce false negatives.

### Study notes
- Confirm if suite standardizes locale (e.g., `LC_ALL=C`) to stabilize stderr comparisons.
- Check neighboring tests for shared status-code conventions and whether `-o` (non-unique GID) is separately covered.
- Review `common/config.sh` to understand how fixture replacement/mounting of `/etc/*` is isolated.

