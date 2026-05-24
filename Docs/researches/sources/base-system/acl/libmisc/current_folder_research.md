# Folder Research: sources/base-system/acl/libmisc

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 7
- Recursive files: 7
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/acl/libmisc/Makemodule.am`

- Status: `OK`
- Defines the Automake fragment that builds `libmisc.la` as a non-installed convenience library and enumerates its source files.
- - `noinst_LTLIBRARIES += libmisc.la`: builds `libmisc.la` only for internal use during ACL package build.

### `sources/base-system/acl/libmisc/high_water_alloc.c`

- Status: `OK`
- Provides `__acl_high_water_alloc`, a reusable grow-only buffer allocator that rounds allocations to fixed chunks to reduce frequent reallocations.
- - `int __acl_high_water_alloc(void **buf, size_t *bufsize, size_t newsize)`

### `sources/base-system/acl/libmisc/next_line.c`

- Status: `OK`
- Implements `__acl_next_line(FILE *file)`, a line reader that strips trailing CR/LF and dynamically grows a static buffer for long lines.
- - `#define LINE_SIZE getpagesize()`: initial buffer size uses system page size.

### `sources/base-system/acl/libmisc/quote.c`

- Status: `OK`
- Implements `__acl_quote`, escaping selected characters and backslashes in ACL text fields using octal escape sequences.
- - `const char *__acl_quote(const char *str, const char *quote_chars)`

### `sources/base-system/acl/libmisc/uid_gid_lookup.c`

- Status: `OK`
- Resolves user/group tokens into numeric IDs via direct numeric parsing first, then system account/group database lookup.
- - `static int get_id(const char *token, id_t *id_p)`

### `sources/base-system/acl/libmisc/unquote.c`

- Status: `OK`
- Implements in-place decoding for quoted ACL strings, reversing octal escapes and escaped backslashes.
- - `char *__acl_unquote(char *str)`

### `sources/base-system/acl/libmisc/walk_tree.c`

- Status: `OK`
- Implements recursive filesystem traversal with configurable symlink behavior, filesystem boundary control, and descriptor-pressure mitigation.
- - Core API:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
