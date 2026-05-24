# Research: sources/base-system/shadow/tests/cktools/grpck/30_grpck_3_files/grpck.test

Source group: `group-004921-a43d3d6b1cd5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/cktools/grpck/30_grpck_3_files/config.txt`

**Purpose**
- Human-readable scenario description for the `grpck` test case `30_grpck_3_files`.
- Documents intended user/group relationships, including deliberate inconsistencies between `/etc/group` and `/etc/gshadow`.

**Important symbols / configuration**
- Password comments indicate fixture credentials (`root`, `myuser`) but not used directly in this file.
- Core fixture user is `foo` with mixed membership/admin states:
  - Present only in `/etc/group` for `users`.
  - Present only in `/etc/gshadow` for `tty`.
  - Normal member/admin combinations for `floppy`, `disk`, `fax`.
  - Both admin/member for `cdrom`, but only in `/etc/gshadow`.
- These lines imply test data is crafted to exercise cross-file consistency checks.

**Dependencies**
- Depends on actual fixture files under `config/etc/*` (not shown here) implementing these statements.
- Consumed indirectly by test harness/documentation flow; no executable logic in this file.

**Integration role**
- Acts as a compact spec for the fixture state used by nearby `grpck` tests.
- Helps reviewers map expected behavior of `grpck` against intentionally inconsistent group databases.

**Risks**
- Drift risk: comments can become stale if fixture files change.
- Ambiguity risk: “only in …” semantics rely on reader knowledge of `/etc/group` vs `/etc/gshadow` roles.

**Study notes**
- Treat as scenario intent, not ground truth; verify against `config/etc/group` and `config/etc/gshadow`.
- Useful for understanding why a test may pass even with seemingly “invalid” group metadata.

---

### FILE: `sources/base-system/shadow/tests/cktools/grpck/30_grpck_3_files/grpck.test`

**Purpose**
- Shell test validating `grpck` argument handling: calling `grpck -r foo bar baz` should fail with usage output and exit status `1`.
- Confirms no account database files are modified on bad invocation.

**Important symbols / configuration**
- `set -e`: aborts on unhandled command failures.
- `save_config`, `change_config`, `restore_config`: fixture lifecycle from common test libs.
- `trap 'log_status ... "FAILURE"; restore_config' 0`: ensures cleanup + failure logging on early exit.
- Captures stderr to `tmp/usage.out`; expects failure (`&& exit 1 || { status=$?; }`).
- Verifies:
  - `status == 1`
  - usage text matches `data/usage.out` via `diff -au`
  - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` unchanged via `compare_file.pl`.

**Dependencies**
- Relative includes:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
  - `../../../common/compare_file.pl`
- External command under test: `grpck`.
- Fixture/reference artifacts: `data/usage.out`, `config/etc/*`, writable `tmp/`.

**Integration role**
- Part of shadow’s `cktools/grpck` regression suite.
- Guards CLI contract and non-destructive behavior for invalid argument count.
- Reinforces safety expectation that parser errors must not mutate system account files.

**Risks**
- Usage-message fragility: exact diff can fail on harmless wording/format changes or localization differences.
- Exit-code coupling: strict `1` assumption may break if upstream error-code policy changes.
- Environment sensitivity: test assumes controlled `/etc/*` overlays from harness; misconfigured harness could produce false failures.

**Study notes**
- Pattern worth reusing: assert both stderr contract and file immutability.
- If porting, preserve the explicit “command must fail” structure; under `set -e`, this idiom avoids premature abort.
- Investigate sibling `grpck` tests for broader matrix (interactive fixes, consistency repair paths, read-only checks).

