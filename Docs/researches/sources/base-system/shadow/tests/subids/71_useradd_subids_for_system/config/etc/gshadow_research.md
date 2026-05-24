# Research: sources/base-system/shadow/tests/subids/71_useradd_subids_for_system/config/etc/gshadow

Source group: `group-007259-155e751d065a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/71_useradd_subids_for_system/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for a shadow test case focused on `useradd` + subordinate IDs for system accounts.
- **Important symbols/config:** Canonical system groups (`root`, `daemon`, `www-data`, `nogroup`, etc.) with fixed GIDs; includes `shadow` group and distro-style extras (`crontab`, `Debian-exim`).
- **Dependencies:** Must stay consistent with `/etc/passwd` primary GIDs and with `/etc/gshadow` group names.
- **Integration role:** Provides deterministic group database input before test actions mutate account/subid state.
- **Risks:** GID/name mismatch with passwd/gshadow will cause unrelated failures; distro-specific entries may hide portability assumptions.
- **Study notes:** This is a static seed file; no subordinate-ID data appears here directly.

### `sources/base-system/shadow/tests/subids/71_useradd_subids_for_system/config/etc/gshadow`
- **Purpose:** Secure-group companion fixture for `/etc/group`.
- **Important symbols/config:** All groups present; mostly locked markers (`*`), with explicit `x` on `crontab`/`Debian-exim`.
- **Dependencies:** Must mirror `/etc/group` one-to-one by group name.
- **Integration role:** Ensures group-shadow integrity checks pass while running `useradd` subid behavior tests.
- **Risks:** Missing or extra group entries can break group tooling paths and invalidate test focus.
- **Study notes:** Password/admin/member fields are intentionally minimal, emphasizing structural validity over auth behavior.

### `sources/base-system/shadow/tests/subids/71_useradd_subids_for_system/config/etc/passwd`
- **Purpose:** Baseline account database fixture containing system users only.
- **Important symbols/config:** Fixed UIDs/GIDs for service accounts; `nobody` at `65534`; `Debian-exim` uses `/bin/false`.
- **Dependencies:** Primary GIDs must exist in `/etc/group`; usernames must align with `/etc/shadow`.
- **Integration role:** Starting state for invoking `useradd` in a controlled environment where new/system-user effects are measurable.
- **Risks:** Any UID/GID drift changes expected allocation behavior; shell/home defaults can affect side-effect paths in account tools.
- **Study notes:** Absence of regular interactive users makes system-account behavior easier to isolate.

### `sources/base-system/shadow/tests/subids/71_useradd_subids_for_system/config/etc/shadow`
- **Purpose:** Password-aging/auth fixture paired with `/etc/passwd`.
- **Important symbols/config:** Locked service accounts (`*`), root with empty password field, `Debian-exim` disabled (`!`), consistent aging fields.
- **Dependencies:** Username parity with `/etc/passwd` is required.
- **Integration role:** Allows account-management commands to run with valid shadow backend while testing non-auth subid logic.
- **Risks:** Inconsistent entries can cause account-tool rejection before subid code paths are exercised.
- **Study notes:** Aging values are legacy/static and likely irrelevant to subid assertions except for parser validity.

### `sources/base-system/shadow/tests/subids/71_useradd_subids_for_system/config/etc/subgid`
- **Purpose:** Initial subordinate group-ID map fixture.
- **Important symbols/config:** File is empty.
- **Dependencies:** Consumed by shadow/subid allocation logic during `useradd`.
- **Integration role:** Forces test to validate creation/allocation behavior from a clean slate for system users.
- **Risks:** If test expects preexisting ranges, empty state would fail; parser behavior for empty files is implicitly under test.
- **Study notes:** Empty baseline is key signal: assertions likely target newly written `subgid` entries.

### `sources/base-system/shadow/tests/subids/71_useradd_subids_for_system/config/etc/subuid`
- **Purpose:** Initial subordinate user-ID map fixture.
- **Important symbols/config:** File is empty.
- **Dependencies:** Used by `useradd` subordinate UID assignment path.
- **Integration role:** Paired with empty `subgid` to test first-allocation semantics and policy for system accounts.
- **Risks:** Allocation policy differences (or config elsewhere) can alter expected ranges/order.
- **Study notes:** Critical to inspect the corresponding test script/expected output to confirm whether system users should receive subuids at all.

