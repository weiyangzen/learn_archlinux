# Research: sources/base-system/shadow/tests/passwd/16_passwd_-S-a_root/config/etc/gshadow

Source group: `group-006881-501fc5dfcab8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/base-system/shadow/tests/passwd/16_passwd_-S-a_root/config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/passwd/16_passwd_-S-a_root/config/etc/group)
- **Purpose:** Fixture `group` database for a `shadow` `passwd` test scenario (`16_passwd_-S-a_root`).
- **Important symbols/config:** Standard `name:x:GID:members` layout; includes core system groups plus test group `foo:x:1000:`.
- **Notable data points:** `root` group is GID `0`; `users` is `100`; `nogroup` is `65534`; all member lists are empty.
- **Dependencies:** Group names/GIDs must stay consistent with `/etc/passwd` primary GIDs and `/etc/gshadow` entries.
- **Integration role:** Provides NSS/group resolution context when `passwd` status logic runs under this test config root.
- **Risks/study notes:** Empty membership fields reduce supplementary-group complexity; good for isolation, but weak for testing membership-dependent edge cases.

## FILE: [sources/base-system/shadow/tests/passwd/16_passwd_-S-a_root/config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/passwd/16_passwd_-S-a_root/config/etc/gshadow)
- **Purpose:** Secure group database paired with `group` fixture for the same test case.
- **Important symbols/config:** `name:passwd:admins:members` format; most groups use `*` (non-usable group password), `crontab` and `Debian-exim` use `x`.
- **Dependencies:** Requires 1:1 group-name alignment with `/etc/group`; parsers may validate presence/order.
- **Integration role:** Ensures `shadow` tools operate with a complete group+gshadow pair rather than missing secure-group metadata.
- **Risks:** `*` vs `x` semantics can affect lock/placeholder interpretation in some tools; inconsistent conventions may create portability-sensitive behavior.
- **Study notes:** Admin/member lists are empty everywhere, matching the minimal-isolation pattern used across this fixture set.

## FILE: [sources/base-system/shadow/tests/passwd/16_passwd_-S-a_root/config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/passwd/16_passwd_-S-a_root/config/etc/passwd)
- **Purpose:** Account identity fixture for `passwd -S -a` behavior under root context.
- **Important symbols/config:** `name:x:UID:GID:GECOS:home:shell`; includes `root`, multiple service accounts, `Debian-exim`, and test user `foo` (`UID/GID 1000`).
- **Notable account traits:** Service users mostly have `/bin/sh`; `Debian-exim` and `foo` use `/bin/false`; `foo` has empty GECOS/home fields.
- **Dependencies:** UID/GID mapping must match `/etc/group`; account names must match `/etc/shadow` for password status output.
- **Integration role:** Supplies the user list that `passwd -S -a` iterates across (or filters from), while status comes from `/etc/shadow`.
- **Risks/study notes:** Sparse/empty user metadata is intentional for test focus, but can hide behavior tied to home/shell/policy checks.

## FILE: [sources/base-system/shadow/tests/passwd/16_passwd_-S-a_root/config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/passwd/16_passwd_-S-a_root/config/etc/shadow)
- **Purpose:** Password-aging/status fixture backing `passwd` status reporting.
- **Important symbols/config:** `name:passwd:lastchg:min:max:warn:inactive:expire:reserved`; root has real hash (`$1$...`, MD5-crypt style), most system users have `*`, `Debian-exim` and `foo` have `!`.
- **Notable status setup:** Mix of hashed, locked, and disabled-style password fields gives coverage for status classification paths.
- **Dependencies:** Must align by username with `/etc/passwd`; aging numbers are interpreted by `shadow` library/tooling during `-S` reporting.
- **Integration role:** Primary source for account password state in this test; likely central to expected `passwd -S -a` output differences per account.
- **Risks/study notes:** Legacy hash format for root may be intentionally deterministic but not modern-security representative; `*` vs `!` may map to different status letters/messages across implementations.

