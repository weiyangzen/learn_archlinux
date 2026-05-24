# Research: sources/base-system/shadow/tests/chsh/13_chsh_warning_non_executable/config/etc/gshadow

Source group: `group-004818-83846f99689e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Group database fixture for `chsh` test environment.
- **Important symbols/config:**
  - `myuser:x:424242:` defines custom primary group used by test users.
  - Standard low-ID system groups are present to look like a realistic `/etc/group`.
- **Dependencies:** Must align with `/etc/passwd` GIDs (`myuser` and `myuser2` both use GID `424242`).
- **Integration role:** Supports NSS/group resolution during `chsh` account validation.
- **Risks:** If `myuser` group entry is missing or GID mismatches passwd, test behavior may shift from shell-warning logic to identity/group errors.
- **Study notes:** `myuser2` has no explicit member list here but still maps via primary GID from passwd (expected Unix behavior).

### `config/etc/gshadow`
- **Purpose:** Shadow group database fixture paired with `/etc/group`.
- **Important symbols/config:**
  - Most groups use locked password marker `*`.
  - `crontab`, `Debian-exim`, `myuser` use `x` placeholder format.
- **Dependencies:** Structural companion to `/etc/group`; parsers often expect both files to be coherent.
- **Integration role:** Completes group-auth metadata so test env resembles a full system account setup.
- **Risks:** Format drift between group/gshadow can cause parser/account-tool failures unrelated to `chsh`.
- **Study notes:** No admins/members listed; this fixture is minimal and focused on validity, not group delegation behavior.

### `config/etc/passwd`
- **Purpose:** User account fixture for `chsh` scenario.
- **Important symbols/config:**
  - Target-like users:  
    - `myuser:x:424242:424242::/home:/bin/sh`  
    - `myuser2:x:424243:424242::/home:/bin/sh`
  - Both start with `/bin/sh` as current shell.
- **Dependencies:** 
  - UID/GID links to `/etc/group`.
  - Password state completed in `/etc/shadow`.
  - Shell legitimacy checked against `/etc/shells` by `chsh`.
- **Integration role:** Provides identities for invoking/changing shells and for permission checks (self vs other user cases).
- **Risks:** If shells or IDs are changed here, test may no longer isolate “non-executable shell warning” behavior.
- **Study notes:** Shared primary GID for `myuser`/`myuser2` suggests test can compare behavior across similar accounts.

### `config/etc/shadow`
- **Purpose:** Password/aging fixture for passwd entries.
- **Important symbols/config:**
  - `myuser` and `myuser2` have identical hash and active entries.
  - System accounts mostly locked (`*`), `Debian-exim` explicitly disabled (`!`).
- **Dependencies:** Must stay name-aligned with `/etc/passwd`.
- **Integration role:** Enables authentication-capable test users while keeping system users non-login-like.
- **Risks:** Inconsistency with passwd usernames can trigger account lookup/auth errors instead of shell-path logic.
- **Study notes:** Aging fields are conventional and likely not central to this test; core value is “valid account exists”.

### `config/etc/shells`
- **Purpose:** Allowed-shell whitelist fixture used by `chsh` policy checks.
- **Important symbols/config:**
  - Includes `/bin/sh`, `/bin/bash`, `/bin/rbash`, and others.
  - Header comment marks intent as valid login shells list.
- **Dependencies:** `chsh` consults this file to validate shell acceptability before/around executable checks.
- **Integration role:** Critical to this test theme: a shell can be listed as valid but still trigger warning if not executable in the test filesystem.
- **Risks:** If a tested shell path is removed from this list, behavior may become hard failure (“invalid shell”) rather than warning about executability.
- **Study notes:** This file alone does not encode execute bits; non-executable condition must come from filesystem permissions elsewhere in the fixture.

