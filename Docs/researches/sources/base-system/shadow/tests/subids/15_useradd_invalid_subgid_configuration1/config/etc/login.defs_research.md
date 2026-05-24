# Research: sources/base-system/shadow/tests/subids/15_useradd_invalid_subgid_configuration1/config/etc/login.defs

Source group: `group-007035-4d1087d5f243`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
- **Purpose:** Static group database fixture for a `shadow` test case (`useradd` + subordinate GID config validation).
- **Important symbols/configuration:** Standard system groups with fixed low GIDs; includes `users:x:100` and `nogroup:x:65534`.
- **Dependencies:** Paired with `gshadow`; referenced by account-management tools (`useradd`, `groupadd`, NSS lookups).
- **Integration role:** Provides a realistic baseline so test behavior isolates `login.defs` subgid parsing rather than missing-group side effects.
- **Risks:** If entries diverge from `passwd` primary GIDs, test outcomes could be confounded by unrelated account/group consistency errors.
- **Study notes:** No subordinate-ID data here; this file is baseline context only.

## `config/etc/gshadow`
- **Purpose:** Secure group database companion for `group`.
- **Important symbols/configuration:** Most groups use `*` (no usable group password); `crontab` and `Debian-exim` use `x`.
- **Dependencies:** Must align 1:1 with `group` names for normal shadow-utils behavior.
- **Integration role:** Keeps fixture complete enough for tools that validate both group files during user/group operations.
- **Risks:** Name mismatch with `group` would create parsing/consistency failures unrelated to subgid config.
- **Study notes:** No admin/member lists populated; minimalistic fixture.

## `config/etc/login.defs`
- **Purpose:** Primary configuration under test; controls UID/GID allocation and subordinate ID ranges.
- **Important symbols/configuration:**  
  - `UID_MIN 1000`, `UID_MAX 60000`  
  - `GID_MIN 1000`, `GID_MAX 60000`  
  - `SUB_GID_MAX 100000`  
  - `SUB_GID_MIN 600100000`  
  - `SUB_GID_COUNT 10000`
- **Dependencies:** Parsed by `useradd`/`newusers` in shadow-utils; interacts with `/etc/subgid`.
- **Integration role:** Deliberately invalid subordinate GID range (`SUB_GID_MIN` > `SUB_GID_MAX`) appears to be the core trigger for this test case (`invalid_subgid_configuration1`).
- **Risks:** This misconfiguration should force validation/error paths; if parser behavior changes, expected test result may drift.
- **Study notes:** Most other directives are stock Debian-like defaults and likely non-essential to this specific failure mode.

## `config/etc/passwd`
- **Purpose:** Baseline account database fixture.
- **Important symbols/configuration:** Only system-style users present; no regular UID >=1000 user entries.
- **Dependencies:** Must map coherently to `group` (primary GIDs) and `shadow`.
- **Integration role:** Ensures `useradd` runs in a realistic environment while focusing assertions on subgid config handling.
- **Risks:** Inconsistency with `shadow`/`group` could mask intended subgid-related failure.
- **Study notes:** Absence of normal users helps isolate allocation behavior during test user creation.

## `config/etc/shadow`
- **Purpose:** Secure password-aging companion to `passwd`.
- **Important symbols/configuration:** Mostly locked/non-login (`*`/`!`) system accounts; standard aging fields present.
- **Dependencies:** Requires account-name parity with `passwd`.
- **Integration role:** Completes account-state prerequisites so `useradd` tests don’t fail due to missing shadow data.
- **Risks:** Entry mismatch with `passwd` would cause unrelated account database errors.
- **Study notes:** Password policy data is likely incidental for this subgid validation scenario.

## `config/etc/subgid`
- **Purpose:** Subordinate GID mapping file fixture.
- **Important symbols/configuration:** Empty file (no preallocated subordinate GID ranges).
- **Dependencies:** Used with `login.defs` subordinate GID settings by `useradd`.
- **Integration role:** Forces allocator/validator to rely on configured range logic instead of existing mappings.
- **Risks:** Empty state is intentional; behavior depends heavily on config validity in `login.defs`.
- **Study notes:** In this case, invalid range should fail before meaningful allocation.

## `config/etc/subuid`
- **Purpose:** Subordinate UID mapping file fixture.
- **Important symbols/configuration:** Empty file.
- **Dependencies:** Related to subuid handling paths; may be touched even in subgid-focused flows depending on tool behavior.
- **Integration role:** Keeps subordinate-ID environment minimal and controlled.
- **Risks:** If test unexpectedly exercises subuid allocation, emptiness may influence side effects/log output.
- **Study notes:** Not the named target of this case, but part of consistent subids fixture setup.

