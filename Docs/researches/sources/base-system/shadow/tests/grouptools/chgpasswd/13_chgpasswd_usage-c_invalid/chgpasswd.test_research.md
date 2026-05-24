# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/13_chgpasswd_usage-c_invalid/chgpasswd.test

Source group: `group-005691-8227a2c71489`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/13_chgpasswd_usage-c_invalid/chgpasswd.test`

**Purpose**
- Negative test for `chgpasswd` argument validation: verifies invalid crypt method input (`--crypt-method SHA513`) triggers usage output, exits with status `2`, and does not mutate account/group databases.

**Important symbols / configuration**
- `set -e`: fail-fast on unexpected command errors.
- Harness imports: `../../../common/config.sh`, `../../../common/log.sh`.
- Lifecycle helpers: `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`.
- Trap: `trap 'log_status "$0" "FAILURE"; restore_config' 0` ensures cleanup + failure logging on early exit.
- Core assertion path:
  - `echo 'nobody:test' | chgpasswd --crypt-method SHA513 2>tmp/usage.out && exit 1 || status=$?`
  - Expected `status == 2`.
  - `diff -au data/usage.out tmp/usage.out` checks exact stderr usage text.
- Integrity checks via `../../../common/compare_file.pl` for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

**Dependencies**
- Runtime tools: `chgpasswd`, `diff`, `cat`, shell utilities.
- Test harness scripts under `tests/common/`.
- Golden file: `data/usage.out` (not shown here).
- Writable `tmp/` working directory.

**Integration role**
- Part of shadow’s grouptools regression suite.
- Guards CLI contract for invalid crypt-method handling and protects against unintended file side effects.

**Risks / fragility**
- Exact usage-text diff is brittle across localization/help-text changes.
- Name/log text mentions “-c argument” while invocation uses long option; potential historical naming mismatch.
- Test assumes exit code `2` is stable API behavior.

**Study notes**
- Good pattern for destructive-tool testing: assert both error semantics and zero state change.
- Useful example of capturing expected failure under `set -e` without aborting the script.

---

## FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/13_chgpasswd_usage-c_invalid/config.txt`

**Purpose**
- Human-readable fixture description documenting user/group layout assumptions for this test case.

**Important symbols / configuration**
- Notes include:
  - No testsuite password.
  - Example root/myuser passwords (commented metadata).
  - User `foo` membership/admin scenarios across `/etc/group` and `/etc/gshadow`, including intentionally split definitions.

**Dependencies**
- Indirectly tied to fixture generation in common test setup (`change_config` etc.); this file itself is descriptive, not executable.

**Integration role**
- Provides context for expected baseline account/group state used by the test environment and post-test file comparisons.

**Risks / fragility**
- Drift risk if actual fixture-building scripts change but this text is not updated.
- Because it is prose, ambiguity can creep in (not machine-validated).

**Study notes**
- Treat as fixture documentation, not source of truth; authoritative state is the generated `config/etc/*` files and comparison outputs.

