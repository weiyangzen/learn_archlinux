# Research: sources/base-system/glibc/locale/programs/charmap-kw.gperf

Source group: `group-002366-a46a728ec6f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/locale/programs/3level.h`

- **Purpose:** Macro-templated implementation of sparse 3-level lookup tables used by locale builders (notably wchar/collation structures).
- **Important symbols/config:** `TABLE`, `ELEMENT`, `DEFAULT`, optional `ITERATE`, optional `NO_ADD_LOCALE`; generated APIs `TABLE_init/get/add/(iterate)` and `add_locale_TABLE`.
- **Dependencies:** `xrealloc`, `memcmp/memcpy/free/abort`, locale serialization helpers (`start_locale_structure`, `add_locale_uint32*`, `align_locale_data`, etc.), and `struct locale_file`.
- **Integration role:** Shared compression primitive; converts sparse codepoint-indexed data into compact serialized locale payloads with block deduplication (level3 then level2).
- **Risks:** Heavy macro metaprogramming obscures type/contracts; shifts like `(1 << t->p)` / `(1 << t->q)` rely on sane `p/q`; dedup is O(n²) per level block count; VLA usage (`reorder2/3`) can stress stack on huge tables.
- **Study notes:** Track data flow as `wc -> level1 -> level2 -> level3`; `EMPTY` is sentinel for index levels, `DEFAULT` for leaf values; final serialized form stores offsets, not raw indices.

## `sources/base-system/glibc/locale/programs/charmap-dir.c`

- **Purpose:** Filesystem-facing helpers to enumerate charmap files, open plain/compressed charmaps, and extract alias names.
- **Important symbols/config:** `CHARMAP_DIR` internals (`DIR*`, normalized directory path, reusable pathname buffer); `charmap_open` tries plain, `.gz`, `.bz2`; alias parsing looks for `<code_set_name>` and `% alias`.
- **Dependencies:** POSIX dir/stat/spawn/pipe APIs, `gzip`/`bzip2` via `posix_spawnp`, `record_error`, `xmalloc/xrealloc`.
- **Integration role:** Provides discovery and I/O substrate for `charmap_read` fallback-by-name and alias resolution.
- **Risks:** External decompressor dependency and runtime PATH behavior; alias parser is line-oriented and intentionally shallow; static `empty` alias list must not be freed by callers except through provided API.
- **Study notes:** `charmap_readdir` strips `.gz`/`.bz2` from returned logical charmap name; compressed read path streams decompressor stdout via `fdopen`.

## `sources/base-system/glibc/locale/programs/charmap-dir.h`

- **Purpose:** Public interface for charmap directory traversal, charmap open, alias retrieval/free.
- **Important symbols/config:** Opaque `CHARMAP_DIR`; exported `charmap_opendir/readdir/closedir/open/aliases/free_aliases`.
- **Dependencies:** `FILE*` in signature implies stdio include requirements at include sites.
- **Integration role:** Decouples parser logic from directory/decompression implementation details.
- **Risks:** Returned name storage from `charmap_readdir` is transient per iterator call.
- **Study notes:** Callers must pair `charmap_aliases` with `charmap_free_aliases`.

## `sources/base-system/glibc/locale/programs/charmap-kw.gperf`

- **Purpose:** Source keyword list for generating perfect-hash lexer lookup for charmap grammar tokens.
- **Important symbols/config:** Maps keywords (`code_set_name`, `mb_cur_max`, `CHARMAP`, `WIDTH_*`, etc.) to `tok_*` and an extra numeric flag column.
- **Dependencies:** `gperf` generation pipeline and `locfile-token.h` token definitions.
- **Integration role:** Single source of truth for charmap lexical keywords used by parser.
- **Risks:** Manual edits to generated header without syncing `.gperf` cause drift.
- **Study notes:** Keep this file authoritative; regenerate `charmap-kw.h` when keyword set/hash options change.

## `sources/base-system/glibc/locale/programs/charmap-kw.h`

- **Purpose:** Generated perfect-hash C lookup for charmap keywords.
- **Important symbols/config:** `hash()` and `charmap_hash()`; `TOTAL_KEYWORDS=17`; ISO-646 character set guard; static `wordlist`.
- **Dependencies:** Generated from `charmap-kw.gperf` with specific `gperf` flags; `struct keyword_t`/`tok_*` definitions from lexer headers.
- **Integration role:** Fast token classification in `linereader`/parser path.
- **Risks:** Generated code contains compiler-version fallthrough conditionals and should not be hand-maintained.
- **Study notes:** Any lexical mismatch should be debugged from `.gperf` first, then regen.

## `sources/base-system/glibc/locale/programs/charmap.c`

