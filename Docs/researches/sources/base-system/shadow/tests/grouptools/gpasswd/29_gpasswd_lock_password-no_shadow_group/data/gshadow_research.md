# Research: sources/base-system/shadow/tests/grouptools/gpasswd/29_gpasswd_lock_password-no_shadow_group/data/gshadow

Source group: `group-005853-d06fe7626b4a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/29_gpasswd_lock_password-no_shadow_group/data/group`

**Purpose**
- Test fixture for the classic `/etc/group` database in a `gpasswd` test case (`29_gpasswd_lock_password-no_shadow_group`).
- Defines baseline group entries and membership state before/after the tested operation.

**Important symbols/configuration**
- Standard group line format: `group_name:password_field:GID:members`.
- Most groups use `x` in password field (shadowed password model).
- Target-relevant entries:
  - `users:x:100:foo` (member `foo` in group `users`).
  - `foo:x:1000:` (user-named private group, no listed members).

**Dependencies**
- Parsed by shadow-utils/group tools (`gpasswd`, likely `grpck`/related parsers in test harness).
- Semantically coupled with paired `gshadow` fixture in same directory.

**Integration role**
- Acts as authoritative non-shadow group map for the test run.
- Provides the membership list (`foo` in `users`) that should remain coherent with `gshadow`.

**Risks**
- Drift between `group` and `gshadow` fixtures can produce misleading failures (parser/passwd-lock logic vs data inconsistency).
- Duplicate/edge GIDs (intentional in fixtures) may confuse assumptions if test logic expects uniqueness semantics beyond normal parser behavior.

**Study notes**
- This file alone does not encode lock state strongly; lock semantics are mostly reflected in `gshadow` password tokens (`!`, `*`, `x` usage across the pair).
- Focus analysis on how `gpasswd` updates/validates both files atomically.

---

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/29_gpasswd_lock_password-no_shadow_group/data/gshadow`

**Purpose**
- Companion fixture for `/etc/gshadow`, carrying actual administrative/group-password state used by `gpasswd` lock-password behavior tests.

**Important symbols/configuration**
- `gshadow` format: `group_name:encrypted_or_status:admins:members`.
- Status markers present:
  - `*` for most groups (typically unusable/no group password).
  - `x` for `crontab` and `Debian-exim` (fixture-specific state).
  - `!` for `users:!::foo` indicating locked group password state.
- `users` entry mirrors membership from `group` (`foo` member), suggesting this test validates lock behavior around that group.

**Dependencies**
- Consumed by `gpasswd` and shadow library routines that manage group password locks.
- Must stay synchronized with `group` fixture names/members for consistent test semantics.

**Integration role**
- Primary source of lock-state truth for this test case.
- Likely expected output/assertion anchor for “lock password” operation behavior.

**Risks**
- Mismatch of member/admin fields with `/etc/group` can cause failures unrelated to lock logic.
- Ambiguity of `x` vs `*` semantics across implementations can make tests brittle if parser behavior changes.

**Study notes**
- The key assertion signal appears to be `users:!::foo`; verify whether the test checks exactly this token transition.
- Because case name includes “no_shadow_group” but fixture includes `gshadow`, confirm from surrounding test script what “no_shadow_group” specifically refers to (likely a scenario label, not literal absence of `gshadow` file).

