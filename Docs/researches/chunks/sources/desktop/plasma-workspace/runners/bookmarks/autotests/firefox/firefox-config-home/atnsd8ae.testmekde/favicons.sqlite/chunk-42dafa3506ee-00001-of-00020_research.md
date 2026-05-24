### CHUNK: `favicons.sqlite` (partial binary, bytes `0-262144`)

- **Purpose**
  - Binary SQLite fixture representing Firefox favicon storage inside a fake profile used by KDE Plasma bookmarks runner autotests.
  - Intended to let tests resolve bookmark/page URLs to favicon records without requiring a live Firefox profile.

- **Important symbols / configuration visible in chunk**
  - SQLite DB header: `SQLite format 3`.
  - Tables:
    - `moz_icons(id, icon_url, fixed_icon_url_hash, width, root, color, expire_ms, data BLOB)`
    - `moz_pages_w_icons(id, page_url, page_url_hash)`
    - `moz_icons_to_pages(page_id, icon_id, expire_ms, PRIMARY KEY(page_id, icon_id)) WITHOUT ROWID`
  - Indexes:
    - `moz_icons_iconurlhashindex` on `moz_icons(fixed_icon_url_hash)`
    - `moz_pages_w_icons_urlhashindex` on `moz_pages_w_icons(page_url_hash)`
  - FK behavior: `ON DELETE CASCADE` from mapping table to both page and icon tables.
  - `sqlite_stat1` is present (planner statistics recorded).

- **Observed data in this chunk**
  - Embedded URLs include Mozilla/KDE/Ubuntu/Debian/Reddit/support pages, consistent with seeded default bookmarks/history-like entries.
  - Indicates this fixture contains real page↔icon mappings plus hashed lookup paths used by query/index tests.

- **Dependencies**
  - Requires SQLite-compatible readers.
  - Semantically tied to Firefox Places favicon schema conventions (`moz_*` tables).
  - Consumed by Plasma bookmarks runner test code via Firefox-profile directory layout.

- **Integration role**
  - Serves as deterministic test input for favicon lookup logic (URL hashing, joins through `moz_icons_to_pages`, blob/icon metadata reads).

- **Risks / caveats**
  - Binary fixture is opaque in code review and easy to stale.
  - Schema/version drift in Firefox favicon DB could silently break compatibility.
  - Chunk-only view: cannot confirm full DB integrity, full row set, or whether `data BLOB` content is complete in this slice.

- **Study notes**
  - Validate structure with `sqlite3 ... ".schema"` and `PRAGMA foreign_key_check;`.
  - Inspect mapping density with joins on `moz_pages_w_icons` ↔ `moz_icons_to_pages` ↔ `moz_icons`.
  - If tests fail after Firefox schema updates, compare fixture schema/indexes first before changing parser logic.
