# Research: sources/base-system/shadow/tests/grouptools/gpasswd/53_gpasswd_change_admin_list/data/gshadow

Source group: `group-005949-c517b512f8c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/53_gpasswd_change_admin_list/data/gshadow`

### Purpose
Fixture file for a `gpasswd` test case (`53_gpasswd_change_admin_list`) that validates admin-list handling in `/etc/gshadow`-style data.

### Important symbols/configuration
- Uses canonical `gshadow` record format: `group:passwd:admins:members`.
- Most groups are baseline entries with empty admin/member lists (`*::` pattern).
- Key test target appears to be:
  - `users:*:daemon,foo:root`
  - This gives `users` group two admins (`daemon`, `foo`) and one member (`root`), likely the state under test for admin-list mutation.
- Additional non-`*` password markers exist:
  - `crontab:x::`
  - `Debian-exim:x::`
  These help exercise mixed password-field values in parsing/update flows.
- `foo:*::` exists as a standalone group/user-like identifier, likely supporting admin-list operations involving `foo`.

### Dependencies
- Consumed by shadow test harness for `gpasswd` group-admin behavior.
- Semantics depend on `gshadow` parser/writer logic in group tools.
- Implicitly tied to companion test data files in the same case (e.g., group/passwd fixtures), though not shown here.

### Integration role
- Provides deterministic initial state for command execution.
- Lets the test verify precise edits to admin/member fields without unrelated variability.
- Broad list of system groups helps ensure updates are scoped to the intended entry and do not corrupt unrelated records.

### Risks
- Fragile if parser assumes specific password-field tokens (`*` vs `x`) or strict group ordering.
- Tests can become distro-biased due to Debian-flavored group names (`Debian-exim`, `nogroup`).
- If fixture and expected-output files drift, failures may be noisy but not diagnostically clear.

### Study notes
- Focus on how `gpasswd` should transform field 3 (`admins`) for `users`.
- Track whether member field (`root`) is preserved during admin updates.
- Verify idempotency and non-target record stability (no incidental rewrites).

