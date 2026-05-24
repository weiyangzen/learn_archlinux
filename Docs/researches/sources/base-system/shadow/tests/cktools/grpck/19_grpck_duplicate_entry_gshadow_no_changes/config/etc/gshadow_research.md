# Research: sources/base-system/shadow/tests/cktools/grpck/19_grpck_duplicate_entry_gshadow_no_changes/config/etc/gshadow

Source group: `group-004891-a69c56916dd1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
**Purpose**  
Baseline group database for a `grpck` test fixture. It provides a mostly normal Debian-like group set plus one custom group used in the scenario.

**Important symbols/configuration**  
- Standard `group` format: `name:password_placeholder:gid:members`.
- Custom line: `foo:x:1000:daemon`.
- No duplicate `foo` entry in this file.

**Dependencies**  
- Must align with `passwd` GIDs/member names.
- Cross-checked against `gshadow` by `grpck`.

**Integration role**  
Acts as the authoritative non-shadow group list that `grpck` validates and compares to `gshadow`.

**Risks**  
- `foo` includes member `daemon`; if `gshadow` has conflicting membership for `foo`, tools may flag inconsistency.
- Any mismatch vs `passwd` usernames/GIDs can produce extra diagnostics unrelated to the duplicate-entry case.

**Study notes**  
This file appears intentionally clean regarding duplicates, so test focus is likely shifted to `gshadow` behavior.

---

## `config/etc/gshadow`
**Purpose**  
Shadow group database containing the targeted fault condition for this test case.

**Important symbols/configuration**  
- Standard `gshadow` format: `name:password:admins:members`.
- Two `foo` entries exist (duplicate group name):
  - `foo:*::daemon`
  - `foo:*::bin`
- Also includes normal entries (`root`, `daemon`, etc.) and `x`/`*` password field variants.

**Dependencies**  
- Must correspond to `group` entries by group name.
- Member/admin usernames should exist in `passwd`.

**Integration role**  
Primary trigger input for `19_grpck_duplicate_entry_gshadow_no_changes`; it drives duplicate-entry detection logic in `grpck`.

**Risks**  
- Duplicate `foo` makes file ambiguous (which membership is authoritative).
- Potential divergence from `group`’s `foo` membership (`daemon`) and from user existence policy.

**Study notes**  
The test name strongly suggests this duplicate should be detected but not auto-modified in this scenario (“no_changes”).

---

## `config/etc/passwd`
**Purpose**  
User account database backing membership/name resolution for group-file validation.

**Important symbols/configuration**  
- Includes system users and custom `foo` user: `foo:x:1000:1000:::/bin/false`.
- Users referenced in group data (`daemon`, `bin`, `Debian-exim`, etc.) are present.

**Dependencies**  
- Referenced by `group`/`gshadow` member fields for existence checks.
- GID links to `group` entries for consistency checks.

**Integration role**  
Prevents false positives: ensures membership names used in `group`/`gshadow` are resolvable during `grpck` execution.

**Risks**  
- If referenced users were missing, test output could include extra errors and mask duplicate-entry-specific behavior.
- Sparse shells/home fields for service users are normal but can be noisy in unrelated tooling.

**Study notes**  
Fixture seems built to keep user existence mostly valid so duplicate `gshadow` entry remains the central issue.

---

## `config/etc/shadow`
**Purpose**  
Password-aging/auth shadow data for users in `passwd`; included for complete account DB fixture realism.

**Important symbols/configuration**  
- Standard `shadow` entries for all listed users.
- Service/custom accounts mostly locked (`*` or `!`), including `foo:!`.

**Dependencies**  
- Must map 1:1 by username with `passwd` for account tool sanity.
- Not a direct group source, but often loaded by account-check tooling context.

**Integration role**  
Support file to keep the environment coherent when running shadow-suite checks; likely not the direct fault trigger.

**Risks**  
- Username mismatch vs `passwd` could introduce unrelated failures.
- Password field states (`*`, `!`, hash) can affect auth-related tools but should not affect duplicate-group-name logic directly.

**Study notes**  
This file appears intentionally consistent and secondary to the `grpck` duplicate `gshadow` test objective.

