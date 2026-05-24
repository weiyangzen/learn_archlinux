# Research: sources/base-system/shadow/tests/grouptools/gpasswd/39_gpasswd_remove_user_from_group-no_shadow_group/config/etc/gshadow

Source group: `group-005891-9ecedec3a18e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `config/etc/group`
### Purpose
Defines primary and supplementary UNIX groups for the test fixture. This is the authoritative membership source for `gpasswd` behavior under test.

### Important symbols / configuration
- `users:x:100:foo,root` is the critical line: group `users` exists and has members.
- `foo:x:1000:` provides a private group for user `foo`.
- Typical system groups are present to simulate a realistic `/etc/group`.

### Dependencies
- Should align with `/etc/passwd` users (`root`, `foo`) and optionally `/etc/gshadow`.
- Here, `users` exists in `/etc/group` but not in `/etc/gshadow` (intentional mismatch).

### Integration role
Core input for test `39_gpasswd_remove_user_from_group-no_shadow_group`: exercises removing a member from a group when the shadow-group counterpart is missing.

### Risks
- Inconsistent group/gshadow state can trigger tool fallback paths or error handling differences.
- Member-list parsing edge cases (comma list, ordering) can affect expected output checks.

### Study notes
Focus on how `gpasswd` updates `users` membership in `/etc/group` when no `users` entry exists in `/etc/gshadow`.

---

## FILE: `config/etc/gshadow`
### Purpose
Shadow-group database fixture used to test behavior when group metadata is incomplete relative to `/etc/group`.

### Important symbols / configuration
- Most groups mirror `/etc/group`.
- **No `users` entry exists** (key condition implied by test name).
- `daemon:*::foo` has an explicit member entry, showing membership can be tracked here too.
- Mixed password markers (`*`, `x`) exist but are secondary for this test.

### Dependencies
- Normally should map 1:1 with `/etc/group` group names.
- Deliberately violates that invariant for `users`.

### Integration role
Creates the “no shadow group” condition for the target group while keeping the rest of the system plausible.

### Risks
- Tools may auto-create missing gshadow entries, ignore gshadow for that group, or fail depending on implementation.
- Divergent `/etc/group` vs `/etc/gshadow` memberships can cause ambiguous expected outcomes if assertions are loose.

### Study notes
Check whether expected behavior is:
1. succeed and edit `/etc/group` only, or  
2. fail due to missing `/etc/gshadow` group, or  
3. synthesize/repair `/etc/gshadow`.

---

## FILE: `config/etc/passwd`
### Purpose
User account fixture ensuring referenced users/groups are resolvable during group operations.

### Important symbols / configuration
- `root:x:0:0:...`
- `foo:x:1000:1000:::/bin/false`
- System users included for realism.

### Dependencies
- Must match names used in `/etc/group` membership lists (`foo`, `root`).
- GIDs should correspond to group entries (`foo` group `1000`, root group `0`).

### Integration role
Provides identity records required for `gpasswd` member removal validation.

### Risks
- If a listed member were absent here, behavior could shift from “remove existing member” to “unknown user” handling.
- Non-login shells are irrelevant to group edit logic but useful to keep fixture minimal/safe.

### Study notes
Primary check: both candidate members in `users` are valid passwd principals, so failures should isolate to group/gshadow logic.

---

## FILE: `config/etc/shadow`
### Purpose
Password-aging/auth fixture for account completeness; mostly incidental to group membership mutation tests.

### Important symbols / configuration
- `root` has a hash; most system accounts are locked (`*`).
- `foo:!` indicates locked password entry but account exists.

### Dependencies
- Must correspond to `/etc/passwd` account names.
- Not directly coupled to `/etc/group` membership edits.

### Integration role
Ensures a coherent test environment for tools that expect full NSS-style local files.

### Risks
- Minimal direct risk for this case; only relevant if tool enforces broader account-file consistency checks.

### Study notes
Treat as supporting fixture context; root cause analysis for this test should center on `/etc/group` and `/etc/gshadow` mismatch.

