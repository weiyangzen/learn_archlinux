# Research: sources/base-system/shadow/tests/newusers/25_create_user_error_no_remaining_UID/config/etc/login.defs

Source group: `group-006693-85b2a4914500`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/25_create_user_error_no_remaining_UID/config/etc/group`
- **Purpose**: Baseline group database for the `newusers` test fixture.
- **Important symbols/config**: Standard system groups plus `users:x:100:`, `crontab:x:101:`, `Debian-exim:x:102:`; `nogroup` at GID `65534`.
- **Dependencies**: Must stay consistent with `gshadow` entries and with primary GIDs referenced by `passwd`.
- **Integration role**: Provides valid group lookups while the test focuses on UID allocation failure, avoiding unrelated group-resolution errors.
- **Risks**: If group/gshadow drift, failures could be misattributed to UID exhaustion logic.
- **Study notes**: No high-number regular-user groups pre-created; this keeps GID space mostly unconstrained for the scenario.

### `sources/base-system/shadow/tests/newusers/25_create_user_error_no_remaining_UID/config/etc/gshadow`
- **Purpose**: Shadow group metadata companion to `group`.
- **Important symbols/config**: Mostly locked (`*`) group passwords; `crontab` and `Debian-exim` use `x`; no explicit admins/members listed.
- **Dependencies**: 1:1 name alignment with `group` is required by shadow tools.
- **Integration role**: Ensures group-side shadow files are present and parseable so `newusers` behavior is isolated to UID allocation.
- **Risks**: Missing or mismatched entries can cause setup/parsing errors that mask the intended test condition.
- **Study notes**: Content is minimal by design; membership is not part of this test axis.

### `sources/base-system/shadow/tests/newusers/25_create_user_error_no_remaining_UID/config/etc/login.defs`
- **Purpose**: Core test control file; constrains auto-assigned UID range for `useradd/newusers`.
- **Important symbols/config**: `UID_MIN 1000`, `UID_MAX 1001` (critical narrow window); `GID_MIN 100`, `GID_MAX 60000`; password-aging defaults (`PASS_*`) and other standard login settings.
- **Dependencies**: Consumed by shadow utilities (`newusers`, `useradd`) during UID selection.
- **Integration role**: Creates a tiny allocatable UID pool so the test can trigger “no remaining UID” deterministically.
- **Risks**: Any change to UID bounds can invalidate expected failure behavior; environment using PAM/useradd defaults differently could alter outcomes.
- **Study notes**: This file is the primary lever for the scenario; other settings are mostly background Debian-like defaults.

### `sources/base-system/shadow/tests/newusers/25_create_user_error_no_remaining_UID/config/etc/passwd`
- **Purpose**: Baseline account database before running `newusers`.
- **Important symbols/config**: Only system/service accounts present; highest regular listed service UIDs are low (plus `65534` for `nobody`).
- **Dependencies**: Must align with `shadow` usernames and with valid primary GIDs from `group`.
- **Integration role**: Starts from a clean state where UID range `1000-1001` is initially available, letting the test consume/exhaust it during execution.
- **Risks**: Adding/removing accounts in the constrained UID range would change exhaustion timing and expected errors.
- **Study notes**: Absence of preexisting UID `1000/1001` suggests exhaustion is expected to happen during the test action itself (likely multiple user creations).

### `sources/base-system/shadow/tests/newusers/25_create_user_error_no_remaining_UID/config/etc/shadow`
- **Purpose**: Password-aging/auth shadow companion to `passwd`.
- **Important symbols/config**: Locked service accounts (`*`), root with empty password field in fixture, `Debian-exim` disabled (`!`), consistent aging fields.
- **Dependencies**: Username parity with `passwd` is required for shadow tool correctness.
- **Integration role**: Keeps authentication metadata structurally valid so UID-allocation failure remains the dominant tested behavior.
- **Risks**: Inconsistencies with `passwd` can produce account database errors unrelated to UID exhaustion.
- **Study notes**: Security realism is secondary here; fixture values are tuned for deterministic parser/tool behavior in tests.

