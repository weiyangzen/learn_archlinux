# Research: sources/base-system/shadow/tests/log/faillog/30_faillog-r/faillog.test

Source group: `group-006409-42b4debc0bd6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/log/faillog/30_faillog-r/config.txt`

**Purpose**
- Declares a precondition for the test fixture: user `foo` must exist with UID `1000`.

**Important symbols / configuration**
- `user foo exists, UID 1000`: likely consumed by the shared test harness to verify/setup account state before execution.

**Dependencies**
- Depends on harness logic that parses `config.txt` entries (not shown here).

**Integration role**
- Anchors deterministic test behavior for `login.exp foo` and expected faillog output ordering/content.

**Risks**
- Hard-coded UID (`1000`) can break on systems where `foo` exists with a different UID or where UID allocation differs.
- No visible constraints for `bar`/`baz` here, despite being used by the test script.

**Study notes**
- Check how `../../../common/config.sh` interprets this file and whether additional implicit user fixtures are created elsewhere.

---

## FILE: `sources/base-system/shadow/tests/log/faillog/30_faillog-r/faillog.test`

**Purpose**
- End-to-end shell test validating `faillog -r` behavior and subsequent `faillog` report output.

**Important symbols / configuration**
- `set -e`: aborts on first failing command.
- Harness imports:
  - `. ../../../common/config.sh`
  - `. ../../../common/log.sh`
- Lifecycle calls:
  - `save_config`, `change_config`, `restore_config`
  - `log_start`, `log_status`
- Trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0` for cleanup on any exit until success path clears it.
- Core commands:
  - Truncate log: `> /var/log/faillog`
  - Generate failed logins: `./login.exp foo|bar|baz`
  - Reset records: `faillog -r` (comment says “reset baz”, but call has no user selector)
  - Capture/report check: `faillog > tmp/faillog.out`
  - Compare fixed-width user list: `cut -c-28 ... | diff -au data/faillog.list ...`

**Dependencies**
- External binaries: `faillog`, `cut`, `diff`, shell utilities.
- Expect script: `login.exp`.
- Test data: `data/faillog.list`.
- Writable `/var/log/faillog` and likely privileged execution context.

**Integration role**
- Verifies system-level auth logging pipeline from failed `login` attempts to faillog storage/reporting.
- Acts as regression coverage for `faillog -r` semantics and report formatting (at least first 28 columns).

**Risks**
- `faillog -r` without target may reset more than “baz”; comment/intent mismatch.
- Test is format-sensitive (`cut -c-28`), brittle across output format changes/locales.
- Leaves `/var/log/faillog` intentionally unrestored, which can leak state across tests if isolation is weak.
- Requires root-like permissions; may fail in containerized/restricted CI.

**Study notes**
- Confirm exact `faillog -r` semantics in this shadow version.
- Inspect `data/faillog.list` to understand expected inclusion/exclusion after reset.
- Verify whether `change_config` redirects auth/log paths to fixture space or uses host files directly.

---

## FILE: `sources/base-system/shadow/tests/log/faillog/30_faillog-r/login.exp`

**Purpose**
- Drives an interactive `login` session and intentionally submits a bad password to create faillog entries.

**Important symbols / configuration**
- User selection:
  - CLI arg if provided; defaults to `foo`.
- Timeouts:
  - `set timeout 2` then `set timeout 5` (second value supersedes first).
- Failure handler:
  - `expect_after default {puts stderr "\nFAIL"; exit 1}` (set twice).
- Interaction flow:
  - `spawn /bin/bash`
  - `send "login $user\r"`
  - expect `Password: `, send `badpass`
  - expect `login: ` prompt again, then `exit`.

**Dependencies**
- `expect` runtime.
- `/bin/bash` and `login` command availability.
- Prompt assumptions (`# ` shell prompt, exact `Password:` and `login:` strings).

**Integration role**
- Reusable helper invoked by `faillog.test` to generate controlled failed authentication events per username.

**Risks**
- Prompt matching is environment-sensitive (root prompt `# `, localization, PAM/login message differences).
- Duplicate timeout/`expect_after` setup suggests minor script hygiene issue.
- Very short timeout can cause flaky failures on slow CI.

**Study notes**
- If portability issues appear, make prompt matching less strict and avoid relying on root prompt.
- Consider parameterizing expected strings for locale-independent testing.

