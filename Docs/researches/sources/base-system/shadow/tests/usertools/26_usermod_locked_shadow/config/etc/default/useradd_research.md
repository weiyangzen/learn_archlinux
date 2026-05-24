# Research: sources/base-system/shadow/tests/usertools/26_usermod_locked_shadow/config/etc/default/useradd

Source group: `group-007412-c4b00fa11a81`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/base-system/shadow/tests/usertools/26_usermod_locked_shadow/config/etc/default/useradd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/26_usermod_locked_shadow/config/etc/default/useradd)

**Purpose**
This is a test fixture for `useradd` defaults in the Shadow test suite. It pins deterministic, non-production values so test behavior is predictable in `26_usermod_locked_shadow`.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: forces a clearly artificial default shell, useful for asserting config read-paths.
- `GROUP=10`: sets fallback group when `-n` behavior is involved.
- `HOME=/tmp`: overrides default base home directory.
- `INACTIVE=12`: default days after password expiry before disable.
- `EXPIRE=2007-12-02`: fixed account expiration date.
- Commented options:
- `SKEL` (skeleton directory) and `CREATE_MAIL_SPOOL` are documented but intentionally not active.

**Dependencies**
- Consumed by Shadow `useradd(8)` configuration parser (`/etc/default/useradd` semantics).
- Indirectly affects tests that invoke `useradd`/`usermod` with default-dependent behavior.

**Integration role**
- Lives under test-local `config/etc/default/`, indicating sandboxed config injection rather than host `/etc`.
- Supports scenario setup for locked-shadow/user modification flows by controlling account defaults from creation time.

**Risks / edge cases**
- Uses unrealistic values (`/bin/foobar`, old `EXPIRE` date) that are good for testing but hazardous if copied to real systems.
- Date parsing assumptions (`YYYY-MM-DD`) can expose locale/parser differences.
- `GROUP=10` is distro-dependent in meaning; tests must avoid assuming real host group maps.

**Study notes**
- Distinguish `useradd` default file behavior from explicit CLI flags; many defaults only apply when certain flags are absent.
- Comments encode expected semantics (notably `-n` and primary-group creation), useful for understanding test intent without reading code first.

