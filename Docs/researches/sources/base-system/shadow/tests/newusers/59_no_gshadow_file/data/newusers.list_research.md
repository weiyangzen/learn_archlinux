# Research: sources/base-system/shadow/tests/newusers/59_no_gshadow_file/data/newusers.list

Source group: `group-006822-c554a010774a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/shadow/tests/newusers/59_no_gshadow_file/data/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/59_no_gshadow_file/data/group)
- **Purpose:** Fixture for `newusers` test case `59_no_gshadow_file`, representing `/etc/group` content in the no-`gshadow` scenario.
- **Important symbols/config:** Most groups use `x` in password field; test-specific entry is `foo:*:1000:` (GID `1000`, no members, `*` as non-usable group password marker).
- **Dependencies:** Must stay consistent with `passwd` (`foo` primary GID `1000`) and with the test setup that intentionally omits a `gshadow` file.
- **Integration role:** Validates group-side account creation/update behavior when only `group` (no `gshadow`) is available.
- **Risks:** Highly brittle to exact fixture ordering/content; any change to default system group inventory or expected `foo` group password marker can break comparisons.
- **Study notes:** Key cross-check is `foo` UID/GID linkage across `group` and `passwd`.

### [sources/base-system/shadow/tests/newusers/59_no_gshadow_file/data/newusers.list](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/59_no_gshadow_file/data/newusers.list)
- **Purpose:** Batch input to `newusers` with a single user spec.
- **Important symbols/config:** `foo:fooPass2:::User Foo - Gecos Field::/bin/sh` leaves UID, GID, and home fields empty; sets login shell `/bin/sh`; includes cleartext password for hashing.
- **Dependencies:** Parsed by `newusers`; default UID/GID/home/aging behavior comes from tool/runtime defaults (and related config like `login.defs`).
- **Integration role:** Drives all resulting `foo` records in `passwd`, `group`, and `shadow` fixtures.
- **Risks:** Empty fields make behavior default-dependent; plaintext test password can be sensitive if reused outside isolated tests.
- **Study notes:** Compare this one-line spec to resulting `foo` entries to infer default assignment behavior in this test harness.

### [sources/base-system/shadow/tests/newusers/59_no_gshadow_file/data/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/59_no_gshadow_file/data/passwd)
- **Purpose:** Fixture for `/etc/passwd` state including newly managed user `foo`.
- **Important symbols/config:** `foo:x:1000:1000:User Foo - Gecos Field::/bin/sh` uses `x` (password in shadow), UID/GID `1000`, empty home field, shell `/bin/sh`.
- **Dependencies:** Must align with `group` (`foo` GID `1000`) and `shadow` (`foo` password/aging entry).
- **Integration role:** Verifies account metadata (identity, gecos, shell, uid/gid mapping) produced by `newusers` in this test.
- **Risks:** UID/GID expectations may vary if allocator defaults differ; empty-home behavior is implementation-sensitive.
- **Study notes:** Focus on field mapping from `newusers.list` blanks to concrete UID/GID and retained empty home.

### [sources/base-system/shadow/tests/newusers/59_no_gshadow_file/data/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/59_no_gshadow_file/data/shadow)
- **Purpose:** Fixture for `/etc/shadow` password/aging state after processing.
- **Important symbols/config:** `foo:@PASS_DES fooPass2@:@TODAY@:0:99999:7:::` uses test tokens for deterministic password-hash verification and dynamic day stamping; system users mostly `*`; `Debian-exim:!` locked.
- **Dependencies:** Coupled with `passwd` via `foo:x:...`; depends on test harness/token substitution and selected hash method expectations.
- **Integration role:** Confirms password write + aging defaults for `foo` even when no `gshadow` file is present.
- **Risks:** Sensitive to hash-method policy changes (e.g., DES vs other defaults) and to date-token handling at runtime.
- **Study notes:** `@PASS_DES ...@` and `@TODAY@` are the key normalization hooks that make this fixture portable across runs.

