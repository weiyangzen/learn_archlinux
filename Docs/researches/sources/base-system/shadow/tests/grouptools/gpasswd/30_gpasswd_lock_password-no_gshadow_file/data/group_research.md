# Research: sources/base-system/shadow/tests/grouptools/gpasswd/30_gpasswd_lock_password-no_gshadow_file/data/group

Source group: `group-005857-4ae40a11b116`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/30_gpasswd_lock_password-no_gshadow_file/data/group`

**Purpose**
- Fixture file emulating an `/etc/group` database for a `gpasswd` test case where no `gshadow` file is present.
- Provides deterministic group entries so the test can validate password-lock behavior against group-file-only state.

**Important symbols / configuration**
- Standard group-file format: `name:passwd_field:gid:members`.
- Most system groups use `x` in password field (placeholder, typically with shadowed data in real systems).
- Key test-relevant entry: `users:!:100:foo`
  - `!` indicates locked/disabled group password state in this fixture context.
  - Member list includes `foo`.
- `foo:x:1000:` defines a user-named group with GID 1000.
- Includes many canonical low-GID system groups plus `nogroup` (65534), matching Debian-like defaults.

**Dependencies**
- Parsed by shadow suite test harness and `gpasswd` tooling.
- Semantics depend on libc/shadow group parsing rules for `/etc/group` lines.
- Coupled to sibling test data/layout (`.../30_gpasswd_lock_password-no_gshadow_file/...`) expecting absence of `gshadow`.

**Integration role**
- Acts as the authoritative group source for this specific test scenario.
- Enables verification that `gpasswd` lock-related behavior works (or fails correctly) without `gshadow` fallback.

**Risks / edge cases**
- Behavior may vary if parser/tool interpretation of `!` differs across implementations.
- Fixture assumes Debian-style baseline groups/GIDs; portability to other distro expectations may be limited.
- Duplicate/ordering assumptions in tests could become brittle if fixture is edited.

**Study notes**
- Compare this fixture with analogous tests that *do* provide `gshadow` to isolate no-`gshadow` code paths.
- Focus on how `gpasswd` mutates `passwd_field` in `/etc/group` when shadow group data is unavailable.
- Track whether membership (`foo`) remains unchanged while only password-lock state is targeted.

