# Research: sources/base-system/shadow/tests/failures/pwck/08_pwck_sort_shadow_rename_failure/config/etc/gshadow

Source group: `group-005430-ccaa796cc8e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/pwck/08_pwck_sort_shadow_rename_failure/config/etc/group`
- Purpose: Fixture for `/etc/group` used by a `pwck` failure-path test (`sort_shadow_rename_failure`).
- Important symbols/configuration: Classic 4-field group format `name:passwd:GID:members`; mostly system groups plus `foo:x:1000:foo`; mixed password markers (`x`).
- Dependencies: Must stay consistent with [`gshadow`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/pwck/08_pwck_sort_shadow_rename_failure/config/etc/gshadow) group names and with primary GIDs referenced in [`passwd`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/pwck/08_pwck_sort_shadow_rename_failure/config/etc/passwd).
- Integration role: Provides group namespace context while `pwck` operates on passwd/shadow data; likely part of full synthetic `/etc` tree for deterministic checks.
- Risks: Ordering is nontrivial (not purely lexical/numeric), so tests may implicitly depend on parser/write ordering behavior; distro-specific account set can make portability brittle.
- Study notes: Confirm whether the test asserts on exact rewritten ordering or only on failure/exit status.

## FILE: `sources/base-system/shadow/tests/failures/pwck/08_pwck_sort_shadow_rename_failure/config/etc/gshadow`
- Purpose: Companion secure group database fixture.
- Important symbols/configuration: 4-field gshadow format `group:passwd:admins:members`; most entries `*` (no direct group password), some `x` (`crontab`, `Debian-exim`), and `foo:*::foo`.
- Dependencies: Name alignment with [`group`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/pwck/08_pwck_sort_shadow_rename_failure/config/etc/group) is critical for consistency checks.
- Integration role: Lets test environment emulate real paired `group`/`gshadow` files even if target command is `pwck`.
- Risks: Any name drift between group/gshadow will change failure mode and may mask the intended rename-failure path.
- Study notes: Check whether harness runs any pre/post consistency tool (`grpck`) or only uses this as background state.

## FILE: `sources/base-system/shadow/tests/failures/pwck/08_pwck_sort_shadow_rename_failure/config/etc/passwd`
- Purpose: Primary account database input for `pwck`.
- Important symbols/configuration: Standard 7-field passwd lines; includes system users and `foo:x:1000:1000::/home/foo:/bin/false`; service shells mostly `/bin/sh`, disabled logins via `/bin/false`.
- Dependencies: Usernames must map to [`shadow`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/pwck/08_pwck_sort_shadow_rename_failure/config/etc/shadow); primary GIDs should exist in [`group`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/pwck/08_pwck_sort_shadow_rename_failure/config/etc/group).
- Integration role: Core file `pwck` validates; likely candidate for sort/rewrite-related behavior in this test family.
- Risks: Historical/system-account assumptions (UID/GID layout) may differ across environments if not fully isolated by harness.
- Study notes: Verify whether expected behavior depends on preserving original user order versus sorted output.

## FILE: `sources/base-system/shadow/tests/failures/pwck/08_pwck_sort_shadow_rename_failure/config/etc/shadow`
- Purpose: Secure password-aging companion to passwd; central to `pwck` shadow consistency and rewrite logic.
- Important symbols/configuration: 9-field shadow entries; root has MD5-style hash (`$1$...`), many accounts `*` (locked/no password), `Debian-exim` and `foo` use `!`; aging fields mostly `12977:0:99999:7`.
- Dependencies: One-to-one username correspondence with [`passwd`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/pwck/08_pwck_sort_shadow_rename_failure/config/etc/passwd).
- Integration role: Probable direct target of the “sort shadow + rename failure” scenario (path name strongly suggests rewrite temp-file rename failure handling).
- Risks: Hardcoded aging dates/hash format can become semantically stale; if test checks exact file text, even benign normalization changes can break it.
- Study notes: Inspect the test script around this fixture to confirm injected rename failure mechanism and required post-failure invariants (exit code, diagnostics, file preservation).

