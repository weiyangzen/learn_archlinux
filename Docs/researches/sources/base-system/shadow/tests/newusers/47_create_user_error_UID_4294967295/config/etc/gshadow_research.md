# Research: sources/base-system/shadow/tests/newusers/47_create_user_error_UID_4294967295/config/etc/gshadow

Source group: `group-006783-ea76e43d8913`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/47_create_user_error_UID_4294967295/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for a `newusers` negative test (UID boundary/error scenario), providing existing group namespace before account creation is attempted.
- **Important symbols/config:** Standard `name:x:GID:members` entries; key IDs include `root:0`, `users:100`, `crontab:101`, `Debian-exim:102`, `nogroup:65534`. Most member lists are empty.
- **Dependencies:** Must stay coherent with `/etc/gshadow` (same group names) and with `/etc/passwd` primary GIDs for existing users.
- **Integration role:** Input state consumed by shadow test harness/chroot config; defines whether `newusers` can allocate or map groups during the failing UID case.
- **Risks:** Any GID/name mismatch versus `gshadow` or `passwd` can cause failures unrelated to the UID-`4294967295` target; changing reserved IDs (0, 65534) alters semantics.
- **Study notes:** This file looks Debian-like and intentionally minimal; useful as a deterministic fixture, not a production policy file.

### `sources/base-system/shadow/tests/newusers/47_create_user_error_UID_4294967295/config/etc/gshadow`
- **Purpose:** Secure group database counterpart to `/etc/group` for the same test fixture.
- **Important symbols/config:** `group:password:admins:members` format; mostly `*` (locked/no group password), with `crontab` and `Debian-exim` using `x` placeholders.
- **Dependencies:** Must mirror group names from `/etc/group`; parser behavior in shadow utilities depends on field count/order correctness.
- **Integration role:** Ensures group-shadow consistency so test outcome isolates `newusers` UID overflow/error handling rather than group metadata errors.
- **Risks:** Divergence from `/etc/group` or malformed delimiters can introduce false negatives/positives in test runs.
- **Study notes:** No explicit group admins/members are declared, keeping side effects low and deterministic.

### `sources/base-system/shadow/tests/newusers/47_create_user_error_UID_4294967295/config/etc/passwd`
- **Purpose:** Baseline account database fixture defining pre-existing users before `newusers` input is applied.
- **Important symbols/config:** `name:x:UID:GID:GECOS:home:shell`; system accounts only. Notables: `root` UID/GID `0`, `nobody` `65534`, `Debian-exim` `102` with `/bin/false`.
- **Dependencies:** Must align with `/etc/shadow` for login entries and with `/etc/group` for primary GIDs.
- **Integration role:** Provides occupied UID/GID space and canonical system accounts, helping test `newusers` handling of invalid UID `4294967295`.
- **Risks:** Introducing/removing users or changing IDs can affect allocator/collision behavior and hide the intended overflow-path assertion.
- **Study notes:** Absence of regular human users keeps fixture focused on system-account baseline behavior.

### `sources/base-system/shadow/tests/newusers/47_create_user_error_UID_4294967295/config/etc/shadow`
- **Purpose:** Password-aging/authentication fixture corresponding to `/etc/passwd`.
- **Important symbols/config:** `name:passwd:lastchg:min:max:warn:inactive:expire:reserved`; mostly `*` (locked), `Debian-exim:!` disabled, `root` has empty password field in this fixture.
- **Dependencies:** One-to-one name mapping with `/etc/passwd` is required by shadow tools.
- **Integration role:** Prevents auth-db inconsistencies from interfering with the `newusers` UID-boundary error test path.
- **Risks:** `root` empty password field is insecure in real systems (likely intentional test data); mapping mismatches can fail parsing before UID validation logic is reached.
- **Study notes:** Aging values (`12977`/`12991`, `0:99999:7`) are stable test constants and likely irrelevant to the target UID error.

