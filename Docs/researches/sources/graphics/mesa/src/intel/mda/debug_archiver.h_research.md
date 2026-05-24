# Research: sources/graphics/mesa/src/intel/mda/debug_archiver.h

Source group: `group-021541-66325b073c3e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/intel/mda/debug_archiver.c`
- **Purpose:** Creates Mesa Debug Archive (`*.mda.tar`) files and writes structured debug artifacts into tar entries.
- **Important symbols/config:** `debug_archiver` struct, `debug_archiver_open/set_prefix/write_file/start_file/finish_file/close`; env options via `DEBUG_GET_ONCE_OPTION`: `MDA_OUTPUT_DIR`, `MDA_PREFIX`, `MDA_FILTER`.
- **Dependencies:** `slice` helpers for filter parsing, `tar_writer` for archive format, Mesa `ralloc` for ownership, POSIX file/time APIs.
- **Integration role:** Producer side of the MDA flow; generates archives later consumed by `mda` CLI parser in `mda.c`.
- **Risks:** No explicit `fopen` failure check before initializing tar writer; prefix truncation possible (`prefix[128]`); filter matching is substring-based and may overmatch; archive layout assumptions are coupled to parser expectations.
- **Study notes:** `MDA_PREFIX=timestamp` generates localtime-based prefix; `/` in prefix is sanitized to `_`; first entry is always `mesa.txt` with version/info string.

### `sources/graphics/mesa/src/intel/mda/debug_archiver.h`
- **Purpose:** Public C API for archive creation/writing lifecycle.
- **Important symbols/config:** Opaque `debug_archiver`; open/write/streamed-write/close functions.
- **Dependencies:** Standard `FILE*` I/O type exposure.
- **Integration role:** Interface used by Intel driver debug paths to emit MDA data.
- **Risks:** No error-return channel besides `NULL` from open; writer operations are `void`, so failures are not surfaced directly.
- **Study notes:** API supports both buffered one-shot writes and streaming writes (`start_file` + `finish_file`).

### `sources/graphics/mesa/src/intel/mda/mda.c`
- **Purpose:** Main CLI tool to inspect/search/diff Mesa debug archives.
- **Important symbols/config:** Core structs `content`, `object`, `mesa_archive`, `context`; commands `list/listall/listraw/print/printraw/log/log1/logfull/diff/difflog/search/searchall/info`; options `-f`, `-W/-U/-Y`, `-k`; env `MDA_DIFF_COMMAND`, `PAGER`, `NO_PAGER`, `TERM`.
- **Dependencies:** `tar_reader`, `slice`, `mda_match`, Mesa util layers (`os_file`, `os_misc`, `hash_table`, `ralloc`, `u_dynarray`), POSIX process/file APIs.
- **Integration role:** Consumer/analysis side of MDA archives; loads archive metadata first, lazily maps full file bytes only when content inspection is needed.
- **Risks:** `system()` with env-provided `MDA_DIFF_COMMAND` is execution-sensitive; SPIR-V pipe write assumes single full `write()` (can fail on large payloads); archive offsets stored as `int`; parser is tightly coupled to naming/prefix conventions.
- **Study notes:** Pattern matching is segment-based and order-preserving with optional skips; `find_all` prefers object-name matches before version-name matches; built-in manual is embedded troff text and executed via `man -l -`.

### `sources/graphics/mesa/src/intel/mda/mda_match.c`
- **Purpose:** Implements segment-wise fuzzy matching between object/version names and user patterns.
- **Important symbols/config:** `is_match(slice name, slice pattern, enum match_flags)`; `MATCH_FLAG_SUBSTRING_LAST` behavior for last segment.
- **Dependencies:** `slice_cut`, `slice_starts_with`, `slice_contains_str`; match flag enum from `mda_private.h`.
- **Integration role:** Central matcher used by lookup paths in `find_all/find_one`.
- **Risks:** Semantics are subtle (empty pattern segments match one name segment, trailing `/` constraints); easy to regress without tests.
- **Study notes:** Pattern advances only on segment match, enabling skipped intermediate name segments.

### `sources/graphics/mesa/src/intel/mda/mda_private.h`
- **Purpose:** Internal shared declarations for matching behavior.
- **Important symbols/config:** `enum match_flags` and `is_match` prototype.
- **Dependencies:** `slice.h`.
- **Integration role:** Contract between CLI logic (`mda.c`) and matcher implementation/tests.
- **Risks:** Minimal; risk is mainly API drift between declaration and usage.
- **Study notes:** Currently only one extension flag (`SUBSTRING_LAST`), leaving room for future matching modes.

### `sources/graphics/mesa/src/intel/mda/mda_test.cpp`
- **Purpose:** Unit tests for `is_match` semantics.
- **Important symbols/config:** Coverage for empty patterns, ordered segment skipping, extra segment failure, empty segment behavior, trailing slash behavior, substring-last mode.
- **Dependencies:** GoogleTest, `mda_private.h`, `slice_from_cstr`.
- **Integration role:** Locks user-facing pattern behavior used across print/log/diff/search commands.
- **Risks:** Does not cover malformed UTF-8/binary names (probably acceptable given slice byte semantics); no property/fuzz tests.
- **Study notes:** Tests document intended CLI matching grammar better than inline comments in `mda.c`.

