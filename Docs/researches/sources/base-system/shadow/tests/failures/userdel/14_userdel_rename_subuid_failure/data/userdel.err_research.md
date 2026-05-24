# Research: sources/base-system/shadow/tests/failures/userdel/14_userdel_rename_subuid_failure/data/userdel.err

Source group: `group-005579-02144bdb0827`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/userdel/14_userdel_rename_subuid_failure/data/group`
- **Purpose:** Fixture `/etc/group` content for a `userdel` failure test; provides baseline group database state during account deletion.
- **Important symbols/config:** Standard `name:x:GID:members` format; mostly system groups (`0..102`, `65534`), with empty member lists.
- **Dependencies:** Must stay consistent with `passwd` primary GIDs and `gshadow` group names.
- **Integration role:** Loaded by the shadow test harness to emulate target system files while `userdel` updates account/subid state.
- **Risks:** Any mismatch with `gshadow` or `passwd` can cause unrelated failures and mask the intended `/etc/subuid` rename failure path.
- **Study notes:** No explicit non-system user/group entry is present; verify in surrounding test driver which user is being deleted and how membership is prepared.

## FILE: `sources/base-system/shadow/tests/failures/userdel/14_userdel_rename_subuid_failure/data/gshadow`
- **Purpose:** Fixture `/etc/gshadow` companion to `group` for secure group metadata.
- **Important symbols/config:** `group:passwd:admins:members`; mostly `*` locked group passwords, with `crontab` and `Debian-exim` using `x`.
- **Dependencies:** Name alignment with `group` is critical; parser behavior depends on valid 4-field records.
- **Integration role:** Ensures `userdel` can traverse group-shadow updates while the test focuses on subuid write/rename failure.
- **Risks:** Divergent entries from `group` can trigger gshadow synchronization errors before reaching the targeted failure condition.
- **Study notes:** Presence of both `*` and `x` password markers is useful for coverage of mixed legacy-style data.

## FILE: `sources/base-system/shadow/tests/failures/userdel/14_userdel_rename_subuid_failure/data/passwd`
- **Purpose:** Fixture `/etc/passwd` account database for test runtime.
- **Important symbols/config:** `name:x:UID:GID:gecos:home:shell`; only root/system-style accounts plus `nobody` and `Debian-exim`.
- **Dependencies:** Must match `shadow` usernames and compatible primary groups in `group`.
- **Integration role:** Source of account records `userdel` inspects/removes before writing updated subordinate ID files.
- **Risks:** Missing/extra user entries relative to test expectations can turn this into “user not found” or unrelated deletion-path failures.
- **Study notes:** No obvious custom target account in this snapshot; inspect adjacent test setup for dynamically injected user or mocked deletion target.

## FILE: `sources/base-system/shadow/tests/failures/userdel/14_userdel_rename_subuid_failure/data/shadow`
- **Purpose:** Fixture `/etc/shadow` credential aging database paired with `passwd`.
- **Important symbols/config:** `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; locked (`*`/`!`) non-login accounts; root has a legacy `$1$` hash.
- **Dependencies:** Username parity with `passwd` is required for consistent account operations.
- **Integration role:** Allows `userdel` to process normal account-removal bookkeeping while test asserts failure when persisting `/etc/subuid`.
- **Risks:** Real-looking hash material in fixtures can be sensitive in some contexts; also stale aging values may affect tools that validate policy strictly.
- **Study notes:** `Debian-exim:!` and many `*` entries indicate expected non-interactive service-account posture.

## FILE: `sources/base-system/shadow/tests/failures/userdel/14_userdel_rename_subuid_failure/data/userdel.err`
- **Purpose:** Expected stderr/output artifact for the negative test.
- **Important symbols/config:**  
  - `rename FAILURE /etc/subuid+ /etc/subuid`  
  - `userdel: failure while writing changes to /etc/subuid`
- **Dependencies:** Coupled to `userdel` error-path wording and the atomic-write temp-file convention (`/etc/subuid+` then rename).
- **Integration role:** Assertion target proving failure occurs at final rename/write stage, not earlier parsing/account lookup stages.
- **Risks:** Fragile against upstream message text changes, localization, or altered temp-file naming.
- **Study notes:** Confirms test intent: simulate filesystem-level failure on rename of updated subuid file; check harness for how rename failure is injected (permissions, mock, bind mount, or fault injection).

