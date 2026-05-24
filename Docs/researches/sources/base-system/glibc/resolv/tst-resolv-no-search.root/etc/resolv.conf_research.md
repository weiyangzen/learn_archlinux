# Research: sources/base-system/glibc/resolv/tst-resolv-no-search.root/etc/resolv.conf

Source group: `group-002567-33b885b18411`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/resolv/tst-resolv-no-search.root/etc/resolv.conf`

**Purpose**
- Minimal resolver config fixture for a glibc test (`tst-resolv-no-search`), setting the search list to just `.` (root).

**Important symbols / configuration**
- `search .`
  - Uses the `search` directive from `resolv.conf`.
  - `.` denotes the DNS root domain.
  - In test context, this is used to avoid normal multi-domain search-suffix expansion behavior.

**Dependencies**
- Consumed by glibc resolver code (`resolv`/`libresolv`) when test processes read `resolv.conf`.
- Affects lookup behavior of APIs layered on resolver state (e.g., hostname resolution paths in libc).

**Integration role**
- Acts as test input data under a test root filesystem (`...tst-resolv-no-search.root/...`), not general system config.
- Supports deterministic resolver behavior for the corresponding test case by constraining search-domain processing.

**Risks / edge cases**
- Semantics of `search .` are subtle and implementation-sensitive; incorrect handling can cause unexpected query rewriting or extra DNS attempts.
- If test harness accidentally uses host resolver config instead of this fixture, results can become non-deterministic.

**Study notes**
- Compare with sibling test fixtures using empty/absent `search`/`domain` directives to understand expected “no search” behavior matrix.
- When tracing failures, verify which `resolv.conf` path is actually loaded in the test environment.

