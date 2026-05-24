# Research: sources/base-system/shadow/tests/usertools/useradd/26_useradd_usage-o_without-u/config/etc/gshadow

Source group: `group-007798-7b09da25a443`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
**Purpose**
- Group database fixture for a `shadow` `useradd` test case (`26_useradd_usage-o_without-u`), providing a realistic baseline `/etc/group`.

**Important symbols/configuration**
- Standard system groups with fixed low GIDs (`root:0`, `daemon:1`, etc.).
- Regular/default-style groups like `users:100`, `nogroup:65534`.
- Service-specific groups (`crontab:101`, `Debian-exim:102`).

**Dependencies**
- Paired with `gshadow` for group security metadata.
- Must stay consistent with `passwd` primary GIDs for users.

**Integration role**
- Input state for test execution; `useradd` reads this to validate group/GID interactions while parsing options.

**Risks**
- Any mismatch with `passwd`/`gshadow` can cause failures unrelated to `-o` option behavior.
- Fixed numeric IDs make tests deterministic, but brittle if other fixtures assume different ranges.

**Study notes**
- This file appears to model Debian-like defaults, useful for portability testing against common distro account layouts.

---

## `config/etc/gshadow`
**Purpose**
- Secure group database fixture corresponding to `/etc/group`.

**Important symbols/configuration**
- Most entries use `*` (locked/no group password).
- `crontab` and `Debian-exim` use `x` in password field, indicating an enabled placeholder format in this fixture.
- Empty admin/member lists across entries.

**Dependencies**
- Must align one-to-one with group names in `group`.

**Integration role**
- Ensures `useradd` and related tools can parse a coherent group+gshadow pair during option-handling tests.

**Risks**
- Divergence from `group` entry set can trigger parser/account DB errors that mask CLI-usage assertions.

**Study notes**
- For this test, `gshadow` content is likely mostly environmental scaffolding, not the primary assertion target.

---

## `config/etc/passwd`
**Purpose**
- User account fixture providing baseline `/etc/passwd` state before invoking `useradd`.

**Important symbols/configuration**
- System/service accounts with expected UIDs/GIDs.
- `foo:x:1000:1000::/nonexistent:/bin/sh` provides an existing non-system user.
- Includes `nobody:65534:65534` and `Debian-exim:102:102`.

**Dependencies**
- Should be consistent with `shadow` for password-aging entries.
- Primary GIDs should exist in `group`.

**Integration role**
- Establishes UID/GID occupancy and account namespace for testing `useradd -o` usage without `-u`.

**Risks**
- Existing `foo` user can affect tests that assume first free UID behavior.
- Inconsistent shells/homes are acceptable for fixture realism but can interfere if a test accidentally checks login semantics.

**Study notes**
- Presence of one normal user (`foo`) suggests fixture may intentionally avoid a “fresh system” edge case.

---

## `config/etc/shadow`
**Purpose**
- Secure password/aging fixture for users listed in `passwd`.

**Important symbols/configuration**
- `root` has a hash; most system users are locked with `*`.
- `Debian-exim` locked with `!`.
- Common aging fields (`lastchg`, `min`, `max`, `warn`) are populated consistently.

**Dependencies**
- Must match usernames in `passwd`.

**Integration role**
- Completes account DB consistency so `useradd` tests run in a realistic NSS/files backend state.

**Risks**
- Missing `foo` shadow entry is notable; depending on tool strictness, this can be tolerated or flagged.
- Any parser strictness differences across environments could create non-target test failures.

**Study notes**
- This fixture emphasizes account database shape over authentication validity; password values are mostly inert for `useradd` option-usage testing.

