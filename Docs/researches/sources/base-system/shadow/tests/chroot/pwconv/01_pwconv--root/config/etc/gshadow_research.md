# Research: sources/base-system/shadow/tests/chroot/pwconv/01_pwconv--root/config/etc/gshadow

Source group: `group-004735-45f5e3fea25d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chroot/pwconv/01_pwconv--root/config/etc/group`
- **Purpose:** Test fixture for `/etc/group` inside a chrooted `pwconv` test case (`01_pwconv--root`), providing baseline group database content.
- **Important symbols/configuration:**
  - Format: `group_name:password_field:GID:members`.
  - Most password fields are `x` (group passwords expected in `gshadow`).
  - Includes standard system groups (`root`, `daemon`, `shadow`, `nogroup`) and Debian-specific entries (`crontab`, `Debian-exim`).
  - Fixed GID assignments (e.g., `root`=0, `users`=100, `nogroup`=65534).
- **Dependencies & integration role:**
  - Must align with `gshadow` group names.
  - Interacts with `passwd` primary GIDs (4th field in `passwd` should map to valid group IDs here).
  - Used indirectly by account-management tools under test in chroot.
- **Risks:**
  - Inconsistency risk if group names/GIDs drift from `gshadow` or `passwd`.
  - Distribution-specific assumptions (Debian-like group set) may reduce portability.
- **Study notes:** Verify one-to-one group name parity with `gshadow`, and check whether test asserts exact group ordering or only semantic consistency.

### FILE: `sources/base-system/shadow/tests/chroot/pwconv/01_pwconv--root/config/etc/gshadow`
- **Purpose:** Secure group database fixture paired with `group` for the same `pwconv` chroot test.
- **Important symbols/configuration:**
  - Format: `group_name:passwd:admins:members`.
  - Most entries use `*` (locked/no valid group password).
  - `crontab` and `Debian-exim` use `x` in password field, unlike most others.
- **Dependencies & integration role:**
  - Should mirror `group` names exactly; this fixture does.
  - Provides shadowed group-password side of `group:x` entries.
- **Risks:**
  - Mixed use of `*` and `x` can be semantically significant for tooling; tests may depend on this distinction.
  - Empty admin/member fields everywhere may skip edge cases around group administrators.
- **Study notes:** Useful to inspect whether `pwconv` path under test reads/modifies `gshadow` at all or just expects it to be coherent.

### FILE: `sources/base-system/shadow/tests/chroot/pwconv/01_pwconv--root/config/etc/passwd`
- **Purpose:** Primary account database fixture for the `pwconv` root/chroot test.
- **Important symbols/configuration:**
  - Format: `user:passwd:UID:GID:GECOS:home:shell`.
  - Password field is `x` for all users (shadow passwords expected in `/etc/shadow`).
  - Includes root and standard system/service users; notable shells include `/bin/false` (`Debian-exim`) and `/bin/sync` (`sync`).
  - Uses high-UID nobody account (`65534`).
- **Dependencies & integration role:**
  - Usernames must correspond to `shadow` entries; this fixture appears aligned.
  - GIDs reference entries in `group` (e.g., `root:0`, `www-data:33`, `nobody:65534`).
  - Core input for `pwconv` behavior (conversion/consistency logic between `passwd` and `shadow`).
- **Risks:**
  - Missing users compared to full distro passwd is intentional but may hide edge behavior.
  - If tests assume strict field values, small fixture edits can cause broad failures.
- **Study notes:** Focus on how `pwconv` handles already-shadowed accounts (`x` present) versus absent/mismatched shadow entries in related test variants.

### FILE: `sources/base-system/shadow/tests/chroot/pwconv/01_pwconv--root/config/etc/shadow`
- **Purpose:** Shadow password database fixture paired with `passwd` in this test.
- **Important symbols/configuration:**
  - Format: `user:hash_or_marker:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has an actual hash (`$1$...`, MD5-crypt style).
  - Most system accounts use `*` (locked/non-login), while `Debian-exim` uses `!` (explicitly locked).
  - Aging values are fixed (`12977`/`12991`, `0:99999:7` pattern).
- **Dependencies & integration role:**
  - Must stay synchronized with usernames in `passwd`.
  - Serves as expected shadow-side state for `pwconv` root execution tests.
- **Risks:**
  - Hardcoded day counts can make tests brittle if logic depends on current date semantics.
  - Legacy hash format for `root` may be intentional for compatibility tests but not modern policy.
- **Study notes:** Check whether test assertions are value-exact (hash/aging fields) or structural (entry presence, lock markers).

