# Research: sources/base-system/shadow/tests/failures/useradd/08_useradd_rename_gshadow_failure/data/useradd.err

Source group: `group-005493-7caa66762d5f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/useradd/08_useradd_rename_gshadow_failure/data/group`
- **Purpose:** Fixture for `/etc/group` state used in a `useradd` failure-path test.
- **Important symbols/config:** Standard system groups plus `foo:x:1000:`; this aligns with user `foo` in `passwd`/`shadow`.
- **Dependencies:** Must stay coherent with `passwd` (`foo` primary GID 1000) and any `gshadow` handling logic in `useradd`.
- **Integration role:** Baseline group database before `useradd` attempts updates and final file replacement.
- **Risks:** If `foo` group/GID mapping drifts from `passwd`, the test may fail for the wrong reason (consistency error instead of rename failure path).
- **Study notes:** This file is static data; key validation point is identity mapping consistency, not permissions or membership lists.

### `sources/base-system/shadow/tests/failures/useradd/08_useradd_rename_gshadow_failure/data/passwd`
- **Purpose:** Fixture for `/etc/passwd` entries in the same failure scenario.
- **Important symbols/config:** `foo:x:1000:1000::/tmp/foo:/bin/foobar` provides non-system user tied to group 1000.
- **Dependencies:** Coupled with `group` (`foo` group exists) and `shadow` (`foo` password-aging entry exists).
- **Integration role:** Supplies user/account baseline so `useradd` operations run against realistic existing account databases.
- **Risks:** Non-standard shell (`/bin/foobar`) could be irrelevant noise unless test explicitly checks shell validity; keep focus on write/rename failure.
- **Study notes:** UID/GID coherence across files is the critical invariant here.

### `sources/base-system/shadow/tests/failures/useradd/08_useradd_rename_gshadow_failure/data/shadow`
- **Purpose:** Fixture for `/etc/shadow` content aligned to passwd users.
- **Important symbols/config:** `foo:!:@TODAY@:0:99999:7:12:13849:` includes template token `@TODAY@` (likely substituted by harness) and locked password marker `!`.
- **Dependencies:** Must contain entries for passwd users (notably `foo`) and date/token substitution support from test runner.
- **Integration role:** Ensures shadow-side state is valid so the test isolates `gshadow` write/rename failure behavior.
- **Risks:** If `@TODAY@` is not replaced, parsing/semantic checks may fail early and mask the intended failure condition.
- **Study notes:** This file indicates the test suite supports dynamic fixture rendering, not purely static bytes.

### `sources/base-system/shadow/tests/failures/useradd/08_useradd_rename_gshadow_failure/data/useradd.err`
- **Purpose:** Expected stderr evidence for the failure case.
- **Important symbols/config:**  
  - `rename FAILURE /etc/gshadow+ /etc/gshadow`  
  - `useradd: failure while writing changes to /etc/gshadow`
- **Dependencies:** Depends on `useradd` atomic-update behavior using temp file `/etc/gshadow+` then `rename(2)` to `/etc/gshadow`.
- **Integration role:** Oracle file for assertion that failure propagates with correct error messaging and target path.
- **Risks:** Message text is brittle to upstream wording/path changes; can cause false negatives if behavior is correct but strings differ.
- **Study notes:** Confirms the scenario targets commit/finalization failure (rename step), not initial parse or content-generation failure.

