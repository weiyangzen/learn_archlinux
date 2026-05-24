# Research: sources/base-system/shadow/tests/subids/28_usermod_remove_range_partial_begin/config/etc/gshadow

Source group: `group-007087-cd9713240b50`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/subids/28_usermod_remove_range_partial_begin/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for a Shadow test case focused on `usermod` + subordinate ID handling.
- **Important symbols/config:** User `foo` exists with primary group `foo:x:1000:` and is listed in supplemental groups (`adm`, `lp`, `fax`, `floppy`, `users`).
- **Dependencies:** Must stay coherent with `/etc/passwd` (UID/GID ownership) and ideally with `/etc/gshadow` membership/admin fields.
- **Integration role:** Provides group-state context so the subid operation is tested in a realistic account database, not in isolation.
- **Risks:** Group/gshadow drift can create false positives/negatives if test assertions assume strict sync.
- **Study notes:** Track whether `usermod` in this scenario should touch only subid files or also normalize group metadata.

## `sources/base-system/shadow/tests/subids/28_usermod_remove_range_partial_begin/config/etc/gshadow`
- **Purpose:** Secure group metadata fixture paired with `/etc/group`.
- **Important symbols/config:** Many groups use `*` (locked group password); `foo` appears in admin/member positions for some groups (`disk`, `fax`, `cdrom`, `floppy`), not always matching `/etc/group`.
- **Dependencies:** Semantic pair with `/etc/group`; tooling may compare both for consistency or intentionally tolerate mismatch.
- **Integration role:** Ensures test environment includes full group database surface that `usermod` might read.
- **Risks:** Intentional inconsistencies can obscure whether failures come from subid logic vs account-db validation.
- **Study notes:** Check test harness expectations for strict group/gshadow parity before interpreting failures.

## `sources/base-system/shadow/tests/subids/28_usermod_remove_range_partial_begin/config/etc/passwd`
- **Purpose:** Core account fixture including target user `foo`.
- **Important symbols/config:** `foo:x:1000:1000::/home/foo:/bin/false`; system accounts present with conventional low UIDs.
- **Dependencies:** `foo` maps to `/etc/shadow` entry and group `foo` GID 1000 in `/etc/group`.
- **Integration role:** Anchors identity used by subuid/subgid entries (`foo:...`), letting `usermod` resolve account name reliably.
- **Risks:** If UID/GID or username diverges from subid files, subid mutation behavior may change or fail.
- **Study notes:** This file likely should remain unchanged by a “remove subid range” operation; verify as a non-regression.

## `sources/base-system/shadow/tests/subids/28_usermod_remove_range_partial_begin/config/etc/shadow`
- **Purpose:** Password-aging/authentication fixture paired with `/etc/passwd`.
- **Important symbols/config:** `foo:!:` (locked password), standard aging values (`12977:0:99999:7`); `root` has hash, many system users `*`.
- **Dependencies:** One-to-one account linkage with `/etc/passwd`.
- **Integration role:** Completes valid login database so `usermod` runs under realistic shadow-managed account state.
- **Risks:** Shadow/passwd mismatch can break account resolution before subid logic is reached.
- **Study notes:** For this test theme, expect no intended mutation here; useful as a control file.

## `sources/base-system/shadow/tests/subids/28_usermod_remove_range_partial_begin/config/etc/subgid`
- **Purpose:** Target subordinate GID allocation fixture for `foo`.
- **Important symbols/config:** Two ranges: `foo:100000:10000` and `foo:200000:10000`.
- **Dependencies:** Consumed by Shadow subid logic (`usermod` subgid operations), tied to valid `foo` account in passwd.
- **Integration role:** Primary data under test for “remove range partial begin” behavior.
- **Risks:** Boundary math bugs (off-by-one, overlap handling, partial-trim semantics) are most likely to surface here.
- **Study notes:** Key check is how first range is transformed when deletion starts at range beginning but does not remove entire range.

## `sources/base-system/shadow/tests/subids/28_usermod_remove_range_partial_begin/config/etc/subuid`
- **Purpose:** Subordinate UID allocation fixture mirroring `subgid`.
- **Important symbols/config:** Same two ranges for `foo`: `100000:10000`, `200000:10000`.
- **Dependencies:** Same identity dependency on `/etc/passwd`; operated on by subuid management path in `usermod`.
- **Integration role:** Parallel validation surface to ensure UID-side behavior matches GID-side behavior.
- **Risks:** Divergent implementation between subuid/subgid paths can cause asymmetric outcomes.
- **Study notes:** Compare expected post-operation state of `subuid` and `subgid` to detect path-specific regressions.

