# Research: sources/base-system/systemd/src/libsystemd/sd-hwdb/hwdb-internal.h

Source group: `group-008704-31c7676a8ecf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/libsystemd/sd-hwdb/hwdb-internal.h`

- **Purpose**
  - Internal ABI/data-layout definitions for `sd-hwdb` runtime and the on-disk `hwdb.bin` trie format.
  - Bridges public API object state (`struct sd_hwdb`) with low-level mapped-file parsing structs.

- **Important symbols / configuration**
  - `HWDB_SIG`: expected 8-byte file signature (`"KSLPHHRH"`).
  - `struct sd_hwdb`: refcount, `FILE*`, `stat`, mmap/header union, property cache (`OrderedHashmap`), iterator state, mutation flag.
  - On-disk packed structs: `trie_header_f`, `trie_node_f`, `trie_child_entry_f`, `trie_value_entry_f`, `trie_value_entry2_f` (v2+ metadata).
  - `HWDB_BIN_PATHS`: NUL-separated fallback search paths for `hwdb.bin`.

- **Dependencies**
  - Internal systemd infra: `sd-forward.h`, `iterator.h`, `sparse-endian.h`.
  - libc/kernel types: `FILE`, `struct stat`, fixed-width integer/endian types.
  - Hashmap iterator/types from systemd core containers.

- **Integration role**
  - Shared contract between parser/search implementation (`sd-hwdb.c`) and tests (`test-sd-hwdb.c` via `HWDB_BIN_PATHS`).
  - Defines format evolution handling point (`trie_value_entry2_f`, size fields in header).

- **Risks**
  - Packed binary-layout coupling: any mismatch with generator tool breaks parsing.
  - Versioning complexity: `value_entry_size`-based interpretation must stay consistent across v1/v2/v3.
  - Path macro ordering affects which database wins when multiple copies exist.

- **Study notes**
  - Focus on header size fields (`*_size`) as forward-compat mechanism.
  - Track how little-endian wrappers are converted at use sites (`le64toh`/`le32toh`).


## `sources/base-system/systemd/src/libsystemd/sd-hwdb/sd-hwdb.c`

- **Purpose**
  - Implements `libsystemd` hardware database lookup: load `hwdb.bin`, search trie by modalias, and expose key/value properties via get/seek/enumerate APIs.

- **Important symbols / flow**
  - `hwdb_new()`: opens path or scans `HWDB_BIN_PATHS`, validates file size/signature, mmaps, logs trie metadata.
  - Trie helpers: `trie_node_child`, `trie_node_value`, `trie_node_from_off`, `trie_string`, `node_lookup_f`.
  - Search paths:
    - `trie_search_f()`: fast path walking deterministic trie edges plus wildcard branches.
    - `trie_fnmatch_f()`: recursive wildcard expansion (`*`, `?`, `[`) + `fnmatch`.
  - Property resolution:
    - `hwdb_add_property()`: only imports keys prefixed with space, de-duplicates by priority/line metadata for v2/v3-compatible entries.
  - Public API:
    - `sd_hwdb_new`, `sd_hwdb_new_from_path`, ref/unref.
    - `sd_hwdb_get` (single key lookup), `sd_hwdb_seek` + `sd_hwdb_enumerate` (iteration protocol with `-EAGAIN` on cache mutation).

- **Dependencies**
  - libc/syscalls: `fopen`, `fstat`, `mmap`, `munmap`, `bsearch`, `fnmatch`.
  - systemd utilities: alloc/fd/file helpers, logging, NULSTR iteration, ordered hashmap, string/hash ops.
  - Format contracts from `hwdb-internal.h`.

- **Integration role**
  - Runtime consumer of `systemd-hwdb update` output (`hwdb.bin`), used by callers needing modalias-to-property mapping.
  - Caches last query results in-memory for enumeration without reparsing all properties repeatedly in caller loop.

- **Risks**
  - Memory-safety depends on on-disk bounds correctness; code validates signature/size but still trusts many offsets.
  - Recursive wildcard traversal can be expensive for broad wildcard-heavy trie regions.
  - v2/v3 duplicate precedence logic is heuristic for legacy data (`filename_off` ordering) and may mis-rank edge cases.
  - Enumeration contract is stateful; caller misuse after new seek/get can trigger `-EAGAIN`.

- **Study notes**
  - Read `hwdb_add_property()` carefully: this is the precedence core.
  - Distinguish two usage modes:
    - `sd_hwdb_get()` always recomputes properties for modalias.
    - `sd_hwdb_seek()` + `sd_hwdb_enumerate()` require stable cache state.


## `sources/base-system/systemd/src/libsystemd/sd-hwdb/test-sd-hwdb.c`

- **Purpose**
  - Validates core `sd-hwdb` API behavior: initialization, lookup/enumeration semantics, argument validation, and path-based constructor.

- **Important symbols / cases**
  - `TEST(failed_enumerate)`: no-match modalias returns empty enumeration; invalid key/value pointers return `-EINVAL`.
  - `TEST(basic_enumerate)`: compares manual `seek/enumerate` accumulation vs `SD_HWDB_FOREACH_PROPERTY` macro traversal for same modalias (`DELL_MODALIAS`).
  - `TEST(sd_hwdb_new_from_path)`: checks null/empty path rejection and successful open from one fallback path in `HWDB_BIN_PATHS`.
  - `intro()`: skips tests if hwdb unavailable (`-ENOENT`) or insufficient privilege.

- **Dependencies**
  - Public API `sd-hwdb.h`, internal `HWDB_BIN_PATHS`, test framework macros (`assert_se`, `ASSERT_RETURN_EXPECTED_SE`, `DEFINE_TEST_MAIN_WITH_INTRO`), errno helpers.

- **Integration role**
  - Regression coverage for API contract exposed to libsystemd consumers.
  - Confirms behavior tied to real system hwdb presence rather than mocked fixtures.

- **Risks**
  - Environment-dependent: tests may skip/fail depending on host hwdb installation and permissions.
  - `DELL_MODALIAS` assumption depends on database contents not changing incompatibly.
  - No deep fuzz/negative coverage for malformed binary offsets here; this suite is API-centric.

- **Study notes**
  - Useful to infer intended iteration semantics (`seek` resets, `enumerate` returns `1/0/<0`).
  - Complements parser internals by asserting caller-visible stability rather than binary format correctness.

