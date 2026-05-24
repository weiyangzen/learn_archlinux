# Research: sources/base-system/shadow/tests/chsh/14_chsh_locked_passwd/config/etc/gshadow

Source group: `group-004822-2612eee2dbae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
**Purpose**
Defines group database fixture for the `chsh/14_chsh_locked_passwd` test environment.

**Important symbols/configuration**
- Standard `/etc/group` format: `name:passwd:GID:members`.
- Includes many system groups plus test-specific `myuser:x:424242:`.
- `myuser` group GID `424242` is the shared primary group target used by test users in `passwd`.

**Dependencies**
- Must align with `passwd` GID values (`myuser1..7` use GID `424242`).
- Should be consistent with `gshadow` entries for same group names.

**Integration role**
Provides group resolution context for NSS/account checks during `chsh` behavior tests.

**Risks**
- If `myuser` group is missing or GID mismatched, user/group mapping behavior in test can diverge.
- Extra legacy groups are noise but help mimic realistic distro state.

**Study notes**
- Focus on cross-file consistency, not group membership lists (mostly empty here).

---

### `config/etc/gshadow`
**Purpose**
Shadowed group database fixture paired with `group`.

**Important symbols/configuration**
- Format: `name:passwd:admins:members`.
- Most entries use `*` (no valid group password / locked group password usage).
- `crontab`, `Debian-exim`, `myuser` use `x`, indicating password data expected in `gshadow` (standard split-db convention).

**Dependencies**
- Name set should mirror `/etc/group`.
- Interacts with libc/shadow tools if group-password semantics are evaluated.

**Integration role**
Completes group-account model so test runs against realistic shadow-enabled system config.

**Risks**
- Inconsistency with `group` can cause parser/tool errors in strict validation paths.
- Password field semantics (`*` vs `x`) can affect edge-case behavior if group auth is exercised.

**Study notes**
- For this `chsh` test, likely mostly environmental; user-password lock logic is in `shadow`.

---

### `config/etc/passwd`
**Purpose**
User account fixture for `chsh` locked-password scenario.

**Important symbols/configuration**
- Format: `name:passwd:UID:GID:GECOS:home:shell`.
- Test principals: `myuser1`..`myuser7`, UIDs `424242..424248`, shared GID `424242`, shell `/bin/bash`.
- System/service users included for realism (`root`, `daemon`, `Debian-exim`, etc.).
- `Debian-exim` shell `/bin/false` reflects non-login service account.

**Dependencies**
- UID/GID pairs must match `group` and corresponding `shadow` user entries.
- Password placeholder `x` means actual credential state comes from `shadow`.

**Integration role**
Supplies login shell targets for `chsh`; test likely changes/checks shell permission behavior per account lock/aging state from `shadow`.

**Risks**
- Missing user in `shadow` would break authentication/account-state interpretation.
- Shared home `/home` for all test users is simplified and may hide per-user homedir edge cases.

**Study notes**
- The critical signal here is same shell baseline across test users, isolating password/account-state variables to `shadow`.

---

### `config/etc/shadow`
**Purpose**
Primary account-security fixture; encodes lock and aging states that this `chsh` test variant is built around.

**Important symbols/configuration**
- Format: `name:passwd:lastchg:min:max:warn:inactive:expire:flag`.
- Lock markers present:
  - `*` for many system accounts (effectively non-password login).
  - `!` for `Debian-exim` (explicitly locked password).
- `myuser1..7` have valid hash strings but varied aging fields:
  - `myuser2` differs (`min=1`, `max=99996`, `warn=5`).
  - `myuser3/4` set `expire` (`0` / `1`).
  - `myuser5/6/7` set `inactive` (`0` / `1` / `1`).

**Dependencies**
- Must contain entries for each `passwd` user.
- Semantics consumed by shadow utilities/PAM/NSS logic used by `chsh`.

**Integration role**
Drives the test matrix for account usability/locking/expiry behavior while attempting shell changes.

**Risks**
- Ambiguous lock semantics across tools (`*` vs `!`) can produce implementation-dependent behavior.
- Epoch-day fields (`lastchg`, `expire`, `inactive`) are sensitive; off-by-one/date assumptions can flip expected outcomes.

**Study notes**
- This file is the core of the case: compare behavior across `myuser1..7` to isolate which shadow constraints block or permit `chsh`.

