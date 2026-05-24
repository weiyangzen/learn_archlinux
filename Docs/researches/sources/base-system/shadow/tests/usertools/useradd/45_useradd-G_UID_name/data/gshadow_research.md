# Research: sources/base-system/shadow/tests/usertools/useradd/45_useradd-G_UID_name/data/gshadow

Source group: `group-007876-8d48c8992523`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/45_useradd-G_UID_name/data/group`
- **Purpose:** Baseline `/etc/group` fixture for a `useradd` test scenario; defines existing groups, GIDs, and supplemental memberships before the test runs.
- **Important symbols/configuration:** `name:x:GID:members` format; `foo:x:1000:` group exists; several groups (`bin`, `adm`, `man`, `cdrom`) already include member `foo`, which is likely relevant to `-G` behavior validation.
- **Dependencies:** Must stay coherent with `passwd` (primary GIDs) and `gshadow` (same group names).
- **Integration role:** Input state consumed by the shadow test harness when simulating account/group database updates.
- **Risks:** Inconsistency with `gshadow` or `passwd` can cause false failures; hardcoded distro-style groups may be brittle if parser/test assumptions change.
- **Study notes:** Presence of preexisting `foo` memberships suggests this case checks merge/duplicate/overwrite logic for supplemental groups.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/45_useradd-G_UID_name/data/gshadow`
- **Purpose:** Secure-group companion fixture to `group`, modeling `/etc/gshadow` state.
- **Important symbols/configuration:** `group:passwd:admins:members`; most entries use `*` (no usable group password), while `crontab`/`Debian-exim` use `x`; `foo:!::` indicates locked/disabled group password.
- **Dependencies:** Must mirror group names from `group`; membership fields should align with expected test state.
- **Integration role:** Ensures `useradd` path touching group metadata can be validated across both public and shadow group files.
- **Risks:** Mismatch with `group` membership can hide or create failures unrelated to target behavior; handling differences of `*` vs `!` may vary across tooling.
- **Study notes:** The fixture intentionally exercises mixed password markers, useful for checking parser robustness rather than authentication behavior.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/45_useradd-G_UID_name/data/passwd`
- **Purpose:** Baseline `/etc/passwd` fixture for user database state before mutation.
- **Important symbols/configuration:** `name:x:UID:GID:gecos:home:shell`; includes `foo:x:1000:1000::/tmp/foo:/bin/foobar` (nonstandard shell path), plus standard system users.
- **Dependencies:** Must align with `group` (primary GID existence) and `shadow` (same usernames).
- **Integration role:** Core identity source for `useradd` test assertions (UID/GID assignment, conflict detection, account creation side effects).
- **Risks:** If test logic assumes valid login shells, `/bin/foobar` could introduce side effects; UID/GID collisions can change expected outcomes.
- **Study notes:** `foo` existing with UID/GID 1000 is likely central to a “UID name” edge case (name/ID ambiguity or conflict handling).

### FILE: `sources/base-system/shadow/tests/usertools/useradd/45_useradd-G_UID_name/data/shadow`
- **Purpose:** Baseline `/etc/shadow` fixture for password-aging/account-lock state.
- **Important symbols/configuration:** `name:passwd:lastchg:min:max:warn:inactive:expire:reserved`; `foo:!:@TODAY@:0:99999:7:12:13849:` uses `!` (locked) and `@TODAY@` placeholder token for dynamic date substitution by the harness.
- **Dependencies:** Username set must match `passwd`; date-token expansion depends on test framework preprocessing.
- **Integration role:** Validates that account creation/modification preserves or correctly writes shadow semantics during `useradd` operations.
- **Risks:** If `@TODAY@` substitution fails, tests become nondeterministic or fail parse; aging fields (`inactive`, `expire`) can cause behavior differences across implementations.
- **Study notes:** This file is a strong signal that the test suite supports templated fixtures and evaluates time-sensitive account metadata.

