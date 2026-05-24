# Research: sources/base-system/shadow/tests/chsh/08_chsh_myuser_to_restricted_shell/config/etc/gshadow

Source group: `group-004802-d14cc2a9108e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
- **Purpose:** Group database fixture for a `chsh` test scenario; establishes baseline system groups plus a custom primary group for test users.
- **Important symbols/config:** `myuser:x:424242:` is the key custom group; standard Debian-like groups (`root`, `sudo`, `users`, `nogroup`, etc.) are present to look realistic.
- **Dependencies:** Must stay numerically consistent with `passwd` (`myuser`/`myuser2` both use GID `424242` there).
- **Integration role:** Supplies group resolution during account validation when `chsh` runs against this isolated test root.
- **Risks:** If `myuser` group ID/name diverges from `passwd`, failures may look like shell-change logic bugs but are really identity-mapping issues.
- **Study notes:** `myuser2` has no dedicated group entry here, intentionally sharing `myuser`’s GID via `passwd`.

## `config/etc/gshadow`
- **Purpose:** Shadow-group companion file matching `group`, used by NSS/shadow tooling in the test environment.
- **Important symbols/config:** `myuser:x::` exists and mirrors the custom group; most system groups are locked with `*`, while some (`crontab`, `Debian-exim`, `myuser`) use `x`.
- **Dependencies:** Should be name-aligned with every entry in `group`; semantic interpretation depends on shadow suite behavior.
- **Integration role:** Prevents missing-file/consistency errors when group-aware account tools run under test.
- **Risks:** Group name mismatch with `group` can cause unrelated auth/group parsing failures that mask `chsh` behavior under test.
- **Study notes:** No explicit group admins/members listed (`::` tail empty), keeping focus on shell-change semantics, not group membership.

## `config/etc/passwd`
- **Purpose:** Primary account fixture defining users, UIDs/GIDs, homes, and current login shells for the `chsh` test case.
- **Important symbols/config:**  
  - `myuser:x:424242:424242::/home:/bin/sh` (target actor).  
  - `myuser2:x:424243:424242::/home:/bin/sh` (same primary group as `myuser`).  
  - Baseline service/system accounts provide realistic environment.
- **Dependencies:**  
  - GID `424242` must exist in `group`.  
  - User hashes/aging data in `shadow` must match usernames here.  
  - Shell validity checks tie to `shells`.
- **Integration role:** `chsh` reads current shell (`/bin/sh`) and user identity from this file before attempting shell change.
- **Risks:** Duplicate/incorrect UID/GID, or shell path not matching test assumptions, can invalidate expected `chsh` outcomes.
- **Study notes:** Both custom users start from `/bin/sh`, indicating the scenario likely tests transition to another shell state (restricted shell case by directory name).

## `config/etc/shadow`
- **Purpose:** Password and password-aging fixture for accounts listed in `passwd`.
- **Important symbols/config:**  
  - `myuser` and `myuser2` both have the same MD5-crypt hash string and standard aging fields (`0:99999:7`).  
  - `Debian-exim:!` is explicitly locked; many system users use `*`.
- **Dependencies:** Username set must align 1:1 with `passwd` entries; authentication-dependent `chsh` paths rely on this file.
- **Integration role:** Enables tests that require credential checks before allowing shell changes.
- **Risks:** Missing `myuser` entry or malformed shadow fields can cause auth failure, obscuring whether restricted-shell policy is correct.
- **Study notes:** Shared hash for `myuser`/`myuser2` suggests convenience fixture setup, not identity differentiation by password.

## `config/etc/shells`
- **Purpose:** Whitelist of valid login shells used by shell-change policy checks.
- **Important symbols/config:** Includes `/bin/sh` (current shell) and `/bin/rbash` (restricted shell candidate). One `zsh` line is commented (`#/bin/zsh`) and should not be treated as valid.
- **Dependencies:** `chsh` policy logic typically consults this file to validate target shell paths.
- **Integration role:** Core control point for this test case: determines whether changing `myuser` to a restricted shell path is accepted/rejected.
- **Risks:** Small edits here can completely flip expected test results; commented entries can be misparsed if parser handling is buggy.
- **Study notes:** Presence of `rbash` alongside standard shells suggests this fixture is intentionally designed to probe restricted-shell behavior rather than generic shell validity only.

