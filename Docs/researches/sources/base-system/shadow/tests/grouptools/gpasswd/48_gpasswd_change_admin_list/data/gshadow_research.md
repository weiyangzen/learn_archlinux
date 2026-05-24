# Research: sources/base-system/shadow/tests/grouptools/gpasswd/48_gpasswd_change_admin_list/data/gshadow

Source group: `group-005929-17d2388121c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/48_gpasswd_change_admin_list/data/gshadow`

**Purpose**
- Fixture input for a `gpasswd` test case (`48_gpasswd_change_admin_list`) in shadow’s grouptools suite.
- Provides a controlled `/etc/gshadow`-style dataset to validate admin-list modification behavior.

**Important symbols / configuration**
- File uses canonical `gshadow` record format: `group:password:admins:members`.
- Most entries are `*` in password field and empty admin/member fields (`group:*::`), representing non-usable group passwords and no explicit admins/members.
- Notable test-relevant records:
  - `users:*::foo`  
    - `users` has member `foo`, no admins.
  - `foo:*::`  
    - Group `foo` exists separately.
  - `crontab:x::` and `Debian-exim:x::`  
    - `x` placeholder indicates password entry managed elsewhere/disabled direct use (depends on tool semantics in test harness).

**Dependencies**
- Consumed by shadow test tooling around `gpasswd`; likely paired with corresponding `group` fixture and expected output files in the same test directory.
- Behavior depends on parser/writer logic in shadow’s `gshadow` handling code and test driver scripts.

**Integration role**
- Serves as baseline state before executing `gpasswd` operations that change group admins.
- Enables deterministic assertions on how only targeted group admin fields should change while unrelated entries remain stable.

**Risks / edge cases**
- `gshadow` semantics can differ subtly across implementations; this fixture assumes shadow project parsing rules.
- If paired `group` fixture diverges (missing groups/users), tests may fail for reasons unrelated to admin-list logic.
- Presence of many distro-like groups increases realism but can mask accidental broad edits if assertions are too weak.

**Study notes**
- Focus review on transitions in the 3rd field (admins), especially for target group(s) in this test.
- Verify preservation guarantees:
  - unchanged ordering/format of untouched lines,
  - no unintended edits to member field (`users:*::foo`),
  - correct handling of `*` vs `x` password markers during rewrite.

