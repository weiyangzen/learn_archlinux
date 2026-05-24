# Research: sources/base-system/shadow/tests/subids/27_usermod_remove_range_all/config/etc/gshadow

Source group: `group-007083-5030be18f9ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/27_usermod_remove_range_all/config/etc/group`
- **Purpose:** Group database fixture for a Shadow test case (`27_usermod_remove_range_all`), defining baseline supplementary-group memberships before `usermod` behavior is exercised.
- **Important symbols/config:** `foo` has primary group entry `foo:x:1000:` and appears in multiple supplementary groups (`adm`, `lp`, `fax`, `floppy`, `users`). System groups are mostly Debian-like defaults.
- **Dependencies:** Must stay consistent with `passwd` (UID/GID identities), `gshadow` (group admin/member metadata), and test expectations for membership preservation while subid ranges are modified.
- **Integration role:** Provides one side of group state validation; test can confirm subid removal does not unintentionally mutate normal UNIX group records.
- **Risks:** `group`/`gshadow` member lists are not perfectly mirrored (e.g., `tty` differs), which may be intentional fixture noise but can cause brittle assertions if tests expect strict parity.
- **Study notes:** Focus on `foo`-related entries; they are the high-signal records for detecting unintended side effects.

### FILE: `sources/base-system/shadow/tests/subids/27_usermod_remove_range_all/config/etc/gshadow`
- **Purpose:** Secure group metadata fixture paired with `group`, including password/admin/member fields for each group.
- **Important symbols/config:** `foo` appears as admin/member in select groups (`disk`, `fax`, `cdrom`, etc.); many groups are locked (`*`), while `crontab` and `Debian-exim` use `x`.
- **Dependencies:** Parsed alongside `group`; consistency rules depend on Shadow tooling behavior and test harness strictness.
- **Integration role:** Lets the test detect whether `usermod` subid operations incorrectly touch privileged group metadata.
- **Risks:** Intentional inconsistencies vs `group` can mask or mimic regressions depending on assertion style.
- **Study notes:** Track whether post-test diffs in `gshadow` are expected at all; for subid-only operations, usually no group metadata change should occur.

### FILE: `sources/base-system/shadow/tests/subids/27_usermod_remove_range_all/config/etc/passwd`
- **Purpose:** User account fixture defining UID/GID map and login shells for baseline system + test user.
- **Important symbols/config:** Target user `foo:x:1000:1000::/home/foo:/bin/false`; primary group ID matches `group` entry `foo:x:1000:`. Most service accounts are standard low UIDs; `nobody` is `65534`.
- **Dependencies:** Must align with `group` (primary GID existence), `shadow` (password-aging records), and subid files (`foo` owner key).
- **Integration role:** Anchors identity resolution for `usermod`; test likely operates on username `foo`.
- **Risks:** If UID/GID or username drift from subuid/subgid ownership keys, subid updates/removals may no-op or affect wrong principal.
- **Study notes:** `foo` has non-login shell and locked password in `shadow`, signaling this is a fixture account for structural tests, not authentication flow.

### FILE: `sources/base-system/shadow/tests/subids/27_usermod_remove_range_all/config/etc/shadow`
- **Purpose:** Password/aging fixture corresponding to `passwd` accounts.
- **Important symbols/config:** `foo:!:` and `Debian-exim:!:` are locked; many system accounts use `*`; root has a legacy hash format (`$1$...`, MD5 crypt style).
- **Dependencies:** Username set must match `passwd`; tooling that rewrites account metadata may touch this file, so stable baseline matters.
- **Integration role:** Control file to ensure subid-removal actions do not spill into password-aging/auth records.
- **Risks:** Presence of realistic hash values in test data can trigger security scanning noise; also, unexpected rewrites of day fields can create false failures.
- **Study notes:** For this test theme (subids), any `shadow` mutation is usually suspicious unless explicitly part of account-modification flags.

### FILE: `sources/base-system/shadow/tests/subids/27_usermod_remove_range_all/config/etc/subgid`
- **Purpose:** Subordinate GID allocation fixture for user namespaces.
- **Important symbols/config:** Single range: `foo:100000:10000` (start 100000, length 10000).
- **Dependencies:** Keyed by username `foo` from `passwd`; semantics coupled with Shadow subid handling in `usermod`.
- **Integration role:** Primary target artifact for “remove range all” behavior; expected to be fully removed or emptied for `foo` depending on harness conventions.
- **Risks:** Off-by-one or partial-delete logic bugs are likely here; single-range fixture is good for clear pass/fail but weak for multi-range edge coverage.
- **Study notes:** Verify whether test asserts file absence of `foo` line vs zero-length representation; Shadow tests vary by command mode.

### FILE: `sources/base-system/shadow/tests/subids/27_usermod_remove_range_all/config/etc/subuid`
- **Purpose:** Subordinate UID allocation fixture parallel to `subgid`.
- **Important symbols/config:** Single range: `foo:100000:10000`.
- **Dependencies:** Same identity coupling to `foo` in `passwd`; often updated in tandem with `subgid` by `usermod` subid options.
- **Integration role:** Co-target with `subgid` for full-range removal scenario; validates UID-side behavior symmetry.
- **Risks:** Divergence between `subuid` and `subgid` handling can expose asymmetric implementation bugs; test should compare both outputs.
- **Study notes:** Because both files start identical, this case is useful for spotting inconsistent code paths between UID and GID subid removal logic.

