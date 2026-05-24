# Research: sources/base-system/shadow/tests/subids/69_invalid_subuid_file3/config/etc/gshadow

Source group: `group-007251-1bc07bd6b29a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
- **Purpose:** Group database fixture for a `shadow` subids test case; provides baseline group names/GIDs so account parsing does not fail before subid validation logic runs.
- **Important symbols/config:** Standard system groups (`root`, `daemon`, `users`, `nogroup`) plus `crontab` and `Debian-exim`; no member lists populated.
- **Dependencies:** Must stay consistent with `gshadow` (same group names) and with `passwd` primary GIDs.
- **Integration role:** Supports NSS/group lookups when test binaries read `/etc/group` inside this test config tree.
- **Risks:** If group names/GIDs drift from `passwd`/`gshadow`, failures may be misattributed to subid parsing instead of account DB mismatch.
- **Study notes:** Looks like a Debian-style minimal system snapshot used as stable scaffolding, not the failure trigger.

## `config/etc/gshadow`
- **Purpose:** Shadowed group-password companion file for `group`.
- **Important symbols/config:** Mostly `*` locked entries; `crontab` and `Debian-exim` use `x` marker; empty admin/member fields.
- **Dependencies:** One-to-one line correspondence with `group` entries is expected by standard tools.
- **Integration role:** Prevents unrelated warnings/errors from tools that expect `gshadow` to exist and align with `group`.
- **Risks:** Desync with `group` can produce noise/failures unrelated to subuid invalidity.
- **Study notes:** Security semantics are not under test here; this is structural completeness.

## `config/etc/passwd`
- **Purpose:** User account fixture backing the subid test environment.
- **Important symbols/config:** Includes `root` (UID 0), typical service users, `nobody`, and `Debian-exim`; shells mostly non-login (`/bin/sh`, `/bin/false`).
- **Dependencies:** Must align with `shadow` by username; primary GIDs should exist in `group`.
- **Integration role:** Provides valid user namespace for subid ownership resolution (notably `root` exists for `subuid`/`subgid` owner keys).
- **Risks:** Missing/renamed users (especially `root`) would change parser behavior and could mask the intended invalid-subuid-path test.
- **Study notes:** Minimal but sufficient identity DB; no extra regular users, which narrows ambiguity in owner matching.

## `config/etc/shadow`
- **Purpose:** Password-aging/shadow companion for `passwd`.
- **Important symbols/config:** `root` has empty password field; most service users locked (`*`); `Debian-exim` locked with `!`; common aging values (`0:99999:7`).
- **Dependencies:** Must match `passwd` usernames and ordering expectations of account tools.
- **Integration role:** Ensures auth/account stack reads are satisfied when utilities initialize user context before subid checks.
- **Risks:** Inconsistencies with `passwd` could trigger early account-file errors and hide the subuid-specific failure path.
- **Study notes:** Aging/password policy is incidental; file exists mainly to keep the fixture realistic and parse-clean.

## `config/etc/subgid`
- **Purpose:** Subordinate GID mapping fixture.
- **Important symbols/config:** Single mapping `root:100000:599990001` (very large range count).
- **Dependencies:** Owner `root` must exist in `passwd`; parser must accept large numeric ranges without overflow.
- **Integration role:** Provides valid-looking subgid context while the test likely targets subuid invalidity specifically.
- **Risks:** Extremely large count may itself stress limits/overflow handling depending on build/platform, potentially introducing secondary failure causes.
- **Study notes:** Worth checking parser max-range constraints in nearby test logic to confirm whether this is intentional stress data or merely copied fixture.

## `config/etc/subuid`
- **Purpose:** Core input under test for “invalid subuid file” scenario.
- **Important symbols/config:** First line is malformed: `:100000:10000` (missing owner/login before first colon). Second line is valid: `root:200000:10000`.
- **Dependencies:** Subuid parser behavior (reject/skip/fail) and owner resolution against `passwd`.
- **Integration role:** Likely the primary trigger for this test case (`69_invalid_subuid_file3`), exercising handling of malformed records mixed with valid ones.
- **Risks:** Behavior can vary by strictness mode (hard fail vs. ignore bad line), so expected outcome depends on test harness assertions.
- **Study notes:** Key question for deeper review: does the code reject entire file on first invalid entry, or continue and retain valid mappings (`root` line).

