# Research: sources/base-system/shadow/tests/newusers/07_create_user_pid_gid/data/newusers.list

Source group: `group-006625-1fcdadc2bc39`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/07_create_user_pid_gid/data/group`
- **Purpose:** Fixture `group` database for a `newusers` test case; defines baseline group namespace and GIDs.
- **Important symbols/config:** Colon format `name:x:GID:members`; includes `foo:x:4242:` to align with test target GID `4242`.
- **Dependencies:** Paired with `gshadow` for secure group metadata; must stay consistent with `passwd`/`newusers.list` primary group IDs.
- **Integration role:** Provides group resolution context when `newusers` processes account entries (especially primary group lookup/creation behavior).
- **Risks:** Mismatch between `group` and `gshadow`, duplicate GIDs, or altering `foo`/`4242` can invalidate test intent.
- **Study notes:** This fixture is Debian-like system-group heavy, likely to ensure realistic collision space rather than minimal synthetic data.

### `sources/base-system/shadow/tests/newusers/07_create_user_pid_gid/data/gshadow`
- **Purpose:** Secure companion fixture for group passwords/admin/member fields.
- **Important symbols/config:** Format `name:passwd:admins:members`; mostly `*` (locked/no usable group password), with `crontab` and `Debian-exim` using `x`.
- **Dependencies:** Must mirror every group name present in `group`; tooling may reject inconsistencies.
- **Integration role:** Ensures `newusers` and supporting shadow utilities can operate with coherent group + gshadow state.
- **Risks:** Missing `foo` entry or diverging group lists can cause parse/update failures unrelated to user-creation logic.
- **Study notes:** Presence of `foo:*::` indicates fixture expects group metadata to already exist for GID 4242 path.

### `sources/base-system/shadow/tests/newusers/07_create_user_pid_gid/data/newusers.list`
- **Purpose:** Input line consumed by `newusers` in this test.
- **Important symbols/config:** `foo:fooPass:4242:4242:User Foo - Gecos Field::/bin/sh` maps to `login:password:uid:gid:gecos:home:shell`.
- **Dependencies:** UID/GID `4242` should correspond to entries in `passwd` and `group`; password handling is reflected in `shadow` via hashing macro.
- **Integration role:** Central test stimulus for validating behavior when explicit numeric UID/GID are supplied.
- **Risks:** Plaintext password in fixture (intentional for test) and ambiguity whether this case expects create vs update when `foo` already exists.
- **Study notes:** Empty home field tests default-home behavior/path handling while still asserting shell and gecos propagation.

### `sources/base-system/shadow/tests/newusers/07_create_user_pid_gid/data/passwd`
- **Purpose:** Fixture `passwd` database representing account state for the test scenario.
- **Important symbols/config:** Standard `name:x:uid:gid:gecos:home:shell`; includes `foo:x:4242:4242:User Foo - Gecos Field::/bin/sh`.
- **Dependencies:** Must align with `group` (`gid 4242` for `foo`) and `shadow` (`foo` password-aging/auth fields).
- **Integration role:** Used by `newusers` processing to detect existing users and apply UID/GID/account-field logic.
- **Risks:** If `foo` pre-existence is unintended, fixture may test update/idempotency instead of creation; edits to UID/GID break cross-file coherence.
- **Study notes:** Mix of system and regular users helps exercise code paths that skip/handle low vs high IDs.

### `sources/base-system/shadow/tests/newusers/07_create_user_pid_gid/data/shadow`
- **Purpose:** Secure password/aging fixture corresponding to `passwd`.
- **Important symbols/config:** `foo:@PASS_DES fooPass@:@TODAY@:0:99999:7:::` uses test macros/placeholders for deterministic hash generation and current-day stamping.
- **Dependencies:** One-to-one account name mapping with `passwd`; macro expansion depends on test harness support.
- **Integration role:** Verifies that `newusers` writes/updates shadow credentials with expected hash scheme and aging fields.
- **Risks:** Macro expansion differences across environments (hash algo defaults, date handling) can make tests flaky if harness contracts change.
- **Study notes:** `Debian-exim:!` and many `*` entries model locked/service-account states, preventing accidental auth semantics drift in fixture parsing.

