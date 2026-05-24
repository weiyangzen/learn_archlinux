# Research: sources/base-system/shadow/tests/log/faillog/37_faillog-l-a-u_user/config/etc/gshadow

Source group: `group-006438-7479ba503db3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/log/faillog/37_faillog-l-a-u_user/config/etc/group`
- **Purpose:** Fixture `group` database for a Shadow test scenario (`faillog` case), defining GIDs and supplemental memberships.
- **Important symbols/config:** Standard system groups plus test-relevant entries like `users:x:100:foo` and `foo:x:1000:`; `adm`, `lp`, `fax`, `floppy` include `foo`.
- **Dependencies:** Must align with `passwd` primary GIDs and generally with `gshadow` membership/admin fields.
- **Integration role:** Supplies group resolution context when test users are enumerated or filtered during login/failure-log related command runs.
- **Risks:** Intentional or accidental drift versus `gshadow` can change behavior across libc/tools; membership is sparse and may hide edge cases for multi-group users.
- **Study notes:** Compare this file against `gshadow` first when debugging user/group lookup discrepancies.

### `sources/base-system/shadow/tests/log/faillog/37_faillog-l-a-u_user/config/etc/gshadow`
- **Purpose:** Secure-group companion fixture with group passwords/admin/member lists.
- **Important symbols/config:** Mostly `*`-locked entries; notable explicit admin/member data (`fax`, `cdrom`, `floppy`, `adm`), and `crontab`/`Debian-exim` password field set to `x`.
- **Dependencies:** Logical companion to `group`; tools that read both may prioritize/merge fields differently.
- **Integration role:** Enables tests to exercise behavior when `group` and `gshadow` are not perfectly mirrored.
- **Risks:** Several mismatches with `group` (e.g., `tty`, `cdrom`, `users`) can produce implementation-dependent results if parser precedence differs.
- **Study notes:** Treat mismatches as likely deliberate test data, not necessarily corruption.

### `sources/base-system/shadow/tests/log/faillog/37_faillog-l-a-u_user/config/etc/passwd`
- **Purpose:** Fixture account database with system and regular users for the test sandbox.
- **Important symbols/config:** Regular users `foo` (UID/GID 1000), `bar` (1001), `baz` (1002); service/system users; shell mix (`/bin/sh`, `/bin/false`, `/bin/bash` for root).
- **Dependencies:** Primary GIDs map into `group`; authentication state comes from `shadow`.
- **Integration role:** Defines which users exist for any `faillog` operations, including user-targeted filtering implied by test name (`...-u_user`).
- **Risks:** Output/order-sensitive tests may depend on this exact account ordering; changing UID/GID or shells can alter tool behavior.
- **Study notes:** Focus on the three non-system users (`foo`, `bar`, `baz`) as likely primary assertions in this testcase.

### `sources/base-system/shadow/tests/log/faillog/37_faillog-l-a-u_user/config/etc/shadow`
- **Purpose:** Fixture password-aging/authentication state for the same accounts in `passwd`.
- **Important symbols/config:**  
  - `root` has a real hash.  
  - `foo`/`baz` have minimal literal password fields (`a`, `b`) for deterministic test auth state.  
  - `bar` and `Debian-exim` use `!` (locked).  
  - Most system users use `*` (non-login).
- **Dependencies:** One-to-one account name alignment with `passwd`; password/lock semantics interpreted by Shadow tools.
- **Integration role:** Lets tests validate behavior across unlocked vs locked/non-login accounts without needing real password setup.
- **Risks:** Using simplistic password tokens can be surprising outside isolated tests; accidental reuse in non-test context would be insecure.
- **Study notes:** Distinguish `!` (locked) from `*` (no password login) when interpreting expected command output.

