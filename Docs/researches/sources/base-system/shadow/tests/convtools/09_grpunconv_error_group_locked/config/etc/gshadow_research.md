# Research: sources/base-system/shadow/tests/convtools/09_grpunconv_error_group_locked/config/etc/gshadow

Source group: `group-005053-a220f51aa436`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/shadow/tests/convtools/09_grpunconv_error_group_locked/config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/convtools/09_grpunconv_error_group_locked/config/etc/group)
- **Purpose:** Primary group database fixture used before running `grpunconv` in a lock-failure scenario.
- **Important symbols/config:** Contains many system groups plus a crafted entry `foo:$1$foogroupPassword:1000:` (hashed password stored in `/etc/group`, which is legacy/insecure style). `users:x:100:foo` references member `foo`.
- **Dependencies:** Must align with `gshadow` group-name set; interacts with `grpunconv` logic that would normally migrate group passwords into `/etc/gshadow`.
- **Integration role:** Core trigger input for this test case (`config.txt`: “group foo with a password, not in gshadow”), but conversion is expected to abort due to `/etc/group.lock`.
- **Risks:** If this file changes (e.g., remove `foo` password or alter IDs), test may stop validating the intended precondition.
- **Study notes:** The deliberate mismatch (`foo` in `group`, absent in `gshadow`) is present but should remain untouched because lock handling fails early.

### [sources/base-system/shadow/tests/convtools/09_grpunconv_error_group_locked/config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/convtools/09_grpunconv_error_group_locked/config/etc/gshadow)
- **Purpose:** Shadow group database baseline for verifying no write occurs when lock acquisition fails.
- **Important symbols/config:** System groups mostly use `*` (disabled password). `crontab` and `Debian-exim` use `x`. No `foo` entry exists.
- **Dependencies:** Paired with `/etc/group`; `grpunconv` would normally ensure password-bearing groups are represented here.
- **Integration role:** Confirms failed run leaves `gshadow` byte-for-byte unchanged.
- **Risks:** Adding `foo` here or normalizing password markers could invalidate the mismatch condition this scenario documents.
- **Study notes:** Absence of `foo` is intentional context, but not exercised to mutation because lock failure short-circuits conversion.

### [sources/base-system/shadow/tests/convtools/09_grpunconv_error_group_locked/config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/convtools/09_grpunconv_error_group_locked/config/etc/passwd)
- **Purpose:** Stable account database fixture used as an invariant check.
- **Important symbols/config:** Standard system/service users; no `foo` user account.
- **Dependencies:** Cross-checked against `/etc/shadow` entries by username.
- **Integration role:** Defensive regression guard: `grpunconv` failure must not touch unrelated identity files.
- **Risks:** Divergence from paired `shadow` names can cause unrelated test failures.
- **Study notes:** Inclusion here is about “no side effects,” not about group-conversion semantics directly.

### [sources/base-system/shadow/tests/convtools/09_grpunconv_error_group_locked/config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/convtools/09_grpunconv_error_group_locked/config/etc/shadow)
- **Purpose:** Password-shadow baseline for non-modification verification.
- **Important symbols/config:** Typical locked/system passwords (`*`), root hash present, `Debian-exim` locked with `!`.
- **Dependencies:** Should correspond to `/etc/passwd` user list.
- **Integration role:** Ensures lock-related `grpunconv` failure does not alter authentication data outside group files.
- **Risks:** Any accidental edits can mask or confound interpretation of conversion-tool side effects.
- **Study notes:** This file is mostly a control in this test, not a direct input to group password migration logic.