### `sources/graphics/mesa/src/intel/mda/meson.build`
- **Purpose:** Build wiring for MDA library, tests, and tool executable.
- **Important symbols/config:** `_libmda` static library; `idep_mda`; `with_tests` gated `mda_tests`; `with_intel_tools` gated `mda` executable.
- **Dependencies:** `idep_mesautil`, `idep_gtest`, include dirs, visibility/c_args controls.
- **Integration role:** Exposes reusable mda internals to driver/tool code and test harness.
- **Risks:** Tool availability depends on `with_intel_tools`; tests only built when `with_tests` is enabled.
- **Study notes:** `mda.c` is only linked into CLI executable; core format/match utilities live in reusable static lib.

### `sources/graphics/mesa/src/intel/mda/slice.c`
- **Purpose:** Non-owning string-slice utilities and slice-key hash-table helpers.
- **Important symbols/config:** comparison/search APIs (`slice_equal`, `slice_find_*`, `slice_cut(_n)`), substring helpers, `slice_hash_table_create/insert`.
- **Dependencies:** `ralloc`, Mesa hash table utilities, `memcmp`/`strlen`.
- **Integration role:** Foundation layer used by tar parsing, archive indexing, filters, and matcher logic.
- **Risks:** Slice lifetime is external (non-owning), so callers must ensure backing storage validity; linear scans may be costly on very large strings.
- **Study notes:** Hash table stores heap-allocated `slice` keys (stable pointers) but not deep-copied underlying string data.

### `sources/graphics/mesa/src/intel/mda/slice.h`
- **Purpose:** Public API for `slice` type and utilities.
- **Important symbols/config:** `slice` struct, `SLICE_FMT` macro, cut result struct, hash-table wrappers.
- **Dependencies:** `stdbool/stdint`, Mesa hash table API.
- **Integration role:** Shared utility contract across all MDA components and tests.
- **Risks:** API accepts/returns raw pointers, so misuse can cause dangling references.
- **Study notes:** `slice_hash_table_search` is inline and expects by-value key wrapped as pointer during lookup.

### `sources/graphics/mesa/src/intel/mda/slice_test.cpp`
- **Purpose:** Tests slice splitting and hash-table lookup behavior.
- **Important symbols/config:** `Cut`, `CutN`, and `HashTable` test cases.
- **Dependencies:** GoogleTest, `slice.h`, custom assertions from `slice_test.h`.
- **Integration role:** Guards parsing primitives heavily used in archive/object path logic.
- **Risks:** Limited edge coverage for embedded NUL slices in search/split functions.
- **Study notes:** Verifies content-based hash lookup works even when key pointer identity differs.

### `sources/graphics/mesa/src/intel/mda/slice_test.h`
- **Purpose:** Test utilities for better slice assertions and diagnostics.
- **Important symbols/config:** stream operator for `slice`, `EXPECT/ASSERT_SLICE_EMPTY`, generic `AssertSliceEqual`.
- **Dependencies:** GoogleTest, C++ templates/type traits, `slice.h`.
- **Integration role:** Improves readability and failure messages in slice/tar/match tests.
- **Risks:** Template constraints are strict by design; misuse produces compile-time errors.
- **Study notes:** Includes byte-dump formatting when NUL bytes exist inside slice data.

### `sources/graphics/mesa/src/intel/mda/tar.c`
- **Purpose:** Minimal tar writer/reader implementation tailored for Mesa debug archives.
- **Important symbols/config:** header field offsets/constants, `tar_writer_*`, `tar_reader_*`, fixed `RECORD_SIZE=512`.
- **Dependencies:** stdio/string/time, `slice` for returned views.
- **Integration role:** Serialization boundary between debug producer (`debug_archiver`) and consumer (`mda` parser).
- **Risks:** Reader trusts writer format and does not verify checksum (`TODO`); asserts enforce path-length constraints and can abort in debug builds; partial format support only.
- **Study notes:** Writer maintains end-of-archive two empty records after each file and backpatches file size into header on finish.

### `sources/graphics/mesa/src/intel/mda/tar.h`
- **Purpose:** Public interface for tar subset reader/writer.
- **Important symbols/config:** `tar_writer`, `tar_reader`, `tar_reader_entry`, function prototypes.
- **Dependencies:** stdio/time/bool/int types, `slice.h`.
- **Integration role:** Shared ABI between archive generation and archive inspection components.
- **Risks:** API exposes mutable structs directly; callers must respect call ordering (`start_file` then write bytes then `finish_file`).
- **Study notes:** Reader is byte-buffer based (`init_from_bytes`) rather than stream-based.

### `sources/graphics/mesa/src/intel/mda/tar_test.cpp`
- **Purpose:** Roundtrip tests for tar writer/reader correctness.
- **Important symbols/config:** small-file roundtrip, exact-record-size payload, timestamp preservation.
- **Dependencies:** GoogleTest, `tar.h`, C stdio helpers, `std::vector`.
- **Integration role:** Validates core archive invariants needed by both producer and consumer paths.
- **Risks:** Does not test malformed archives, checksum errors, or long name/prefix boundary conditions.
- **Study notes:** Confirms outputs are aligned to 512-byte records and `mtime` survives readback.

