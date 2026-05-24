# Research: sources/base-system/shadow/tests/newusers/04_no_update_gid/config/etc/gshadow

Source group: `group-006611-833f831adf9a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/04_no_update_gid/config/etc/group`
- **Purpose:** Seed `group` database for a `newusers` test case named `04_no_update_gid`; establishes baseline group names, GIDs, and memberships before test execution.
- **Important symbols/configuration:** Includes standard system groups plus boundary/high IDs: `nogroup:65534`, `foo:65535:foo`. `Debian-exim`/`crontab` groups are present with fixed GIDs (`102`, `101`).
- **Dependencies:** Must stay coherent with `passwd` primary GIDs and (partly) with `gshadow` group names.
- **Integration role:** Provides the canonical GID map that `newusers` should read/update; the case name suggests GID preservation is central.
- **Risks:** `foo` at `65535` is an edge value (range/overflow assumptions); mismatch handling can vary by implementation if tool tries to normalize IDs.
- **Study notes:** Track whether any GID or membership line is rewritten after test run, especially `foo` and service groups.

## FILE: `sources/base-system/shadow/tests/newusers/04_no_update_gid/config/etc/gshadow`
- **Purpose:** Seed secure group database counterpart for `group`.
- **Important symbols/configuration:** Most entries use `*` (locked/unused group password); `crontab` and `Debian-exim` use `x`. No `foo` entry is present.
- **Dependencies:** Parsed together with `group`; behavior depends on whether tooling requires strict one-to-one entry parity.
- **Integration role:** Lets the test observe whether `newusers` touches secure group metadata when processing user/group changes.
- **Risks:** Missing `foo` in `gshadow` can trigger auto-creation, warnings, or no-op depending on build/options; this is a likely intentional stress point.
- **Study notes:** Check post-run whether `gshadow` gains/changes entries unexpectedly and whether absence of `foo` is preserved or repaired.

## FILE: `sources/base-system/shadow/tests/newusers/04_no_update_gid/config/etc/passwd`
- **Purpose:** Baseline account database for the test, including system users and target edge account.
- **Important symbols/configuration:** `foo:x:65535:65535:...` aligns UID/GID at max-like value; `nobody` uses `65534`; `Debian-exim` mapped to `102:102`; mostly non-login shells for service users.
- **Dependencies:** Primary GIDs must match `group`; usernames must align with `shadow`.
- **Integration role:** Input state that `newusers` mutates or validates; critical for verifying whether existing primary GIDs are left unchanged.
- **Risks:** High UID/GID boundaries and mixed shells/home fields can expose parser/path handling differences.
- **Study notes:** Compare before/after for unintended UID/GID rewrites, especially `foo`, `nobody`, and service accounts near boundary IDs.

## FILE: `sources/base-system/shadow/tests/newusers/04_no_update_gid/config/etc/shadow`
- **Purpose:** Baseline secure password-aging data paired with `passwd`.
- **Important symbols/configuration:** `foo` has a concrete hash (`eKzSSVkXDoVUM`), `Debian-exim` is locked (`!`), many system users use `*`, and root has empty password field.
- **Dependencies:** Usernames must match `passwd`; aging fields must remain parseable by shadow tools.
- **Integration role:** Detects whether `newusers` preserves or unintentionally rewrites password/aging state while handling group-related operations.
- **Risks:** Empty root password field and legacy-style hash formats may be interpreted differently across environments or policy settings.
- **Study notes:** Validate that password hash/lock markers and day-count fields remain unchanged unless test explicitly expects credential updates.

