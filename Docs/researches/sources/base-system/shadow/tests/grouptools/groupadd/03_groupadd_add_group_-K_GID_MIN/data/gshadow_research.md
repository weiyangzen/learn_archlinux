# Research: sources/base-system/shadow/tests/grouptools/groupadd/03_groupadd_add_group_-K_GID_MIN/data/gshadow

Source group: `group-006022-4742a0358f60`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupadd/03_groupadd_add_group_-K_GID_MIN/data/group`

- **Purpose:** Baseline `/etc/group` fixture for a `groupadd` test case focused on `-K GID_MIN` behavior (overriding minimum allocatable GID).
- **Important symbols/configuration:** Uses standard group format `name:passwd:GID:members`. Key data points are low/system GIDs (`0..102`), `users:x:100:`, and an existing high custom group `foo:x:2000:` to shape allocation/collision behavior.
- **Dependencies:** Consumed by shadow test tooling and `groupadd` logic that reads group databases; implicitly depends on parser expectations for classic colon-separated group files.
- **Integration role:** Acts as the pre-state input from which the test determines which GID should be chosen when `GID_MIN` is injected via `-K`.
- **Risks:**  
  - Fixture is distro-flavored (Debian-style entries like `Debian-exim`), which can hide portability assumptions.  
  - If expected test outcomes assume a specific “next free GID,” any fixture edit can silently invalidate assertions.
- **Study notes:** Verify paired expected output for this test case to confirm exactly how `GID_MIN` should affect selection when existing groups include `100`, `101`, `102`, and `2000`.

### FILE: `sources/base-system/shadow/tests/grouptools/groupadd/03_groupadd_add_group_-K_GID_MIN/data/gshadow`

- **Purpose:** Matching `/etc/gshadow` fixture aligned to the `group` pre-state for the same `groupadd -K GID_MIN` scenario.
- **Important symbols/configuration:** Uses `name:passwd:admins:members`. Most entries use `*` (locked/disabled group password), while some use `x` (`crontab`, `Debian-exim`) and `foo` uses `!`, giving variation in password-state markers.
- **Dependencies:** Used by shadow group-management code/tests that require synchronized `group` + `gshadow` records.
- **Integration role:** Ensures the test environment models real dual-database behavior; `groupadd` updates must keep `group`/`gshadow` consistency.
- **Risks:**  
  - Any name mismatch with `group` fixture can cause failures unrelated to `GID_MIN` logic.  
  - Password marker semantics (`*`, `x`, `!`) may trigger code paths not central to GID allocation if test harness validates more than IDs.
- **Study notes:** Cross-check one-to-one group name alignment with the `group` file (including `foo`) and inspect whether this test asserts `gshadow` content changes or only presence/consistency.

