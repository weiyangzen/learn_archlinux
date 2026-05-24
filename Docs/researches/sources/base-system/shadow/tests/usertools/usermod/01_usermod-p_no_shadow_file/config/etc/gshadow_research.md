# Research: sources/base-system/shadow/tests/usertools/usermod/01_usermod-p_no_shadow_file/config/etc/gshadow

Source group: `group-008018-ff548e0d5d32`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/01_usermod-p_no_shadow_file/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for a `usermod` test scenario (`-p` with “no shadow file” context from directory name).
- **Important symbols/configuration:** Standard system groups plus test user/group `foo` (`gid=1000`), and seeded memberships for `foo`/`root` across groups (`adm`, `lp`, `fax`, `floppy`, `users`).
- **Dependencies:** Parsed by `usermod`/shadow-utils group-handling code and NSS `files` backend semantics.
- **Integration role:** Provides canonical group membership state that companion `gshadow` and account files can be checked against before/after mutation.
- **Risks:** Membership mismatches versus `gshadow` are present (likely intentional for test stress); hard-coded Debian-style groups may reduce portability if reused outside this harness.
- **Study notes:** Track whether `usermod -p` touches group data unexpectedly; compare post-run group/gshadow consistency rules in shadow-utils tests.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/01_usermod-p_no_shadow_file/config/etc/gshadow`
- **Purpose:** Secure-group counterpart fixture to `/etc/group`.
- **Important symbols/configuration:** Most entries use `*` (no usable group password), some use `x` (`crontab`, `Debian-exim`), admin/member fields populated for select groups (`sys`, `adm`, `fax`, `cdrom`, `floppy`).
- **Dependencies:** `gshadow` parsing/serialization logic in shadow-utils; consistency expectations with `/etc/group`.
- **Integration role:** Lets the test validate behavior when group secure metadata exists alongside user password edits.
- **Risks:** Deliberate divergence from `/etc/group` (e.g., `tty` has `foo` here but empty in group) can hide accidental rewrites if assertions are weak.
- **Study notes:** Check whether the test expects strict sync or preserved divergence after `usermod -p`; verify handling of `*` vs `x` in group password field.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/01_usermod-p_no_shadow_file/config/etc/passwd`
- **Purpose:** Primary account database fixture with a non-system test user `foo`.
- **Important symbols/configuration:** `foo:blahblahblah:1000:1000::/home/foo:/bin/false` stores a password-like value directly in passwd field (not `x`), while system users mostly use `x`.
- **Dependencies:** `usermod -p` behavior for updating passwd/shadow depending on shadow availability/config; libc passwd format parsing.
- **Integration role:** Core input for testing password-field mutation path; `foo` is the mutation target candidate.
- **Risks:** Mixed model (`x` for most, direct hash/string for `foo`) can produce branch-specific behavior; shell `/bin/false` prevents login-based validation paths.
- **Study notes:** Confirm whether expected result is passwd-field replacement for `foo` when shadow is unavailable; inspect test oracle for exact hash placement.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/01_usermod-p_no_shadow_file/config/etc/shadow`
- **Purpose:** Shadow credential fixture, even though case name suggests a “no shadow file” test (likely removed/ignored during execution phase).
- **Important symbols/configuration:** System entries mostly locked (`*`), `Debian-exim` and `foo` use `!` (locked), aging fields set (`lastchg=12977/12991`, `min=0`, `max=99999`, `warn=7`).
- **Dependencies:** Shadow file presence/absence logic in `usermod`; lock marker semantics (`!`, `*`), aging parser.
- **Integration role:** Acts as baseline artifact for setup/transition; likely used to verify behavior when shadow is intentionally missing or bypassed in test steps.
- **Risks:** Directory name vs file presence can mislead maintenance; if harness fails to remove/rename shadow correctly, test may exercise wrong code path.
- **Study notes:** Inspect test driver/setup for explicit shadow deletion/renaming; verify assertions distinguish passwd update path from shadow update path.

