# Research: sources/base-system/shadow/tests/usertools/usermod/44_usermod-l_move_mailbox/config/etc/gshadow

Source group: `group-008189-7a53fc58aaf6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Group database fixture for `usermod` test `44_usermod-l_move_mailbox`; provides deterministic GID/name mapping while login rename + mailbox-move behavior is exercised.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `mail`, `sudo`, etc.) with fixed low GIDs.
  - Test target group: `foo:x:1000:` aligns with user `foo` primary GID.
  - Mostly empty member lists; a few explicit memberships (for example `sys`, `adm`, `lp` include `root`).
- **Dependencies**:
  - Must stay consistent with [`passwd`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/usermod/44_usermod-l_move_mailbox/config/etc/passwd) primary GIDs.
  - Paired with [`gshadow`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/usermod/44_usermod-l_move_mailbox/config/etc/gshadow) for group security metadata.
- **Integration role**: Baseline authorization/group identity source read by shadow tools during `usermod` operations.
- **Risks**:
  - GID drift against `passwd` breaks account resolution in test.
  - Missing `foo` group would invalidate primary-group expectations.
- **Study notes**: This fixture looks Debian-like and intentionally “realistic” to catch regressions beyond minimal synthetic datasets.

### `config/etc/gshadow`
- **Purpose**: Secure group shadow fixture matching `group`, used by shadow utilities when modifying account/group metadata.
- **Important symbols/config**:
  - One record per `group` entry; names must match exactly.
  - Most passwords set to `*` (locked/no direct group password usage).
  - `crontab` and `Debian-exim` use `x` instead of `*`, showing mixed states the parser must tolerate.
  - `foo:*::` exists for the test user’s primary group.
- **Dependencies**:
  - Structural and ordering consistency with [`group`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/usermod/44_usermod-l_move_mailbox/config/etc/group).
- **Integration role**: Ensures `usermod`/related tools operate with full group+gshadow pair, not only `/etc/group`.
- **Risks**:
  - Any missing or mismatched group name vs `group` can trigger warnings/errors or undefined test behavior.
- **Study notes**: Useful for validating that username/group renames do not desynchronize `group` and `gshadow`.

### `config/etc/passwd`
- **Purpose**: User account fixture for rename/mailbox-move test scenario.
- **Important symbols/config**:
  - Test subject: `foo:x:1000:1000::/home/foo:/bin/false`.
  - Service/system users include realistic homes/shells (`/bin/sh`, `/bin/false`, `/bin/sync`).
  - `mail` account present (`/var/mail`), relevant context for mailbox path conventions.
- **Dependencies**:
  - `foo` primary GID `1000` depends on `foo` group in [`group`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/usermod/44_usermod-l_move_mailbox/config/etc/group).
  - Password/aging state delegated to [`shadow`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/usermod/44_usermod-l_move_mailbox/config/etc/shadow).
- **Integration role**: Primary identity source that `usermod -l` updates; mailbox-move behavior is typically keyed by username/home/mail spool conventions from this account state.
- **Risks**:
  - If `foo` entry changes UID/GID/home unexpectedly, test intent (`-l` + mailbox move) may no longer be isolated.
- **Study notes**: `foo` is intentionally non-login (`/bin/false`) so test focus stays on metadata/file moves, not interactive auth.

### `config/etc/shadow`
- **Purpose**: Password-aging/authentication shadow fixture aligned with `passwd`.
- **Important symbols/config**:
  - Most system accounts locked with `*`; `Debian-exim` and `foo` locked with `!`.
  - `root` has a hash; all entries include aging fields (`lastchg:min:max:warn` style values).
  - `foo:!:12977:0:99999:7:::` matches `passwd` user `foo`.
- **Dependencies**:
  - One-to-one username consistency with [`passwd`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/usermod/44_usermod-l_move_mailbox/config/etc/passwd).
- **Integration role**: Ensures rename logic updates shadow-linked identity records correctly when username changes.
- **Risks**:
  - Username mismatch with `passwd` would break `pwconv`-style assumptions and may cause `usermod` failure paths unrelated to mailbox logic.
- **Study notes**: Presence of mixed lock markers (`*` vs `!`) broadens parser/state coverage for the test harness.

