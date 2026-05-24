# Research: sources/base-system/shadow/tests/cktools/grpck/29_grpck_sort_readonly/config.txt

Source group: `group-004917-568d60f7bee9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/cktools/grpck/29_grpck_sort_readonly/config.txt`

**Purpose**
- Human-readable fixture notes for test case `29_grpck_sort_readonly`.
- Documents intended user/group/gshadow inconsistencies used to exercise `grpck` behavior.

**Important symbols/configuration**
- States two test users/password hints (`root`, `myuser`) and membership/admin relationships for `foo`.
- Explicitly marks mismatches that exist only in one database (`/etc/group` vs `/etc/gshadow`), plus mixed member/admin cases.

**Dependencies**
- Indirect dependency on test harness that materializes these relationships into `config/etc/{group,gshadow,passwd,shadow}`.
- Read by humans/maintainers; not executed.

**Integration role**
- Acts as scenario documentation for the paired `grpck.test`; helps explain why `grpck` should report usage/failure in this mode and why files must remain unchanged.

**Risks**
- Drift risk: comments can become stale if actual fixture files change.
- Password hints in comments are test-only but still sensitive-looking; can confuse audits if not clearly scoped to tests.

**Study notes**
- Focus on the cross-file mismatch patterns (`only in /etc/group`, `only in /etc/gshadow`) since they are central to `grpck` validation logic.


## `sources/base-system/shadow/tests/cktools/grpck/29_grpck_sort_readonly/grpck.test`

**Purpose**
- Verifies `grpck` behavior when both read-only (`-r`) and sort (`-s`) are requested.
- Confirms command fails with expected status/output and does not modify account databases.

**Important symbols/configuration**
- `set -e`: fail fast on unexpected command failures.
- `trap '... restore_config' 0`: ensures config restoration on exit; logs failure unless cleared.
- Sourced helpers: `../../../common/config.sh`, `../../../common/log.sh`.
- Core assertion flow:
  1. Run `grpck -r -s`, expect non-zero.
  2. Assert exit code is `1`.
  3. Diff stderr against golden file `data/usage.out`.
  4. Compare live `/etc/{passwd,group,shadow,gshadow}` with fixture copies using `compare_file.pl`.

**Dependencies**
- External binaries/scripts: `grpck`, `diff`, `cat`, Perl compare script.
- Test harness functions: `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`.
- Fixture files under `config/etc/*` and expected output `data/usage.out`.

**Integration role**
- Negative-path regression test in Shadow’s cktools suite ensuring mutually constrained options produce stable diagnostics and no side effects on system account files.

**Risks**
- Brittle to exact stderr text/format (`diff` against `usage.out`), especially across version or locale changes.
- Assumes ability to read system account files and that harness safely redirects to test-managed copies.
- `trap` on exit code `0` is shell-dependent but standard in POSIX `sh`; portability still worth verifying.

**Study notes**
- Key behavior under test is “report failure + immutable state”; exit code and file immutability checks are equally important.
- If failures occur, inspect `tmp/usage.out` and harness `change_config` implementation first.

