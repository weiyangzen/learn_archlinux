# Research: sources/base-system/shadow/tests/log/lastlog/15_lastlog_bad_option/lastlog.test

Source group: `group-006562-c5c410efd53a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/log/lastlog/15_lastlog_bad_option/config.txt`

**Purpose**
- Test fixture metadata for the `lastlog` bad-option scenario.
- Documents expected account/group layout and passwords used by the surrounding test harness.

**Important symbols / configuration**
- Comments define known passwords for `root` and `myuser`; testsuite password explicitly absent.
- User/group statements describe intentionally asymmetric group state:
  - `foo` appears in some groups only in `/etc/group`
  - `foo` appears in some groups only in `/etc/gshadow`
  - Includes member/admin combinations (`disk`, `fax`, `cdrom`, etc.)

**Dependencies**
- Consumed indirectly by harness helpers (`save_config`, `change_config`, `restore_config`) from common scripts.
- Relies on system account/group files (`/etc/group`, `/etc/gshadow`) during test setup mutation.

**Integration role**
- Provides deterministic identity/group baseline before invoking `lastlog` with an invalid option.
- Helps ensure environment is reproducible across runs, even though this specific test validates CLI error handling.

**Risks**
- Drift between fixture assumptions and actual harness mutation logic can cause unrelated failures.
- Sensitive plaintext password hints in fixture comments (acceptable for test env, risky if reused elsewhere).

**Study notes**
- Group asymmetry suggests the broader suite validates edge cases in NSS/group parsing consistency.
- For this specific case, user/group complexity is likely incidental setup inherited from shared test config patterns.

---

## `sources/base-system/shadow/tests/log/lastlog/15_lastlog_bad_option/lastlog.test`

**Purpose**
- Verifies `lastlog` behavior on unsupported option `-Z`: must fail with exit code `1` and emit expected usage text.

**Important symbols / configuration**
- `set -e`: abort on unexpected command failures.
- Sources shared helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle calls:
  - `log_start`, `save_config`, `change_config`, `restore_config`, `log_status`
- Failure trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Assertions:
  - `lastlog -Z 2>tmp/usage.out` must fail
  - Captured `$status` must equal `"1"`
  - `diff -au data/usage.out tmp/usage.out` must match golden output

**Dependencies**
- `lastlog` binary in PATH (from shadow tools under test).
- Writable `tmp/` directory and expected file `data/usage.out`.
- Common harness functions and any config files they manipulate.

**Integration role**
- Negative CLI contract test within shadow’s logging/lastlog test tree.
- Guards against regressions in option parsing, exit-status semantics, and usage-message formatting.

**Risks**
- Golden-file comparison is brittle to harmless text/formatting changes (locale, whitespace, punctuation).
- Exit code expectation hardcoded to `1`; upstream semantic changes would fail test even if behavior is still reasonable.
- If trap/cleanup flow is interrupted externally, config restoration risk exists (partially mitigated by trap).

**Study notes**
- Test intentionally captures stderr (`2>tmp/usage.out`) because usage/help on invalid options is error output.
- Uses explicit manual status capture pattern to work with `set -e` during expected-failure command execution.

