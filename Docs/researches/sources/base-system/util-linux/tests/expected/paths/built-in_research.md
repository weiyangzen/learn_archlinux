# Research: sources/base-system/util-linux/tests/expected/paths/built-in

Source group: `group-009364-6a4cdf242716`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/util-linux/tests/expected/paths/built-in`

**Purpose**
- Golden/fixture output for a util-linux test that validates compiled-in default path macros.
- Encodes expected names and values for `_PATH_*` constants (login files, passwd/group files, mount tables, procfs files, device symlink dirs, default `PATH` values).

**Important Symbols / Configuration**
- User/root default executable search paths:
  - `_PATH_DEFPATH`
  - `_PATH_DEFPATH_ROOT`
- Auth/account files:
  - `_PATH_PASSWD`, `_PATH_GROUP`, `_PATH_GSHADOW`, `_PATH_SHADOW_PASSWD`
- Login/session files:
  - `_PATH_LOGIN`, `_PATH_HUSHLOGIN`, `_PATH_NOLOGIN`, `_PATH_MOTDFILE`, `_PATH_MAILDIR`
- Filesystem/mount/proc paths:
  - `_PATH_MNTTAB`, `_PATH_MOUNTED`, `_PATH_FILESYSTEMS`, `_PATH_PROC_SWAPS`, `_PATH_PROC_FILESYSTEMS`
- Device discovery helpers:
  - `_PATH_DEV_LOOP`, `_PATH_DEV_BYLABEL`, `_PATH_DEV_BYUUID`
- Dictionary paths:
  - `_PATH_WORDS`, `_PATH_WORDS_ALT`

**Dependencies**
- Depends on util-linux path macro definitions (typically from internal/installed pathnames headers at build time).
- Consumed by the test harness as expected stdout/text for comparison.

**Integration Role**
- Acts as a regression guard for distro/build configuration changes affecting canonical system paths.
- Helps ensure util-linux utilities/tests agree on Linux filesystem layout assumptions.

**Risks**
- Environment drift: if build-time path defaults change legitimately, this fixture can fail tests until updated.
- Distro variance: nonstandard layouts may require patched expectations.
- Legacy path assumptions (`/etc/mtab`, dictionary locations) can age and produce brittle assertions.

**Study Notes**
- Treat this file as expected test data, not runtime logic.
- When failures occur, compare against current path macro sources first, then decide whether the fixture or build config is wrong.
- Pay attention to root vs non-root path differences; they are intentional and security-relevant.

