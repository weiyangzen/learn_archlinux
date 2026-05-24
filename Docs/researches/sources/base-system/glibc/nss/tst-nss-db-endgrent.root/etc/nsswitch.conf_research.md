# Research: sources/base-system/glibc/nss/tst-nss-db-endgrent.root/etc/nsswitch.conf

Source group: `group-002498-d21f86d02568`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/nss/tst-nss-db-endgrent.root/etc/nsswitch.conf`

**Purpose**
- Defines NSS lookup policy for `group` entries in this test root.
- The rule `group : db files` makes glibc query the `db` backend first, then fall back to `files`.

**Important symbols / configuration**
- `group`: NSS database for UNIX group resolution (`getgr*`, `getent group` behavior).
- `db`: Berkeley DB-style NSS backend (`libnss_db`) using prebuilt database files.
- `files`: traditional flat-file backend (typically `/etc/group` in the active root).

**Dependencies**
- glibc NSS dispatcher (`nsswitch` parsing and backend chaining).
- `libnss_db` module and its expected DB artifacts.
- `files` backend and a readable group file in the test root.

**Integration role**
- In `tst-nss-db-endgrent`, this config is the control point that forces a `db`-first path, allowing the test to validate end-of-enumeration and fallback behavior under that ordering.

**Risks / caveats**
- If `libnss_db` is missing or DB files are absent/corrupt, behavior may differ (unexpected fallback, failures, or test fragility).
- Ordering is behavior-critical: changing backend order changes which group records are seen first and can mask backend-specific bugs.

**Study notes**
- Treat this as a minimal, intentional fixture: one line encodes the key experiment.
- When analyzing failures, first verify backend availability and test-root data consistency before debugging enumeration logic.

