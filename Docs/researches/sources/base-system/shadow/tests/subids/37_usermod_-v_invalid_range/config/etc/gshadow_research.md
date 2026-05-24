# Research: sources/base-system/shadow/tests/subids/37_usermod_-v_invalid_range/config/etc/gshadow

Source group: `group-007123-12c7debf7371`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/shadow/tests/subids/37_usermod_-v_invalid_range/config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/37_usermod_-v_invalid_range/config/etc/group)
- **Purpose:** Group database fixture for a `shadow` subids/usermod test sandbox.
- **Important symbols/configuration:** Defines standard system groups plus `foo:x:1000:`; user `foo` appears in several supplemental groups (`adm`, `lp`, `fax`, `floppy`, `users`).
- **Dependencies:** Must align with [`passwd`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/37_usermod_-v_invalid_range/config/etc/passwd) primary/supplementary identity expectations and with [`gshadow`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/37_usermod_-v_invalid_range/config/etc/gshadow) membership/admin metadata.
- **Integration role:** Provides baseline group state before `usermod` operations that may touch account/subid-related state.
- **Risks:** Some memberships differ from `gshadow` entries, so behavior may depend on which file the code path trusts first.

### [sources/base-system/shadow/tests/subids/37_usermod_-v_invalid_range/config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/37_usermod_-v_invalid_range/config/etc/gshadow)
- **Purpose:** Secure group metadata fixture (password/admin/member lists) paired with `group`.
- **Important symbols/configuration:** Mostly `*` locked passwords; selected groups give `foo` admin/member rights (for example `fax`, `cdrom`, `disk` admin).
- **Dependencies:** Semantic companion to [`group`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/37_usermod_-v_invalid_range/config/etc/group); parser consistency matters when both files disagree.
- **Integration role:** Exercises `shadow` tooling behavior where admin/member fields exist independently from plain `/etc/group`.
- **Risks:** Membership/admin mismatches vs `group` can create non-obvious test outcomes if tools reconcile files differently.

### [sources/base-system/shadow/tests/subids/37_usermod_-v_invalid_range/config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/37_usermod_-v_invalid_range/config/etc/passwd)
- **Purpose:** Account identity fixture for the test environment.
- **Important symbols/configuration:** Target user `foo:x:1000:1000::/home/foo:/bin/false`; includes typical Debian-like system accounts and `Debian-exim`.
- **Dependencies:** UID/GID linkage depends on [`group`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/37_usermod_-v_invalid_range/config/etc/group); password state is split to [`shadow`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/37_usermod_-v_invalid_range/config/etc/shadow).
- **Integration role:** Supplies canonical user object that `usermod` and subid logic target.
- **Risks:** Non-login shell (`/bin/false`) for `foo` may affect tests that accidentally rely on interactive behavior.

### [sources/base-system/shadow/tests/subids/37_usermod_-v_invalid_range/config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/37_usermod_-v_invalid_range/config/etc/shadow)
- **Purpose:** Password-aging/authentication fixture paired with `passwd`.
- **Important symbols/configuration:** `foo:!` and `Debian-exim:!` are locked; most system users use `*`; root has a hash. Aging fields are populated uniformly (`0:99999:7` pattern).
- **Dependencies:** Must match account names in [`passwd`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/37_usermod_-v_invalid_range/config/etc/passwd).
- **Integration role:** Keeps auth state explicit while subid/usermod logic is tested in the same synthetic `/etc`.
- **Risks:** Locked accounts reduce accidental auth side effects, but parser/validation still must handle mixed markers (`*`, `!`, hash).

### [sources/base-system/shadow/tests/subids/37_usermod_-v_invalid_range/config/etc/subgid](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/37_usermod_-v_invalid_range/config/etc/subgid)
- **Purpose:** Initial subordinate GID allocation fixture.
- **Important symbols/configuration:** Single range for `foo`: `100000:10000`.
- **Dependencies:** Relevant to subid-aware `usermod` code paths and name resolution via [`passwd`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/37_usermod_-v_invalid_range/config/etc/passwd).
- **Integration role:** Baseline subgid state likely used to validate add/replace/range-check behavior.
- **Risks:** Only one range here, unlike `subuid`; asymmetry can expose code that incorrectly assumes parity.

### [sources/base-system/shadow/tests/subids/37_usermod_-v_invalid_range/config/etc/subuid](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/37_usermod_-v_invalid_range/config/etc/subuid)
- **Purpose:** Initial subordinate UID allocation fixture for invalid-range testing.
- **Important symbols/configuration:** Two existing non-overlapping ranges for `foo`: `100000:10000` and `200000:10000`.
- **Dependencies:** Consumed by subid parsing/validation logic in `usermod` (`-v` in this test name strongly suggests subuid-range handling).
- **Integration role:** Pre-seeded multi-range state makes it possible to test invalid insertion/replacement cases against existing allocations.
- **Risks:** Multi-line same-owner entries are easy to mishandle (dedup, ordering, overlap checks, partial-update bugs).

**Study notes:** Without the test driver script, the most reliable inference is that this fixture intentionally combines realistic account databases plus pre-existing subid ranges to stress `usermod` range validation and file-coherency behavior.

