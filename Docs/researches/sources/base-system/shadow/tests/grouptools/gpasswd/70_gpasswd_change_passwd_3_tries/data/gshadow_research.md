# Research: sources/base-system/shadow/tests/grouptools/gpasswd/70_gpasswd_change_passwd_3_tries/data/gshadow

Source group: `group-006005-dbd1ea9411ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/70_gpasswd_change_passwd_3_tries/data/gshadow`

### Purpose
Test fixture for `gpasswd` behavior in the “change password with 3 tries” scenario.  
This file provides the initial `/etc/gshadow`-style state that the test harness mutates or validates.

### Important symbols / configuration
- Format is standard `gshadow` 4-field records: `group:encrypted_password:admins:members`.
- Most groups use locked/placeholder passwords (`*`) and empty admin/member lists.
- Key test target entry:
  - `users:@PASS_DES usersPAS@:myuser:`
  - The second field appears to include template tokens (`@PASS_DES`, `usersPAS@`) rather than a literal final hash, indicating substitution at runtime.
  - `myuser` is listed in the admin field (3rd field), with no members in field 4.
- Additional non-`*` password markers:
  - `crontab:x::`
  - `Debian-exim:x::`
  These likely represent preexisting unlocked/service-style entries in baseline data.
- Test-specific extra group: `foo:*::`.

### Dependencies
- Depends on shadow test harness token replacement logic for `@PASS_DES ...@` placeholders.
- Depends on `gpasswd` parsing of `gshadow` semantics and authentication/password-update rules.
- Implicitly coupled to companion passwd/group fixtures in the same test case directory (not shown here).

### Integration role
- Serves as the authoritative starting secret-group database for this test.
- Enables verification of password-change attempts and retry limits against a known `users` group password state.
- Likely consumed by isolated test environment setup before invoking `gpasswd`.

### Risks / edge cases
- Placeholder token syntax is brittle: bad substitution or whitespace handling can invalidate the hash field and cause false failures.
- If field interpretation (admins vs members) is misunderstood, assertions about authorization may be wrong.
- Presence of many baseline groups can hide fixture drift if unrelated entries are accidentally changed.

### Study notes
- Confirm exact token-expansion step and resulting final `users` hash before analyzing failures.
- Cross-check expected post-test `gshadow` diff for `users` only; treat other groups as noise unless explicitly asserted.
- Verify whether this scenario tests admin password change, group password change, or authentication retry behavior to map assertions correctly.

