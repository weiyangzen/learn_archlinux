# Research: sources/base-system/shadow/tests/grouptools/gpasswd/63_gpasswd_usage_bad_option/gpasswd.test

Source group: `group-005984-ee0d8d979379`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/63_gpasswd_usage_bad_option/config.txt`

**Purpose**
- Defines the synthetic account/group state used by this test case before running `gpasswd`.
- Documents intended group membership/admin combinations, including deliberate `/etc/group` vs `/etc/gshadow` asymmetries.

**Important symbols / configuration**
- Credential comments:
  - root password: `rootF00barbaz`
  - myuser password: `myuserF00barbaz`
- User/group scenario entries:
  - `foo` in `users` only via `/etc/group`
  - `foo` in `tty` only via `/etc/gshadow`
  - `foo` member of `floppy`
  - `foo` admin of `disk`
  - `foo` admin+member of `fax`
  - `foo` admin+member of `cdrom` only in `/etc/gshadow`

**Dependencies**
- Consumed indirectly by common test harness helpers (`save_config`/`change_config`/`restore_config`) from `../../../common/config.sh`.
- Requires fixture materialization into `config/etc/*` and live `/etc/*` during test setup.

**Integration role**
- Acts as the declarative input for environment setup, ensuring the `gpasswd` bad-option test runs against nontrivial group metadata and can verify no file mutation occurs.

**Risks**
- Drift between comments and actual generated fixture files could mask setup issues.
- Asymmetry cases (`only in /etc/group` vs `only in /etc/gshadow`) increase realism but can complicate debugging if harness sync logic changes.

**Study notes**
- This file is descriptive, not executable; behavior depends on how `config.sh` interprets it.
- Useful for understanding expected baseline invariants before and after `gpasswd -Z`.

---

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/63_gpasswd_usage_bad_option/gpasswd.test`

**Purpose**
- Verifies `gpasswd` with an invalid option (`-Z`) returns exit status `2`, prints the expected usage text, and does not alter account/group databases.

**Important symbols / configuration**
- `set -e`: fail-fast shell behavior.
- Harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle calls:
  - `log_start`, `save_config`, `change_config`, `restore_config`, `log_status`
- Cleanup/failure trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Assertion points:
  - Captures stderr to `tmp/usage.out`
  - Expects `status == 2`
  - `diff -au data/usage.out tmp/usage.out`
  - File integrity checks via `../../../common/compare_file.pl` for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`

**Dependencies**
- Runtime binary: `gpasswd`.
- Standard tools: `diff`, `cat`, shell builtins.
- Project helper scripts: `config.sh`, `log.sh`, `compare_file.pl`.
- Golden output fixture: `data/usage.out`.
- Writable temp path: `tmp/usage.out`.

**Integration role**
- Negative CLI-path regression test in shadow’s `grouptools/gpasswd` suite.
- Guards both user-facing contract (usage text + exit code) and side-effect contract (no persistent auth DB modification on bad option).

**Risks**
- Usage text comparison is strict; benign upstream wording/format changes can cause brittle failures.
- Hard-coded exit code `2` assumes stable error-code semantics across builds/platforms.
- Test writes/reads real `/etc/*` within harness-controlled environment; isolation correctness is critical.

**Study notes**
- The `&& exit 1 || { status=$?; }` pattern intentionally fails if `gpasswd -Z` succeeds.
- Final `trap '' 0` disables failure trap after explicit success path and restore.
- Strong example of combining behavioral assertion with filesystem non-regression checks.

