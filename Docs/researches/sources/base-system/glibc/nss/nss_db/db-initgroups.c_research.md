# Research: sources/base-system/glibc/nss/nss_db/db-initgroups.c

Source group: `group-002491-fbee8e4c0578`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/nss/nss_db/db-XXX.c`

**Purpose**
- Template-style common implementation for DB-backed NSS maps (e.g., passwd/group/hosts-style backends) via preprocessor symbols (`ENTNAME`, `STRUCTURE`, `DATABASE`).
- Provides set/end/get-next entry logic and a macro to generate keyed lookup functions.

**Important symbols/configuration**
- `DBFILE` = `_PATH_VARDB DATABASE ".db"`.
- Global state: `static struct nss_db_map state;`, `static int keep_db;`, `static const char *entidx;`, protected by `lock`.
- Optional host-error plumbing via `NEED_H_ERRNO` macros (`H_ERRNO_SET`, etc.).
- `DB_LOOKUP(...)` macro generates `_nss_db_get<name>_r` with open-addressed hash probing (`__hash_string`, `hval2` step).
- Uses `parse_line(...)`/`parser_data` contract supplied by including source.

**Dependencies**
- Internal DB helpers: `internal_setent`, `internal_endent` (`nss_db.h`).
- Hashing: `../intl/hash-string.h`.
- NSS framework/status types: `nsswitch.h`, `<nss.h>`-style enums.
- Threading: `libc-lock`.

**Integration role**
- Core reusable implementation layer for multiple `libnss_db` databases, minimizing per-database code to parser/key specifics.
- Supports both sequential enumeration (`_nss_db_get*ent_r`) and keyed lookups (`DB_LOOKUP`).

**Risks**
- Shared globals (`state`, `entidx`, `keep_db`) require correct lock discipline; correctness depends on all access staying under `lock`.
- No visible validation of DB header magic/version here; assumes mapped file layout is valid.
- `alloca` key construction in lookup macro depends on correct `keysize` from callers.
- `keep_db` is set/reset but not used in this file for conditional close behavior, so lifecycle semantics depend on other compilation units/macros.

**Study notes**
- Read with one concrete instantiation file (e.g., passwd/group backend) to resolve macro-expanded behavior (`EXTRA_ARGS`, `parse_line`, `BREAK_IF_MATCH`).
- Trace error mapping (`ERANGE`, `NSS_STATUS_TRYAGAIN`, `HOST_NOT_FOUND`) for caller-visible behavior.

---

### `sources/base-system/glibc/nss/nss_db/db-init.c`

**Purpose**
- NSCD-facing initialization hook for tracked DB files in `nss_db` module (compiled only under `USE_NSCD`).

**Important symbols/configuration**
- Traced files: `passwd.db`, `group.db`, `services.db` under `_PATH_VARDB`.
- `_nss_db_init(void (*cb)(size_t, struct traced_file *))` initializes each traced file and registers it through callback IDs (`pwddb`, `grpdb`, `servdb`).

**Dependencies**
- `nscd/nscd.h` traced-file helpers/macros (`define_traced_file`, `init_traced_file`).
- `nss_db.h`, `<paths.h>`.

**Integration role**
- Connects `libnss_db` data files to NSCD invalidation/monitoring infrastructure.

**Risks**
- Coverage is limited to three DBs in this file; any other db backends rely on separate wiring.
- Entire functionality absent when `USE_NSCD` is not defined.

**Study notes**
- Check NSCD side definitions for `pwddb/grpdb/servdb` and callback expectations to understand cache invalidation paths.

---

### `sources/base-system/glibc/nss/nss_db/db-initgroups.c`

**Purpose**
- Implements `_nss_db_initgroups_dyn` for supplemental group lookup from `group.db` by username.

**Important symbols/configuration**
- Opens `_PATH_VARDB "group.db"` via `internal_setent`.
- Selects DB subindex with `id == ':'` (format-specific choice).
- Hash probe logic mirrors other files (`__hash_string`, modulo + secondary step).
- Parses value as whitespace-delimited username then comma-separated numeric gids.
- Dynamically grows `*groupsp` via `realloc`, respecting `limit`.

**Dependencies**
- `nss_db.h`, hash utility, libc parsing (`strtoul`), ctype checks (`isblank`), `MIN` from `<sys/param.h>`.

**Integration role**
- NSS initgroups path for `db` backend; feeds caller-managed `groups/start/size` buffer contract.

**Risks**
- Accepts any parsed unsigned long that is not ERANGE but does not explicitly bounds-check against `gid_t` width before assignment.
- If the first token format is malformed, parsing stops silently for that record.
- Depends on DB text encoding conventions (blank/comma separators); format drift would break lookup.

**Study notes**
- Compare with non-DB initgroups backends for expected deduplication/primary-group handling (not visible here).
- Verify whether caller handles duplicate gids or sorting requirements.

---

### `sources/base-system/glibc/nss/nss_db/db-netgrp.c`

**Purpose**
- `netgroup` support for DB backend: set group cursor, iterate entries, cleanup.

**Important symbols/configuration**
- `DBFILE` = `_PATH_VARDB "netgroup.db"`.
- `_nss_db_setnetgrent`: hashes requested group into first DB hash table (`header->dbs[0]`), expects line format `<group><blank><payload>`.
- Stores payload in heap copy (`strdup`) at `result->data`; cursor initialized to start.
- `_nss_db_getnetgrent_r` delegates parsing to external `_nss_netgroup_parseline`.
- `_nss_db_endnetgrent` frees state.

**Dependencies**
- `internal_setent/internal_endent`, `__hash_string`, `netgroup.h`, external parser symbol.

**Integration role**
- Bridges mmap’d key/value DB storage with existing netgroup line parser API.

**Risks**
- Assumes relevant hash index is `dbs[0]`; no id scan like other files.
- Loads full payload into heap memory; very large netgroup definitions can increase allocation pressure.
- Parsing correctness mostly delegated to `_nss_netgroup_parseline`; this file does not validate payload grammar.

**Study notes**
- Inspect DB generator for `netgroup.db` to confirm first-index assumption and value format.
- Follow parser behavior for recursion/nested netgroups (not shown here).

---

### `sources/base-system/glibc/nss/nss_db/db-open.c`

**Purpose**
- Common open/close primitives for mmap-based `nss_db` files.

**Important symbols/configuration**
- `internal_setent(file, mapping)`:
  - opens file with `O_RDONLY|O_LARGEFILE|O_CLOEXEC` (`__open_nocancel`),
  - reads `struct nss_db_header`,
  - mmaps `header.allocate` bytes read-only private.
- Returns `NSS_STATUS_SUCCESS`, `UNAVAIL`, or `TRYAGAIN` (ENOMEM path).
- `internal_endent` unmaps and nulls header pointer.

**Dependencies**
- nocancel I/O wrappers, `mmap/munmap`, `nss_db.h`.

**Integration role**
- Foundational I/O layer used by all `nss_db` lookup/enumeration modules.

**Risks**
- No explicit checks here for header magic, minimal size, or consistency between file length and `header.allocate`; relies on trusted DB production.
- Partial header read or malformed header collapses to `UNAVAIL` without granular diagnostics.

**Study notes**
- Verify where/if header integrity (`NSS_DB_MAGIC`) is validated elsewhere in build/runtime pipeline.
- Review DB builder tool for guarantees on `allocate` correctness.

---

### `sources/base-system/glibc/nss/nss_db/nss_db.h`

**Purpose**
- Shared interface/types for `nss_db` backend modules.

**Important symbols/configuration**
- `NSS_DECLARE_MODULE_FUNCTIONS(db)` exports module function table hooks.
- File format structs:
  - `stridx_t` (`uint32_t`) index type,
  - `struct nss_db_header` with `magic` (`NSS_DB_MAGIC`), DB count, value string table offsets/length, total allocation, per-subdb metadata (`id`, `hashsize`, offsets).
- Mapping state: `struct nss_db_map { header; len; }`.
- Declares `internal_setent` / `internal_endent`.

**Dependencies**
- NSS ABI headers (`<nss.h>`), libc lock header for module ecosystem compatibility.

**Integration role**
- Contract boundary between generic open/close logic and per-database consumer code.

**Risks**
- Packed layout/offset-based format is ABI-sensitive; any mismatch between producer and consumer struct assumptions is high-impact.
- Uses flexible-array style metadata (`dbs[0]`), so all offset arithmetic correctness is critical.

**Study notes**
- Pair with DB generation source to understand exact binary layout guarantees and endian/word-size assumptions.

