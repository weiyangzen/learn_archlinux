# Research: sources/security/openssl/crypto/txt_db/build.info

Source group: `group-026935-0069d78ce4ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/crypto/txt_db/build.info`

- **Purpose**: Build metadata for OpenSSL’s `txt_db` unit.
- **Important configuration/symbols**:
  - `LIBS=../../libcrypto`: links this unit into `libcrypto`.
  - `SOURCE[../../libcrypto]=txt_db.c`: compiles `txt_db.c` as part of that library target.
- **Dependencies**: Build-system-level dependency on the `libcrypto` target tree.
- **Integration role**: Declares `txt_db` as a core crypto-library component rather than an app-only helper.
- **Risks**:
  - Very small file, but target-path coupling (`../../libcrypto`) means refactors of build layout can silently break inclusion.
- **Study notes**:
  - Useful anchor when tracing where `TXT_DB_*` symbols are exported from in OpenSSL builds.

## FILE: `sources/security/openssl/crypto/txt_db/txt_db.c`

- **Purpose**: Implements an in-memory tab-delimited text database (`TXT_DB`) with optional per-field hash indexes, plus read/write/insert/free lifecycle.
- **Important symbols/configuration**:
  - `BUFSIZE 512`: base incremental read chunk.
  - Public APIs in this file:
    - `TXT_DB_read(BIO *in, int num)`
    - `TXT_DB_get_by_index(TXT_DB *db, int idx, OPENSSL_STRING *value)`
    - `TXT_DB_create_index(...)`
    - `TXT_DB_write(BIO *out, TXT_DB *db)`
    - `TXT_DB_insert(TXT_DB *db, OPENSSL_STRING *row)`
    - `TXT_DB_free(TXT_DB *db)`
  - Error signaling via `db->error` and args (`arg1`, `arg2`, `arg_row`) with codes like `DB_ERROR_*` (from headers).
- **Dependencies**:
  - OpenSSL core alloc/memory: `OPENSSL_malloc`, `OPENSSL_malloc_array`, `OPENSSL_free`.
  - OpenSSL BIO I/O: `BIO_gets`, `BIO_write`.
  - Buffer helpers: `BUF_MEM_new/grow/grow_clean/free`.
  - OpenSSL stack and lhash typed wrappers: `sk_OPENSSL_PSTRING_*`, `lh_OPENSSL_STRING_*`, `OPENSSL_LH_new`.
  - Interface contract from `<openssl/txt_db.h>`.
- **Integration role**:
  - Bridges text persistence (tab-separated rows) and fast keyed lookup (lhash indexes) for OpenSSL internals that need lightweight DB-like operations.
  - Indexes are field-specific and optional; qualifier callbacks can filter which rows participate in each index.
- **Key implementation notes**:
  - **Row memory layout in `TXT_DB_read`**: one allocation holds `char*` field-pointer array plus copied row bytes; `pp[n] = p` stores end pointer used later by `TXT_DB_free`.
  - **Parsing model**: fields separated by tabs; `\t` can be escaped by preceding `\`; `#` at first column marks comment lines.
  - **Index creation/insertion safety**: duplicate detection via lhash insert return value; insertion path rolls back partial index insertion on failure.
  - **Free logic**: detects whether field strings are inside row’s contiguous block or externally allocated; only frees external pointers individually.
- **Risks / edge cases**:
  - `TXT_DB_read` uses `BIO_gets` without checking return value explicitly; termination relies on buffer content checks.
  - Long-line handling repeatedly grows buffer; malformed lines without newline may keep extending until EOF, then drop out.
  - Escape handling is minimal (only tab escaping behavior is effectively special); no quoting semantics.
  - API expects caller discipline for row shape/ownership in `TXT_DB_insert`; bad row construction can break free/index assumptions.
  - `int` casts in buffer sizing/writes (`BUF_MEM_grow_clean`, `BIO_write`) could be a theoretical limit concern for huge rows.
- **Study notes**:
  - Focus first on `TXT_DB_read` + `TXT_DB_free`; they define core ownership invariants.
  - Then trace `TXT_DB_create_index` and `TXT_DB_insert` together to understand uniqueness checks and rollback behavior.
  - Keep in mind that lhash key semantics depend entirely on caller-provided `hash`/`cmp` functions.

