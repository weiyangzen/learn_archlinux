# Research: sources/base-system/shadow/tests/grouptools/gpasswd/65_gpasswd_usage_no_groups/gpasswd.test

Source group: `group-005990-ca5f10647d8a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/gpasswd/65_gpasswd_usage_no_groups/config.txt`

**Purpose**
- Defines the synthetic account/group state used by this negative test case, where `gpasswd` is invoked without a required group argument.

**Important symbols / configuration**
- Comments document test credentials (`root`, `myuser`) for the harness environment.
- Membership/admin matrix for `foo` is intentionally split across `/etc/group` and `/etc/gshadow`:
  - `users` only in `/etc/group`
  - `tty` only in `/etc/gshadow`
  - mixed admin/member roles in `disk`, `fax`, `cdrom`
- This heterogeneity ensures the fixture is nontrivial and catches accidental file writes to either group database.

**Dependencies**
- Consumed indirectly by shared test setup helpers (`change_config`, `save_config`, `restore_config`) that materialize `config/etc/*` into system files for the test run.

**Integration role**
- Acts as baseline state for integrity checks after the command failure path; expected to remain unchanged across `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

**Risks**
- If fixture generation logic from this text changes, false positives/negatives may appear (test may pass while touching unintended files).
- Sensitive-looking password comments could be misread as real secrets; they are test-only fixtures.

**Study notes**
- Key design intent is not business semantics of groups, but mutation detection across both `group` and `gshadow` when CLI usage is wrong.

---

### `sources/base-system/shadow/tests/grouptools/gpasswd/65_gpasswd_usage_no_groups/gpasswd.test`

**Purpose**
- Verifies `gpasswd` behavior when called with an option (`-a root`) but without required `group` operand:
  1. command fails,
  2. exit status is `2`,
  3. usage text matches golden output,
  4. no account database files are modified.

**Important symbols / configuration**
- `set -e`: fail fast for unexpected command errors.
- `trap '... restore_config' 0`: guarantees cleanup and failure logging on any premature exit.
- `gpasswd -a root 2>tmp/usage.out && exit 1 || { status=$?; }`:
  - enforces that success is invalid for this scenario,
  - captures failing status for explicit assertion.
- `diff -au data/usage.out tmp/usage.out`: strict output contract check.
- `compare_file.pl` checks each auth file against fixture copies.

**Dependencies**
- Shared harness scripts:
  - `../../../common/config.sh` (`save_config`, `change_config`, `restore_config`)
  - `../../../common/log.sh` (`log_start`, `log_status`)
- `../../../common/compare_file.pl` for file-content verification.
- External binary under test: `gpasswd`.

**Integration role**
- Negative CLI-usage regression test in Shadow’s `grouptools/gpasswd` suite.
- Guards interface stability (status code + usage output) and side-effect safety for invalid invocation paths.

**Risks**
- Exit-code expectation (`2`) is implementation-specific; upstream behavior changes could break test without functional regression.
- Usage-message diff is brittle to formatting/localization changes.
- Writes to `tmp/usage.out` assumes writable temp path and consistent stderr behavior.

**Study notes**
- This is a strong “no-op on error” contract test: it validates not only failure, but immutability of all critical account DB files.
- Pattern worth reusing for other CLI tools: assert failure mode + assert zero persistent side effects.

