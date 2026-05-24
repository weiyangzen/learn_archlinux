# Research: sources/base-system/shadow/tests/usertools/useradd/10_useradd_usage-d_invalid1/config/etc/gshadow

Source group: `group-007734-23261c0d7b0a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
- **Purpose:** Static group database fixture for the `useradd` test case `10_useradd_usage-d_invalid1`; provides pre-existing GIDs/groups so `useradd` behavior is tested against a realistic baseline.
- **Important symbols/configuration:** Standard system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`) plus service groups (`www-data`, `Debian-exim`, `crontab`), with explicit numeric GIDs (notably `users:100`, `nogroup:65534`).
- **Dependencies:** Paired with `gshadow` (same group names expected) and indirectly with `passwd` user primary GIDs.
- **Integration role:** Input state for shadow-utils parsing/lookup during test execution; likely mounted as `/etc/group` in an isolated test root.
- **Risks:** If group entries diverge from `gshadow` or expected distro defaults, failures may reflect fixture drift instead of `useradd -d` behavior.
- **Study notes:** Presence of both legacy/system and service groups suggests the test wants normal distro-like entropy, not a minimal synthetic file.

## `config/etc/gshadow`
- **Purpose:** Secure group metadata companion fixture to `group`, ensuring shadow-aware group operations can run in tests.
- **Important symbols/configuration:** One line per group, mostly locked (`*`), with `crontab` and `Debian-exim` using `x`; empty admin/member lists across entries.
- **Dependencies:** Must stay name-aligned with `group`; consumers include shadow-utils group parsing and consistency checks.
- **Integration role:** Prevents tests from bypassing gshadow code paths; supports realistic `/etc/gshadow` presence in sandbox.
- **Risks:** Any missing or extra group versus `group` can cause parser/consistency errors unrelated to the target `useradd` option test.
- **Study notes:** The file is intentionally simple (no members/admins), reducing side effects while preserving format coverage.

## `config/etc/passwd`
- **Purpose:** Baseline account database fixture for the same `useradd` test scenario.
- **Important symbols/configuration:** Core system users plus service accounts; includes UID/GID mappings, home paths, and shells (`/bin/sh`, `/bin/false`, `/bin/sync`).
- **Dependencies:** Cross-references GIDs from `group`; paired with `shadow` for password-aging/auth fields.
- **Integration role:** Establishes existing UID/name namespace so `useradd` runs with realistic collision/lookup context.
- **Risks:** Inconsistencies with `group`/`shadow` (or distro assumptions) can produce false negatives; service account details may encode distro-specific expectations.
- **Study notes:** `nobody` and `Debian-exim` indicate Debian-style fixture heritage, useful when tracing expected IDs and account semantics.

## `config/etc/shadow`
- **Purpose:** Secure password/aging fixture corresponding to `passwd`, required for shadow-enabled account tooling paths.
- **Important symbols/configuration:** Entries for each passwd user; mostly locked (`*`), `Debian-exim` disabled (`!`), root has an actual hash; aging fields use large default max (`99999`) and warning (`7`).
- **Dependencies:** Must remain entry-aligned with `passwd` usernames; parsed by shadow-utils during account operations.
- **Integration role:** Ensures `useradd` test executes with full shadow stack present, not fallback non-shadow behavior.
- **Risks:** Real-looking root hash in repo fixture can be confusing for security review; username mismatch with `passwd` would break tests for the wrong reason.
- **Study notes:** Date values appear fixed/legacy test data; useful as deterministic fixture constants rather than semantic time checks.

