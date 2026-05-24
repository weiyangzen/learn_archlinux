# Research: sources/base-system/shadow/tests/subids/35_usermod_remove_only_user_ranges/config/etc/default/useradd

Source group: `group-007116-3b1390a4a9ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/35_usermod_remove_only_user_ranges/config/etc/default/useradd`

**Purpose**
This is a test fixture for `useradd` defaults, used in the `shadow` test scenario `35_usermod_remove_only_user_ranges`. It provides deterministic account-creation defaults so test behavior is reproducible.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to verify tests do not depend on real shell availability unless explicitly validated.
- `GROUP=10`: fixed default primary group when `useradd -n` behavior is relevant.
- `HOME=/tmp`: forces home directory default away from typical `/home`.
- `INACTIVE=12`: default days after password expiry before permanent disable.
- `EXPIRE=2007-12-02`: hardcoded account expiry date (historical/past date).
- Commented options:
- `SKEL` remains unset.
- `CREATE_MAIL_SPOOL` remains unset.

**Dependencies**
- Consumed by `useradd(8)`/`usermod` test tooling via `/etc/default/useradd` semantics.
- Relies on parser behavior for key/value lines and commented directives.

**Integration role**
Within this test tree, it acts as environment configuration input under `config/etc/default/useradd`, likely mounted/copied into an isolated test root so account-management commands run against controlled defaults during subid/usermod checks.

**Risks / edge cases**
- Past `EXPIRE` date can cause immediate-expiry behavior and affect unrelated assertions if not scoped carefully.
- Fake shell path may trigger validation failures in code paths that enforce shell existence.
- `HOME=/tmp` can create collisions or cleanup sensitivity in parallel tests.

**Study notes**
- Compare this fixture with sibling test fixtures to identify which defaults are intentionally varied for each case.
- Confirm whether the specific `usermod` subid test should be independent of `useradd` defaults; if not, this fixture may encode hidden coupling.

