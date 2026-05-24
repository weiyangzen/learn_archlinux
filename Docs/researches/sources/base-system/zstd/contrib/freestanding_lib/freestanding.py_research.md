# Research: sources/base-system/zstd/contrib/freestanding_lib/freestanding.py

Source group: `group-009561-ca4ab09d0abe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/zstd/contrib/freestanding_lib/freestanding.py`

### Purpose
Builds a **freestanding** copy of zstd source by copying selected library files and rewriting them for constrained environments (custom deps/mem headers, macro hardwiring, include rewrites, optional external xxhash, optional SPDX injection).

### Important symbols and configuration
- `INCLUDED_SUBDIRS`: only `common`, `compress`, `decompress` are copied.
- `SKIPPED_FILES`: explicit exclusions (threading, pool, trace, zstdmt, etc.).
- `XXHASH_FILES`: omitted when `--xxhash` is provided.
- `FileLines`: simple read/modify/write wrapper for full-file text edits.
- `PartialPreprocessor`: partial C preprocessor evaluator for `#if/#ifdef/#ifndef/#elif/#else/#endif`.
- `Freestanding.go()`: main pipeline order:
  1. copy selected zstd sources
  2. replace `zstd_deps.h` and `mem.h`
  3. hardwire macros
  4. remove `BEGIN <EXCLUDE> ... END <EXCLUDE>` blocks
  5. rewrite includes
  6. optionally rename XXH64 symbols/type
  7. apply sed-like regex rewrites
  8. optionally add SPDX identifiers
- CLI controls:
  - `-D/-U/-R` for define/undefine/replace behavior
  - `--rewrite-include REGEX=NEW`
  - `--sed s/REGEX/FORMAT/[g]`
  - `--xxhash`, `--xxh64-prefix`, `--xxh64-state`
  - `-E` exclude markers, `--spdx`
- Forced defaults in `main()`:
  - always undefine `ZSTD_MULTITHREAD`
  - always enforce tracing off via `ZSTD_NO_TRACE` and `ZSTD_TRACE=0`

### Dependencies
- Python stdlib only: `argparse`, `os`, `re`, `shutil`, `sys`, typing.
- Expects zstd source layout and files on disk (`source-lib`, replacement `zstd_deps.h`, `mem.h`).
- Heavily text/regex-based; no C parser dependency.

### Integration role
Acts as a build-prep/conversion utility in zstd’s `contrib/freestanding_lib` flow, producing an output source tree suitable for embedding where full libc/threads/default deps are unavailable.

### Risks and edge cases
- Preprocessor handling is intentionally limited:
  - simple patterns only
  - no multiline macro logic
  - partial expression support; unresolved cases are left as-is
- Regex rewrites can overmatch or alter unintended code/comments/strings.
- `_process_sed` uses Python `str.format` semantics on regex captures; malformed format patterns can fail.
- `_hardwire_preprocessor()` appears unused/incomplete (creates `FileLines` but no mutation), suggesting dead or unfinished path.
- Exclude marker removal raises on unmatched `BEGIN/END` and can be destructive if markers are broad.
- SPDX insertion assumes non-empty files (`file.lines[0]` access).

### Study notes
- Read `PartialPreprocessor._preprocess_once()` and `_handle_if_block()` together; this is the core transformation logic.
- Understand distinction between:
  - `defs`: known-defined macros
  - `undefs`: known-undefined macros
  - `replaces`: special “replace first ifndef block with definition” behavior
- If extending behavior, add tests around nested/elif chains and regex rewrite safety before expanding pattern support.

