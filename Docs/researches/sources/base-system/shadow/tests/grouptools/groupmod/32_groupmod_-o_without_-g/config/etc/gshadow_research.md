# Research: sources/base-system/shadow/tests/grouptools/groupmod/32_groupmod_-o_without_-g/config/etc/gshadow

Source group: `group-006278-2733e263caa6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
**Purpose**
- Baseline group database fixture for the `groupmod` test case `32_groupmod_-o_without_-g` (testing `-o` used without `-g`).

**Important symbols/configuration**
- Standard Debian-like system groups and fixed GIDs (`root:0`, `users:100`, `nogroup:65534`, `crontab:101`, `Debian-exim:102`).
- Format is canonical `/etc/group`: `name:passwd_placeholder:gid:members`.
- No explicit member lists populated (all trailing fields empty).

**Dependencies**
- Consumed by `groupmod` and test harness logic that validates pre/post file state.
- Must stay consistent with `gshadow` for corresponding group names.

**Integration role**
- Primary target file that `groupmod` would update if a GID/name change were requested.
- In this specific scenario (`-o` without `-g`), expected behavior is likely argument validation failure, so this file should remain unchanged.

**Risks**
- Any accidental GID mismatch with related fixtures can create false failures.
- Hardcoded distro-style IDs make test assumptions environment-specific.

**Study notes**
- Verify group name parity with `gshadow` and check that “edge” groups (`nogroup`, `Debian-exim`) are intentionally included for coverage.

---

## `config/etc/gshadow`
**Purpose**
- Shadow-group companion fixture to `/etc/group`, used to validate synchronized group metadata handling.

**Important symbols/configuration**
- Mirrors group names from `/etc/group`.
- Most entries use `*` (no usable group password), while `crontab` and `Debian-exim` use `x`.
- Format: `name:passwd:admins:members`, with admins/members empty.

**Dependencies**
- `groupmod` update paths often require lockstep updates between `/etc/group` and `/etc/gshadow`.
- Test harness likely compares both files for unchanged state after invalid option usage.

**Integration role**
- Ensures test catches partial-update bugs (e.g., one file changed while the other didn’t).

**Risks**
- If group ordering/name set diverges from `/etc/group`, test results become ambiguous.
- Mixed `*` vs `x` may be intentional; changing it can alter expected outputs.

**Study notes**
- Confirm one-to-one name correspondence and order with `/etc/group` for deterministic diffs.

---

## `config/etc/passwd`
**Purpose**
- User account fixture providing UID/GID references to groups during tool execution.

**Important symbols/configuration**
- Debian-like system accounts with mostly UID==GID mappings.
- Includes notable mappings (`games`→GID 60, `man`→12, `nobody`→65534, `Debian-exim`→102).
- Shell/home fields are realistic and varied (`/bin/false`, `/bin/sh`, etc.).

**Dependencies**
- While `groupmod` acts on group DBs, account/group consistency checks may rely on `/etc/passwd`.
- Serves as supporting state for full account-management test environment.

**Integration role**
- Provides cross-file consistency context so group changes (or expected no-change) can be validated safely.

**Risks**
- Group ID changes in `/etc/group` without synchronized consideration here can produce invalid fixture state.
- Legacy account set may not reflect modern defaults, which can surprise new contributors.

**Study notes**
- Cross-check each primary GID against `/etc/group` entries; this fixture appears intentionally coherent.

---

## `config/etc/shadow`
**Purpose**
- Password-aging/auth fixture completing the account database set for the test sandbox.

**Important symbols/configuration**
- `root` has a real hashed password string; most system users are locked with `*`; `Debian-exim` uses `!`.
- Aging fields are populated (`lastchg`, `min`, `max`, `warn`) with consistent values.

**Dependencies**
- Not directly targeted by `groupmod`, but required for a realistic `/etc` account environment.
- Parsed by standard shadow-account tooling paths if invoked during tests.

**Integration role**
- Prevents missing-file/format issues in test runs that expect complete NSS/shadow files.
- Helps ensure the test isolates option-validation behavior (`-o` without `-g`) rather than failing due to incomplete auth fixtures.

**Risks**
- Embedded legacy hash format may trigger policy warnings in stricter environments.
- Manual edits can desynchronize with `/etc/passwd` usernames.

**Study notes**
- Keep username set exactly aligned with `/etc/passwd`; any drift can invalidate unrelated groupmod assertions.

