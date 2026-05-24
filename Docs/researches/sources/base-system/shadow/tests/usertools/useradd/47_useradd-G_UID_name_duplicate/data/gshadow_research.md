# Research: sources/base-system/shadow/tests/usertools/useradd/47_useradd-G_UID_name_duplicate/data/gshadow

Source group: `group-007884-b56a025fc372`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/47_useradd-G_UID_name_duplicate/data/group`
- **Purpose:** Fixture `group` database for a `useradd` regression case around `-G`, UID/GID `1000`, and duplicate name conditions (`.../47_useradd-G_UID_name_duplicate`).
- **Important symbols/config:** Standard `/etc/group` format `name:x:gid:members`; notable entry is `foo:x:1000:`. Several system groups include member `foo` (`bin`, `adm`, `man`, `cdrom`), proving pre-existing supplementary memberships.
- **Dependencies:** Must stay aligned with matching `gshadow` entries and with `passwd` primary GID mappings.
- **Integration role:** Baseline input read by shadow test harness before invoking `useradd`; expected to trigger duplicate/lookup logic against existing group name and GID.
- **Risks:** Any mismatch with `gshadow` or changing `foo` GID can invalidate the intended edge case. Member lists containing `foo` are semantically relevant and easy to accidentally “clean up.”
- **Study notes:** Focus on how tests distinguish name collisions vs numeric ID collisions when a user and group both already use `foo`/`1000`.

### `sources/base-system/shadow/tests/usertools/useradd/47_useradd-G_UID_name_duplicate/data/gshadow`
- **Purpose:** Secure-group companion fixture to `group`, modeling `/etc/gshadow` state for the same duplicate-name scenario.
- **Important symbols/config:** Format `group:passwd:admins:members`; `foo:!::` exists, and member mirrors appear for groups where `foo` is listed (`bin`, `adm`, `man`, `cdrom`).
- **Dependencies:** Must be consistent with `group` names/member lists; shadow utilities often require both files to parse cleanly.
- **Integration role:** Ensures `useradd` test path runs under realistic locked-password group metadata, not just plain `group`.
- **Risks:** Divergence from `group` can cause failures unrelated to the target behavior (false negatives from database inconsistency).
- **Study notes:** `*` vs `x`/`!` password markers are intentional fixture data; avoid normalizing unless test explicitly expects it.

### `sources/base-system/shadow/tests/usertools/useradd/47_useradd-G_UID_name_duplicate/data/passwd`
- **Purpose:** Fixture `/etc/passwd` state with an already-existing user `foo`.
- **Important symbols/config:** `foo:x:1000:1000::/tmp/foo:/bin/foobar` is the key line; UID and primary GID both `1000`, and shell is intentionally nonstandard (`/bin/foobar`).
- **Dependencies:** Coupled to `group` (`foo` group with GID `1000`) and `shadow` (`foo` password-aging record).
- **Integration role:** Provides the precondition that username/UID/GID identity already exists before running `useradd` duplicate handling logic.
- **Risks:** Editing `foo` UID/GID/name breaks the core collision setup; changing shell/home may alter side-effect checks in broader harness scripts.
- **Study notes:** Presence of Debian-like system accounts suggests fixture is modeled from a real distro baseline; only `foo` is the synthetic edge-case anchor.

### `sources/base-system/shadow/tests/usertools/useradd/47_useradd-G_UID_name_duplicate/data/shadow`
- **Purpose:** Fixture `/etc/shadow` entries aligned with `passwd`, including templated date handling.
- **Important symbols/config:** `foo:!:@TODAY@:0:99999:7:12:13849:` is key; `@TODAY@` placeholder is substituted by the test harness at runtime. `!` indicates locked password for `foo`.
- **Dependencies:** Requires matching account names with `passwd`; date placeholder depends on harness preprocessing.
- **Integration role:** Validates that account-aging fields remain coherent while testing duplicate-name/ID behavior in `useradd`.
- **Risks:** If `@TODAY@` is not replaced, parser/expectation failures may occur; altering field count/order can break shadow-format parsing.
- **Study notes:** This file tests both identity collision setup and time-sensitive aging behavior normalization via placeholder substitution.

