# Research: sources/base-system/shadow/tests/chroot/groupadd/01_groupadd--root/config_chroot/etc/login.defs

Source group: `group-004692-42f3e3b83379`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config_chroot/etc/group`
- **Purpose:** Seed `/etc/group` fixture for `groupadd --root` chroot test; defines baseline group namespace and occupied GIDs.
- **Important symbols/config:** Standard system groups (`root`, `daemon`, `sudo`, etc.), `users:x:100`, `nogroup:x:65534`, and custom high-ID `myuser:x:424242`.
- **Dependencies:** Must stay consistent with `/etc/gshadow` entries and with primary GIDs referenced in `/etc/passwd`.
- **Integration role:** `groupadd` in chroot uses this file to detect name/GID collisions and to choose next GID (in combination with `login.defs` limits).
- **Risks:** Drift from `gshadow` or `passwd` breaks realism and can cause false test failures; sparse/legacy IDs may mask edge cases around low system GID ranges.
- **Study notes:** This fixture intentionally mixes distro-like defaults with test-specific principals to validate collision handling beyond normal ranges.

## `config_chroot/etc/gshadow`
- **Purpose:** Shadow-group companion fixture for `/etc/group` in chroot test environment.
- **Important symbols/config:** One line per group; mostly locked markers `*`, with some `x` entries (`crontab`, `Debian-exim`, `myuser`), empty admin/member lists.
- **Dependencies:** Must maintain 1:1 group-name parity with `/etc/group`.
- **Integration role:** Ensures `groupadd` updates/checks both visible and shadow group databases as real systems do.
- **Risks:** Any missing or extra group line vs `/etc/group` can trigger inconsistencies unrelated to the behavior under test.
- **Study notes:** Password field variation (`*` vs `x`) is useful for compatibility coverage of mixed legacy states.

## `config_chroot/etc/login.defs`
- **Purpose:** Policy fixture controlling account/group defaults used by shadow tools in chroot tests.
- **Important symbols/config:** `GID_MIN 1000`, `GID_MAX 60000`, `UID_MIN 1000`, `UID_MAX 60000`, `USERGROUPS_ENAB yes`, password-aging and path defaults.
- **Dependencies:** Parsed by shadow utilities (`groupadd`, `useradd`, etc.); interacts with current contents of `/etc/group`.
- **Integration role:** Determines automatic GID allocation boundaries for `groupadd --root`, making test outcomes deterministic.
- **Risks:** If `GID_MIN/MAX` change, expected test GID assignment changes; many comments indicate PAM-obsoleted settings that should not be assumed active.
- **Study notes:** Key signal for this test is allocation range, not authentication policy; most other directives are inert context.

## `config_chroot/etc/passwd`
- **Purpose:** User account fixture for chrooted shadow-tool execution.
- **Important symbols/config:** System users, `myuser:x:424242:424242`, and `testsuite::424243:424243` (empty password field in passwd).
- **Dependencies:** Primary GIDs must exist in `/etc/group`; password truth lives in `/etc/shadow`.
- **Integration role:** Supplies realistic user/group bindings that can affect group-management edge conditions.
- **Risks:** `testsuite` appears in `passwd` but not in `shadow` here, which can be intentional for negative-path coverage but can also create confusing side effects if a test assumes full account completeness.
- **Study notes:** High numeric IDs are deliberate to separate test principals from system ranges.

## `config_chroot/etc/shadow`
- **Purpose:** Password-aging/auth fixture paired with `/etc/passwd`.
- **Important symbols/config:** Real hashes for `root` and `myuser`, locked service accounts (`*`/`!`), common aging tuple `:0:99999:7`.
- **Dependencies:** Username set should track `/etc/passwd`; tools reading account metadata may consult this during related operations.
- **Integration role:** Completes chroot account database realism so shadow suite can run utilities without host contamination.
- **Risks:** Missing `testsuite` entry relative to `/etc/passwd` may intentionally test robustness, but can also confound unrelated failures if command paths require a shadow record.
- **Study notes:** Hash algorithm shown (`$1$`, MD5 crypt) reflects fixture age; this is test data, not security guidance.

