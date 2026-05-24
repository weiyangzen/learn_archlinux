# Research: sources/base-system/shadow/tests/log/faillog/43_faillog-m-u_user/faillog.test

Source group: `group-006460-d50241b6324c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/log/faillog/43_faillog-m-u_user/config.txt`
- **Purpose:** Declares the required fixture state for this test: user `foo` must exist with UID `1000`.
- **Important symbols/config:** Literal precondition string `user foo exists, UID 1000`.
- **Dependencies:** System account database (`/etc/passwd`/NSS) must provide `foo`.
- **Integration role:** Serves as human/machine-readable setup contract for the test case directory.
- **Risks:** If UID/user mapping differs across environments, test intent can drift or fail indirectly.
- **Study notes:** This file encodes assumptions, not logic; use it to validate testbed provisioning before debugging script behavior.

### `sources/base-system/shadow/tests/log/faillog/43_faillog-m-u_user/faillog.test`
- **Purpose:** End-to-end shell test validating `faillog -m 10 -u foo` behavior and verifying resulting `faillog` report entries.
- **Important symbols/config:**
  - `set -e` for fail-fast execution.
  - Sources `../../../common/config.sh` and `../../../common/log.sh`.
  - `save_config` / `restore_config` and failure trap for cleanup/logging.
  - Recreates `/var/log/faillog` as empty (`> /var/log/faillog`).
  - Generates failed login attempts via `./login.exp foo|bar|baz`.
  - Runs `faillog -m 10 -u foo`.
  - Compares formatted output (`cut -c-28`) against golden file `data/faillog.list`.
- **Dependencies:** `faillog`, `diff`, `cut`, shell utils, `expect` runner script, login stack that records to `/var/log/faillog`, common test harness scripts.
- **Integration role:** Regression test in shadow’s faillog suite; confirms CLI operation and report formatting/contents against expected fixture output.
- **Risks:**
  - Explicitly says `/var/log/faillog` “will not be restored”; can pollute host state.
  - Timing sensitivity (`sleep 2`) and interactive login behavior can be flaky.
  - Output slicing by fixed columns (`cut -c-28`) is format/locale fragile.
  - Log message says “reset baz” while command targets `-u foo` (possible misleading label).
- **Study notes:** Focus on whether test is checking functional semantics or output shape; the `cut` step indicates format-coupled assertions.

### `sources/base-system/shadow/tests/log/faillog/43_faillog-m-u_user/login.exp`
- **Purpose:** Expect script that triggers one failed login attempt for a specified user.
- **Important symbols/config:**
  - Optional argv user (default `foo`).
  - `timeout` set (2 then 5; later value is effective).
  - `expect_after default` failure handlers print `FAIL` and exit `1`.
  - Spawns `/bin/bash`, expects root-like prompt `"# "`.
  - Sends `login <user>`, responds with bad password `badpass`, expects return to `login:` prompt.
- **Dependencies:** `expect` interpreter, `/bin/bash`, `login` program, prompt/output strings matching expectations.
- **Integration role:** Reusable helper used by `faillog.test` to create deterministic failed-authentication records.
- **Risks:**
  - Prompt match `"# "` is environment-specific and brittle.
  - Hardcoded English prompts (`Password:`, `login:`) break under localization or PAM message changes.
  - Duplicate timeout setup suggests minor script hygiene issue.
- **Study notes:** This script validates side effects (failed attempt logging), not authentication correctness; failures here often indicate environment/prompt mismatch rather than faillog logic.

