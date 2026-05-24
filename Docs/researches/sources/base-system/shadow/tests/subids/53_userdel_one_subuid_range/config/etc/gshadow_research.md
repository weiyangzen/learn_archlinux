# Research: sources/base-system/shadow/tests/subids/53_userdel_one_subuid_range/config/etc/gshadow

Source group: `group-007187-25ce4de0d268`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/53_userdel_one_subuid_range/config/etc/group`
- **Purpose:** Group database fixture for a `shadow` test case focused on `userdel` behavior when subid mappings exist.
- **Important symbols/config:** Standard system groups plus test user/group `foo` (`GID 1000`); memberships intentionally include `foo` in several supplementary groups (`adm`, `lp`, `fax`, `floppy`, `users`) to ensure account deletion does not wrongly damage unrelated group entries.
- **Dependencies:** Must stay consistent with [`passwd`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/53_userdel_one_subuid_range/config/etc/passwd) (`foo` UID/GID) and [`gshadow`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/53_userdel_one_subuid_range/config/etc/gshadow) group names.
- **Integration role:** Input state consumed by test harness before invoking `userdel`; expected post-state likely validates removal of `foo` account artifacts while preserving non-target groups.
- **Risks:** Any mismatch between `group` and `gshadow` can make failures ambiguous (auth DB inconsistency vs. subid logic).
- **Study notes:** Presence of both `users:x:100:foo` and `foo:x:1000:` suggests test coverage for primary group vs supplementary membership side effects.

### `sources/base-system/shadow/tests/subids/53_userdel_one_subuid_range/config/etc/gshadow`
- **Purpose:** Secure group database companion to `group` fixture.
- **Important symbols/config:** Mirrors group set; includes admin/member fields where `foo` appears (for example `adm`, `tty`, `fax`, `cdrom`, `floppy`), and locked passwords (`*`) for most groups.
- **Dependencies:** Must remain name-aligned with [`group`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/53_userdel_one_subuid_range/config/etc/group); semantic alignment of memberships is relevant for cleanup checks.
- **Integration role:** Ensures `userdel` path handles both classic and shadowed group membership metadata.
- **Risks:** Divergent membership from `group` (already visible in places, e.g. `tty`) can be intentional fuzzing or accidental drift; without expected-output file, intent is uncertain.
- **Study notes:** `crontab`/`Debian-exim` use `x` instead of `*`, which may intentionally model real distro variance.

### `sources/base-system/shadow/tests/subids/53_userdel_one_subuid_range/config/etc/passwd`
- **Purpose:** Account fixture defining login identities for test execution.
- **Important symbols/config:** Target user `foo:x:1000:1000::/home/foo:/bin/false`; mostly Debian-like system accounts; primary group for `foo` matches group file (`1000`).
- **Dependencies:** Coupled with [`shadow`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/53_userdel_one_subuid_range/config/etc/shadow), [`group`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/53_userdel_one_subuid_range/config/etc/group), and especially [`subuid`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/53_userdel_one_subuid_range/config/etc/subuid).
- **Integration role:** Provides the principal account that `userdel` will delete; subid cleanup behavior should key off username `foo`.
- **Risks:** If test framework matches by UID instead of name in some paths, changing UID/GID could invalidate assertions.
- **Study notes:** `foo` has non-login shell and locked password, emphasizing this is a metadata cleanup test, not authentication behavior.

### `sources/base-system/shadow/tests/subids/53_userdel_one_subuid_range/config/etc/shadow`
- **Purpose:** Password-aging fixture matching `passwd` identities.
- **Important symbols/config:** `foo:!` and `Debian-exim:!` are locked; others mostly `*`; includes aging fields (`12977`, `99999`, etc.) but likely incidental.
- **Dependencies:** Username set must match [`passwd`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/53_userdel_one_subuid_range/config/etc/passwd).
- **Integration role:** Enables realistic full-account deletion path that edits both passwd/shadow-class databases.
- **Risks:** If deletion assertions include exact shadow line counts/order, adding/removing accounts can cause false negatives unrelated to subuid logic.
- **Study notes:** No obvious password-policy edge cases; file mainly supports completeness of NSS/shadow state.

### `sources/base-system/shadow/tests/subids/53_userdel_one_subuid_range/config/etc/subgid`
- **Purpose:** Subordinate GID mapping fixture.
- **Important symbols/config:** Empty file (no ranges defined).
- **Dependencies:** Interacts conceptually with `userdel` subid cleanup logic and [`subuid`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/53_userdel_one_subuid_range/config/etc/subuid).
- **Integration role:** Narrows scenario to “one subuid range only” (as test directory name states), isolating cleanup behavior to UID mappings.
- **Risks:** Empty vs missing file may be treated differently by some code paths; here it is present-and-empty.
- **Study notes:** Important control variable: confirms test is not simultaneously validating subgid deletion.

### `sources/base-system/shadow/tests/subids/53_userdel_one_subuid_range/config/etc/subuid`
- **Purpose:** Core subid fixture under test.
- **Important symbols/config:** Single mapping `foo:100000:10000` (owner `foo`, start `100000`, count `10000`).
- **Dependencies:** Must correspond to existing account `foo` in [`passwd`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/53_userdel_one_subuid_range/config/etc/passwd).
- **Integration role:** Primary assertion target: after deleting `foo`, this line should be removed/updated according to `userdel` subid policy.
- **Risks:** If parser behavior differs for whitespace/comments/multiple ranges, this minimal fixture may not catch broader regressions.
- **Study notes:** Single-range setup is ideal for deterministic before/after diffing and isolating “exactly one entry removed” semantics.