- **Purpose:** Core charmap parser/loader for localedef, including path resolution, alias fallback, CHARMAP/WIDTH parsing, and symbol↔byte mappings.
- **Important symbols/config:** `charmap_read`, `parse_charmap`, `charmap_new_char`, `new_width`; global `enc_not_ascii_compatible`; ASCII-compatibility validation for ISO C constraints.
- **Dependencies:** `linereader`, keyword hash (`charmap_hash`), `simple-hash`, `obstack`, directory helpers (`charmap-dir.*`), global settings like `CHARMAP_PATH`, `DEFAULT_CHARMAP`, warning/error reporters.
- **Integration role:** Produces `struct charmap_t` consumed by multiple locale category compilers (collate, ctype, etc.).
- **Risks:** Large state machine with many recovery paths; some feature paths explicitly unsupported (`include`/locking states exits); range expansion mutates byte sequences and can error on overflow; duplicate symbol definitions are accepted (later ones ignored).
- **Study notes:** Parsing phases are explicit states: prolog → `CHARMAP` body → `END CHARMAP` → optional `WIDTH[_VARIABLE]`; width-variable handling has TODO-like placeholders (limited functional effect).

## `sources/base-system/glibc/locale/programs/charmap.h`

- **Purpose:** Data model and API declarations for parsed character maps.
- **Important symbols/config:** `struct charmap_t` (metadata, width rules, hash tables, obstack pool), `struct charseq` (name, UCS4, bytes), `enc_not_ascii_compatible`.
- **Dependencies:** `obstack`, `simple-hash`, `repertoire.h`, fixed-width types.
- **Integration role:** Contract between parser (`charmap.c`) and locale category compilers.
- **Risks:** Lifetime tied to `mem_pool`; stored pointers often obstack-backed; callers must not assume independent allocation for fields.
- **Study notes:** Dual hash tables (`char_table` by name, `byte_table` by byte-sequence) are central for forward/reverse lookup.

## `sources/base-system/glibc/locale/programs/config.h`

- **Purpose:** localedef-specific config overlay.
- **Important symbols/config:** `PACKAGE` set to libc intl domain; includes libc `version.h` if needed; `DEFAULT_CHARMAP` fixed to `"ANSI_X3.4-1968"`; `__LC_LAST` set to `13`; then `#include_next <config.h>`.
- **Dependencies:** build/include ordering assumptions (`include_next`), libc tree layout.
- **Integration role:** Ensures localedef uses libc-internal i18n domain and fallback charmap default.
- **Risks:** `__LC_LAST` must track category enum growth; stale value can break category iteration/serialization assumptions.
- **Study notes:** This header intentionally shadows generic config with localedef-specific constants.

## `sources/base-system/glibc/locale/programs/ld-address.c`

- **Purpose:** Parser, validator, and serializer for `LC_ADDRESS`.
- **Important symbols/config:** Embedded ISO tables from `iso-3166.def`/`iso-639.def`; `struct locale_address_t`; `address_read`, `address_finish`, `address_output`.
- **Dependencies:** token parser (`linereader`), locale loader/copy logic, locale output writer (`locfile`), error/warning framework.
- **Integration role:** Converts textual `LC_ADDRESS` fields to normalized validated locale data and writes category payload.
- **Risks:** Validation is strict for cross-field consistency (e.g., `lang_term` vs `lang_ab`, country code coherence); missing fields default silently/with warnings depending on mode; `country_isbn` accepts number or string via conversion path.
- **Study notes:** `postal_fmt` has explicit escape whitelist validation; copy-chain resolution is transitive through referenced locales.

## `sources/base-system/glibc/locale/programs/ld-collate.c`

- **Purpose:** Full `LC_COLLATE` compiler: parse collation grammar, build element/symbol graphs, resolve ranges/ellipsis/reordering, and emit compact runtime tables.
- **Important symbols/config:** Core structs `element_t`, `section_list`, `locale_collate_t`; global `nrules`; sparse table instantiations from `3level.h` (`wchead_table`, `collidx_table`, `collseq_table`); major entry points `collate_read`, `collate_finish`, `collate_output`.
- **Dependencies:** `charmap` and repertoire lookups, hash tables (`elem/sym/seq`), obstacks, locfile serialization, helper include `C-collate-seq.c`, token stream from `linereader`.
- **Integration role:** One of the most complex localedef stages; produces multibyte and wide-char collation weights, sequence indices, section/ruleset metadata, and collating-element hash tables used by libc collation runtime.
- **Risks:** Very large stateful parser with conditional-preprocessor mini-language (`ifdef`/`ifndef`/`else`), complex cursor-based reordering, and ellipsis expansion logic; correctness depends on many invariants (ordering lists, unique encodings, consistent rule counts, section linkage); heavy memory/algorithmic complexity in sequence compression and dedup.
- **Study notes:** Read in three passes mentally: parse/build graph (`collate_read`), assign orders and validate (`collate_finish`), serialize/compress (`collate_output`); `codepoint_collation` is an early-exit mode emitting minimal/default tables.

