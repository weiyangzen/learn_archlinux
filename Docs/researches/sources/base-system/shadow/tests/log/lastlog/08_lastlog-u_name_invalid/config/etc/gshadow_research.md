# Research: sources/base-system/shadow/tests/log/lastlog/08_lastlog-u_name_invalid/config/etc/gshadow

Source group: `group-006542-8f9b00a34267`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/lastlog/08_lastlog-u_name_invalid/config/etc/group`
- **Purpose**: Group database fixture for the `08_lastlog-u_name_invalid` test environment.
- **Important configuration**:
  - Standard system groups plus local `foo:x:1000:`.
  - Membership examples: `adm` and `lp` include `foo`; `users:x:100:foo`.
  - No dedicated groups for GIDs `1001`/`1002` (used by `bar`/`baz` in `passwd`).
- **Dependencies**:
  - Should align with `passwd` primary GIDs and with group names in `gshadow`.
- **Integration role**:
  - Provides ancillary account context; likely not the primary lookup source for `lastlog -u <name>` resolution, but part of complete NSS-style fixture state.
- **Risks/edge signals**:
  - Deliberate inconsistencies (missing primary groups for some users) may expose assumptions in account parsing code.
- **Study notes**:
  - Verify whether the test expects strict group/passwd consistency or only parseability.

### FILE: `sources/base-system/shadow/tests/log/lastlog/08_lastlog-u_name_invalid/config/etc/gshadow`
- **Purpose**: Secure group database fixture paired with `group`.
- **Important configuration**:
  - Most entries are locked (`*`), with some `x` password markers (`crontab`, `Debian-exim`).
  - Member/admin fields differ from `group` in places (e.g., `tty`, `fax`, `cdrom`).
- **Dependencies**:
  - Name-level correspondence with `group` is maintained.
  - Semantics depend on shadow-utils group parsing behavior.
- **Integration role**:
  - Completes shadow group state for commands/libraries that load both group sources.
- **Risks/edge signals**:
  - Divergent member/admin lists can trigger mismatch handling paths if code merges `group`+`gshadow`.
- **Study notes**:
  - For this specific `lastlog -u` invalid-name test, `gshadow` is probably background context, not the core assertion driver.

### FILE: `sources/base-system/shadow/tests/log/lastlog/08_lastlog-u_name_invalid/config/etc/passwd`
- **Purpose**: Primary user identity fixture; likely the key file for username-to-UID resolution in `lastlog -u`.
- **Important configuration**:
  - Includes system users and test users `foo` (UID 1000), `bar` (1001), `baz` (1002).
  - `root` shell `/bin/bash`; most others `/bin/sh`; `Debian-exim` uses `/bin/false`.
  - Primary GIDs for `bar`/`baz` (`1001`,`1002`) do not appear in `group`.
- **Dependencies**:
  - Usernames should map to entries in `shadow`.
  - UID/GID relationships are expected to be parseable even if group-side incomplete.
- **Integration role**:
  - Core lookup source for validating `-u <name>` handling, especially rejection path for invalid names.
- **Risks/edge signals**:
  - Missing matching group entries for some primary GIDs can reveal brittle assumptions in code paths that over-couple user/group validation.
- **Study notes**:
  - If test target is “invalid username”, confirm invalid token is absent here and behavior is error/exit-code based rather than fallback.

### FILE: `sources/base-system/shadow/tests/log/lastlog/08_lastlog-u_name_invalid/config/etc/shadow`
- **Purpose**: Password-aging/auth fixture paired with `passwd`.
- **Important configuration**:
  - `root` has a hash; many service accounts have `*`; several users (`bar`, `foo`, `baz`, `Debian-exim`) have `!` (locked).
  - Aging fields are populated uniformly (`12977`/`12991`, `0:99999:7` pattern).
- **Dependencies**:
  - Username set aligns with `passwd` user list.
- **Integration role**:
  - Ensures full account database realism for tools linked against shadow-utils APIs.
- **Risks/edge signals**:
  - Locked-password markers are irrelevant to name validity but can accidentally affect tests if code wrongly entangles auth state with user existence checks.
- **Study notes**:
  - For `lastlog -u` invalid-name behavior, expected dependency is mostly existence in `passwd`, not password status in `shadow`.

