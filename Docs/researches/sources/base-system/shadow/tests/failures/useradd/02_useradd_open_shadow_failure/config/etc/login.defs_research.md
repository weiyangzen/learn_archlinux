# Research: sources/base-system/shadow/tests/failures/useradd/02_useradd_open_shadow_failure/config/etc/login.defs

Source group: `group-005467-1579b9cb13d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/useradd/02_useradd_open_shadow_failure/config/etc/group)
- **Purpose:** Baseline `/etc/group` fixture for the failure test; represents pre-existing groups before `useradd foo`.
- **Important symbols/config:** Traditional system groups (`root`, `daemon`, etc.), `users:x:100`, `nogroup:x:65534`; no `foo` entry.
- **Dependencies:** Must stay consistent with `gshadow` group-name set and with `passwd` primary GIDs.
- **Integration role:** After injected `/etc/shadow` open failure, test compares live `/etc/group` to this file to assert no partial group mutation.
- **Risks:** Any drift vs `gshadow` or `passwd` can cause unrelated failures and mask the targeted `/etc/shadow`-open behavior.
- **Study notes:** This fixture validates rollback/atomicity, not group-creation success paths.

### FILE: [config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/useradd/02_useradd_open_shadow_failure/config/etc/gshadow)
- **Purpose:** Baseline `/etc/gshadow` companion fixture.
- **Important symbols/config:** Matching group list; mostly `*` (locked group passwords), with `crontab` and `Debian-exim` using `x`.
- **Dependencies:** Name-for-name alignment with `/etc/group`; shadow suite parsers expect canonical `name:passwd:admins:members` format.
- **Integration role:** Ensures `useradd` failure on opening `/etc/shadow` does not spill into group-shadow updates.
- **Risks:** Inconsistent ordering/content with `/etc/group` can trigger compare failures unrelated to the intended injected error.
- **Study notes:** Useful for studying cross-file integrity checks in shadow test fixtures.

### FILE: [config/etc/login.defs](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/useradd/02_useradd_open_shadow_failure/config/etc/login.defs)
- **Purpose:** Default policy/config input for shadow tools during the test environment setup.
- **Important symbols/config:** `MAIL_DIR`, `ENV_SUPATH`, `ENV_PATH`; UID/GID ranges (`UID_MIN 1000`, `GID_MIN 100`); password-aging defaults; `USERGROUPS_ENAB yes`; tty/login behavior flags.
- **Dependencies:** Parsed by `useradd`/related tools along with `/etc/default/useradd`; comments/blank lines ignored.
- **Integration role:** Provides realistic baseline config while the test specifically forces an I/O failure on `/etc/shadow`.
- **Risks:** Editing UID/GID or defaults can change control flow in neighboring tests and reduce reproducibility.
- **Study notes:** Most settings are not the failure trigger here; the injected `open64(O_RDWR)` failure is.

### FILE: [config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/useradd/02_useradd_open_shadow_failure/config/etc/passwd)
- **Purpose:** Baseline account database fixture.
- **Important symbols/config:** System/service users, `/bin/false` for `Debian-exim`, `nobody` with UID/GID `65534`; no `foo` account.
- **Dependencies:** Username and UID/GID relationships align with `/etc/shadow` and `/etc/group`.
- **Integration role:** Compared post-run to verify no account entry is added when `/etc/shadow` cannot be opened.
- **Risks:** Desynchronization with `/etc/shadow` can create false negatives/positives in failure-path tests.
- **Study notes:** Confirms failure happens before persistent passwd mutation.

### FILE: [config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/useradd/02_useradd_open_shadow_failure/config/etc/shadow)
- **Purpose:** Target file for the injected failure scenario (`useradd: cannot open /etc/shadow`).
- **Important symbols/config:** Standard shadow fields; locked service accounts (`*`), disabled `Debian-exim` (`!`), root has hash and aging fields.
- **Dependencies:** Must map usernames 1:1 with `/etc/passwd`; used by shadow library open/write path.
- **Integration role:** Test injects `open64` failure on `/etc/shadow` with `O_RDWR`, expects exit status `1`, expected stderr, and unchanged system files.
- **Risks:** If fixture content diverges from passwd names, behavior may fail for the wrong reason (consistency/parsing instead of I/O failure).
- **Study notes:** Core of this case is error handling and atomic rollback when shadow DB open fails.

