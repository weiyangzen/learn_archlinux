## Chunk Notes: `sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (524288–786432)

### Purpose in this chunk
This segment is mostly SQLite amalgamation header surface and internal wiring, not algorithmic implementation. It exposes:
- Public C APIs for advanced features (virtual tables, scanstatus, preupdate hooks, snapshots, serialize/deserialize, sessions, FTS5, RTree).
- Internal compile-time/platform configuration from `sqliteInt.h` and `sqliteLimit.h`.
- Core subsystem interfaces (`os.h`, `pager.h`, `btree.h`) that define storage/locking/page-cache contracts.

### Important symbols and configuration
- Virtual table constraint APIs: `sqlite3_vtab_in_first`, `sqlite3_vtab_in_next`, `sqlite3_vtab_rhs_value`.
- Planner/runtime introspection: `SQLITE_SCANSTAT_*`, `sqlite3_stmt_scanstatus[_v2]`, `SQLITE_SCANSTAT_COMPLEX`.
- Change hooks and history APIs: `sqlite3_preupdate_hook`, `sqlite3_preupdate_old/new/count/depth/blobwrite`.
- Snapshot and memory DB transport: `sqlite3_snapshot_*`, `sqlite3_serialize`, `sqlite3_deserialize`, `SQLITE_SERIALIZE_NOCOPY`, `SQLITE_DESERIALIZE_*`.
- C-array binding: `sqlite3_carray_bind`, `SQLITE_CARRAY_*`.
- Session/changeset framework: `sqlite3session_*`, `sqlite3changeset_*`, `sqlite3changegroup_*`, `sqlite3rebaser_*`, and apply flags/conflict enums.
- FTS5 extension ABI: `Fts5ExtensionApi`, `fts5_tokenizer_v2`, `fts5_api`, `FTS5_TOKENIZE_*`, `FTS5_TOKEN_COLOCATED`.
- Compile-time limits/macros: `SQLITE_MAX_LENGTH`, `SQLITE_MAX_COLUMN`, `SQLITE_MAX_PAGE_SIZE`, `SQLITE_THREADSAFE`, `SQLITE_DIRECT_OVERFLOW_READ`, endianness/pointer-size macros.
- Cross-layer invariants: `PAGER_*` constants must match `BTREE_*` values (explicitly documented).

### Dependencies and integration role
- This vendored file is the Go driver’s embedded SQLite C core (`mattn/go-sqlite3`), so these declarations define what the Go binding can expose and how SQLite is built.
- Feature availability is strongly gated by compile-time defines such as `SQLITE_ENABLE_SESSION`, `SQLITE_ENABLE_SNAPSHOT`, `SQLITE_ENABLE_PREUPDATE_HOOK`, `SQLITE_OMIT_DESERIALIZE`, `SQLITE_ENABLE_STMT_SCANSTATUS`.
- Internal modules are tightly coupled through declared interfaces: VFS (`os.h`) ⇄ pager (`pager.h`) ⇄ btree (`btree.h`), with locking and journal mode semantics flowing across all three.

### Risks and sharp edges
- Many APIs have strict call-context requirements; misuse is documented as undefined behavior (notably `xBestIndex`, preupdate callbacks, changeset iterator states).
- Lifetime/ownership is subtle: many returned `sqlite3_value*` are temporary/protected and invalid after callback scope.
- Experimental/session APIs note changeability; version drift between SQLite docs and vendored amalgamation can break assumptions.
- Compile-time option mismatches can silently remove functionality and alter runtime behavior.
- Platform/locking macros are compatibility-critical; altering low-level constants can create file-format or locking incompatibilities.

### Study notes
- Treat this chunk as “API contract + build contract” documentation embedded in code.
- For downstream integration, first map enabled `SQLITE_ENABLE_*` flags in build scripts, then verify which APIs are actually callable from Go.
- Pay attention to constants explicitly required to match across subsystems (`PAGER_*` vs `BTREE_*`) before changing vendored code.
