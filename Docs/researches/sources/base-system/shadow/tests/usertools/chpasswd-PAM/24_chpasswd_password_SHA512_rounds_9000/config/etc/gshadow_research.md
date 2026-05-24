# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/24_chpasswd_password_SHA512_rounds_9000/config/etc/gshadow

Source group: `group-007639-3fa401e60673`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
- **Purpose:** Baseline group database fixture for the `chpasswd-PAM` test case under `24_chpasswd_password_SHA512_rounds_9000`.
- **Important symbols/config:** Standard `/etc/group` format `name:x:GID:members`; mostly empty member lists; system groups plus `crontab` (GID 101) and `Debian-exim` (GID 102).
- **Dependencies:** Must stay consistent with GIDs referenced in [`passwd`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/chpasswd-PAM/24_chpasswd_password_SHA512_rounds_9000/config/etc/passwd ).
- **Integration role:** Provides group resolution context while password-change tooling runs (PAM/shadow utilities often assume coherent account DB files).
- **Risks:** GID drift vs `passwd`, missing expected groups, or accidental member edits can cause test noise unrelated to password hashing behavior.
- **Study notes:** This file appears intentionally “minimal-realistic Debian-like” rather than custom to one user flow.

## `config/etc/gshadow`
- **Purpose:** Shadowed group-password/administration companion for `group`.
- **Important symbols/config:** Format `group:passwd:admins:members`; mostly `*` (locked/no group password), with `crontab` and `Debian-exim` using `x`.
- **Dependencies:** Name/order should align with [`group`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/chpasswd-PAM/24_chpasswd_password_SHA512_rounds_9000/config/etc/group ) entries.
- **Integration role:** Ensures shadow-group semantics are present so group-related lookups/validation don’t fail in test environment.
- **Risks:** Desync with `group` can trigger auth/account-management errors that mask `chpasswd` behavior.
- **Study notes:** No explicit group admins/members are set, keeping test focus away from group management logic.

## `config/etc/passwd`
- **Purpose:** Baseline account identity database for the test fixture.
- **Important symbols/config:** Standard `name:x:UID:GID:GECOS:home:shell`; only system/service users plus `root`; no regular interactive non-root user; many `/bin/sh`, one `/bin/false` (`Debian-exim`).
- **Dependencies:** UID/GID mappings rely on [`group`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/chpasswd-PAM/24_chpasswd_password_SHA512_rounds_9000/config/etc/group ); password state delegated to [`shadow`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/chpasswd-PAM/24_chpasswd_password_SHA512_rounds_9000/config/etc/shadow ) via `x`.
- **Integration role:** Supplies account records that `chpasswd` targets when updating password hashes through PAM.
- **Risks:** Missing target user, UID/GID mismatch, or shell/home anomalies can break test setup before hash-policy assertions run.
- **Study notes:** Fixture is service-account heavy, suggesting password-change checks likely target specific known entries (commonly `root` in such fixtures).

## `config/etc/shadow`
- **Purpose:** Initial password-aging and hash store used by the `chpasswd` SHA512-rounds scenario.
- **Important symbols/config:** `root` has a real hash (`$1$...`, MD5-crypt style), most others `*` (locked), `Debian-exim` is `!` (disabled); aging fields mostly `12977/12991:0:99999:7`.
- **Dependencies:** Must correspond 1:1 with usernames in [`passwd`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/chpasswd-PAM/24_chpasswd_password_SHA512_rounds_9000/config/etc/passwd ); PAM + `chpasswd` read/write here.
- **Integration role:** Core verification surface for this test; expected post-run change (inferred from directory name) is a SHA512 hash with explicit rounds (typically `$6$rounds=9000$...`) for updated account(s).
- **Risks:** Preexisting non-SHA512 root hash is intentional baseline but can confuse reviewers; line-format or permission mistakes would invalidate auth-tool behavior.
- **Study notes:** The contrast between current `$1$` root hash and test name strongly indicates the test validates migration/output format after `chpasswd` execution.

