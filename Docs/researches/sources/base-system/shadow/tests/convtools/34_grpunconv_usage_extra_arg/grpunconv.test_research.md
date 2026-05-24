# Research: sources/base-system/shadow/tests/convtools/34_grpunconv_usage_extra_arg/grpunconv.test

Source group: `group-005126-8ff1dd74726e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/convtools/34_grpunconv_usage_extra_arg/config.txt`

**Purpose**
- Defines account/group fixture notes for this test case, focused on mixed `/etc/group` and `/etc/gshadow` membership/admin edge conditions.

**Important symbols / configuration**
- Commented credentials indicate expected test environment users/passwords:
  - `root` password note
  - `myuser` password note
- `foo` group relationships are intentionally asymmetric:
  - In `users` only via `/etc/group`
  - In `tty` only via `/etc/gshadow`
  - In `floppy` (normal membership)
  - Admin of `disk`
  - Admin+member of `fax`
  - Admin+member of `cdrom` only in `/etc/gshadow`

**Dependencies**
- Consumed indirectly by shared test setup (`change_config`/fixture population) from the common test harness.
- Depends on shadow test layout conventions for generating `config/etc/*` files.

**Integration role**
- Provides the input state for `grpunconv` usage/error-path validation, ensuring even with nontrivial group metadata, the command must not mutate account files when invoked incorrectly.

**Risks**
- If fixture-generation behavior changes, these notes may drift from actual generated `config/etc/*` content.
- Asymmetry between `/etc/group` and `/etc/gshadow` is sensitive; accidental normalization in setup could reduce coverage.

**Study notes**
- This fixture is less about successful conversion and more about “no side effects on bad CLI usage.”
- The mixed admin/member declarations suggest regression protection for group-admin semantics.

---

### FILE: `sources/base-system/shadow/tests/convtools/34_grpunconv_usage_extra_arg/grpunconv.test`

**Purpose**
- Verifies `grpunconv` behavior when called with an extra argument (`grpunconv foo`): must fail with status `2`, print expected usage text, and leave system auth/group files unchanged.

**Important symbols / configuration**
- `set -e`: fail-fast shell behavior.
- `log_start`, `log_status`: standardized harness logging.
- `save_config` / `change_config` / `restore_config`: fixture lifecycle management.
- `trap 'log_status ...; restore_config' 0`: guarantees cleanup and failure log on premature exit.
- Captures stderr to `tmp/usage.out`.
- Status check: `test "$status" = "2"`.
- Golden-output check: `diff -au data/usage.out tmp/usage.out`.
- File integrity checks via `../../common/compare_file.pl` for:
  - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

**Dependencies**
- `../../common/config.sh`
- `../../common/log.sh`
- `../../common/compare_file.pl`
- Expected file `data/usage.out`
- Test temp path `tmp/usage.out`
- Runtime binary `grpunconv`

**Integration role**
- Negative-CLI contract test within shadow convtools suite; asserts argument validation and non-mutation guarantees for critical account databases.

**Risks**
- Usage-message diff is brittle to harmless text/format changes (localization, punctuation, spacing).
- Hardcoded expected exit code (`2`) could fail if upstream tooling changes exit semantics.
- Relies on deterministic stderr output ordering/content.

**Study notes**
- The command pattern `grpunconv foo 2>... && exit 1 || { status=$?; }` intentionally treats success as failure and preserves the expected nonzero code.
- Postcondition checks on all four files are the core safety assertion for this case.

