# Research: sources/base-system/glibc/locale/programs/locfile-kw.gperf

Source group: `group-002368-ff422b64ab87`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/locale/programs/linereader.h`
- **Purpose:** Core lexer-facing line reader/token container for locale/charmap/repertoire parsers.
- **Important symbols/config:** `struct token`, `struct linereader`, `kw_hash_fct_t`, inline helpers `lr_getc/lr_ungetc/lr_ungetn/lr_error`.
- **Dependencies:** `charmap.h`, `locfile-token.h`, `repertoire.h`, `record-status.h`, GNU `error`/`libintl`.
- **Integration role:** Shared low-level input API used by `locfile.c`, `repertoire.c`, and category parsers.
- **Risks:** Fixed `charcode.bytes[16]` assumes max encoded char width; overlong encodings are rejected/unsupported.
- **Study notes:** `lr_error` temporarily switches locale (`push_locale/pop_locale`) before formatting diagnostics.

### `sources/base-system/glibc/locale/programs/locale-spec.c`
- **Purpose:** Handles non-standard/special `locale` query names.
- **Important symbols/config:** `locale_special(...)`; current special handlers are compiled out with `#if 0`.
- **Dependencies:** `localeinfo.h`, GNU `error`, gettext.
- **Integration role:** Fallback called from `locale.c::show_info` when standard category/item lookup fails.
- **Risks:** Effectively always errors on unknown name today; dormant code suggests legacy debugging paths.
- **Study notes:** Keeps extension point alive without exposing unstable output formats.

### `sources/base-system/glibc/locale/programs/locale.c`
- **Purpose:** CLI implementation of POSIX `locale` utility (query env/category values, list locales/charmaps).
- **Important symbols/config:** argp options (`-a/-m/-c/-k/-v`), `category[]` built from `categories.def`, archive path `COMPLOCALEDIR/locale-archive`.
- **Dependencies:** `localeinfo.h`, `charmap-dir.h`, `locarchive.h`, `record-status.h`, `xmalloc`.
- **Integration role:** Read-only consumer of installed locale files/archive; coordinates diagnostics and formatting.
- **Risks:** Heavy manual parsing of `locale.alias`; many filesystem paths/mmap assumptions; behavior differs in verbose mode.
- **Study notes:** `setlocale_diagnostics()` adds LOCPATH warning only after prior `setlocale` failure.

### `sources/base-system/glibc/locale/programs/localedef.c`
- **Purpose:** Main `localedef` driver: parse inputs, build categories, emit locale files/archive entries.
- **Important symbols/config:** global mode flags (`no_archive`, `add_to_archive`, `replace_archive`, etc.), warning toggles via `--warnings/--no-warnings`, output path normalization.
- **Dependencies:** `localedef.h`, `charmap.h`, `locfile.h`, `record-status` globals, archive APIs.
- **Integration role:** Orchestrates full compile pipeline and archive management commands.
- **Risks:** Complex mode matrix (build vs archive ops), subtle locale-name/codeset normalization rules, circular copy detection depends on bitmasks.
- **Study notes:** Exit semantics follow POSIX: warnings can yield exit code 1 with output produced.

### `sources/base-system/glibc/locale/programs/localedef.h`
- **Purpose:** Shared types/constants/APIs for localedef and locale archive tooling.
- **Important symbols/config:** locale bitmasks (`CTYPE_LOCALE`…`ALL_LOCALES`), `struct localedef_t`, archive function prototypes.
- **Dependencies:** `record-status.h`, `repertoire.h`, `locarchive.h`, xmalloc/xasprintf headers.
- **Integration role:** Central contract between parser, category modules, and archive writer.
- **Risks:** Bitmask uses `1 << LC_*`; assumes category IDs remain within int width.
- **Study notes:** `categories[]` union stores per-category opaque pointers plus metadata (`len`, `copy_name`).

### `sources/base-system/glibc/locale/programs/locarchive.c`
- **Purpose:** Locale archive create/open/resize/add/delete/list implementation.
- **Important symbols/config:** `struct locarhead` layout handling via `GET/SET/INC`, `RESERVE_MMAP_SIZE`, dedup via MD5 sumhash, name hash insertion/replacement.
- **Dependencies:** `locarchive.h`, `localedef.h`, `locfile.h`, `md5.h`, `hashval.h`, intl name parsing (`explodename.c`, `l10nflist.c`).
- **Integration role:** Backing store for installed locales when `localedef` archives output.
- **Risks:** High complexity in mmap remap/resize/locking/concurrency; archive corruption risk if invariants break.  
  Suspicious expression: `if (GET (namehashent->locrec_offset == 0))` appears precedence-incorrect and worth verification.
- **Study notes:** Supports alias fan-out and payload dedup across locale categories for space efficiency.

### `sources/base-system/glibc/locale/programs/locfile-kw.gperf`
- **Purpose:** Source keyword table for locale definition lexer perfect-hash generation.
- **Important symbols/config:** maps textual directives to `enum token_t` (179 keywords).
- **Dependencies:** `locfile-token.h`, gperf toolchain.
- **Integration role:** Authoritative token dictionary used to generate `locfile-kw.h`.
- **Risks:** Manual token edits must remain consistent with enum and parser expectations.
- **Study notes:** Covers all LC_* sections plus preprocessor-like directives (`ifdef/endif/...`).

### `sources/base-system/glibc/locale/programs/locfile-kw.h`
- **Purpose:** Generated perfect-hash lookup (`locfile_hash`) from gperf input.
- **Important symbols/config:** `hash(...)`, static `wordlist[]`, compile-time character-set guard, `TOTAL_KEYWORDS 179`.
- **Dependencies:** generated from `locfile-kw.gperf`, includes `locfile-token.h`.
- **Integration role:** Fast keyword resolution in `locfile.c` line reader.
- **Risks:** Generated artifact; manual edits are fragile and overwritten.
- **Study notes:** Collision-free table (`duplicates = 0`) for configured key positions.

### `sources/base-system/glibc/locale/programs/locfile-token.h`
- **Purpose:** Token enum + keyword metadata struct for locale/charmap parsing.
- **Important symbols/config:** `enum token_t` (syntax, section, item, control directives), `struct keyword_t`.
- **Dependencies:** none beyond standard headers.
- **Integration role:** Shared lexer/parser vocabulary across locale program modules.
- **Risks:** Enum order dependencies are explicitly documented for ctype class block.
- **Study notes:** `keyword_t` has extra fields for locdef semantic grouping beyond pure tokenization.

### `sources/base-system/glibc/locale/programs/locfile.c`
- **Purpose:** Locale source parser coordinator + category output/check orchestration.
- **Important symbols/config:** `locfile_read`, `check_all_categories`, `write_all_categories`, hard-link optimization helpers, `swap_endianness_p`.
- **Dependencies:** `localedef.h`, `localeinfo.h`, `locfile.h`, `simple-hash.h`, `locfile-kw.h`, `md5.h`.
- **Integration role:** Core bridge from parsed locale definitions to per-category binary files/archive blobs.
- **Risks:** Many filesystem operations (create/unlink/link/rename); hard-link optimization can be platform-sensitive.
- **Study notes:** If archiving (`!no_archive`), `write_locale_data` buffers binary category images in-memory (`to_archive`) instead of writing files.

### `sources/base-system/glibc/locale/programs/locfile.h`
- **Purpose:** Public interfaces/macros for locale file parsing/serialization and category modules.
- **Important symbols/config:** `struct locale_file`, `SYNTAX_ERROR`, endian helpers (`set_big_endian`, `maybe_swap_uint32*`), per-category read/finish/output prototypes.
- **Dependencies:** `linereader.h`, `localedef.h`, obstack.
- **Integration role:** Hub header tying together all locale category implementations.
- **Risks:** Endianness behavior controlled by global `swap_endianness_p`; incorrect state leaks affect all outputs.
- **Study notes:** Supports structured element assembly (`start_locale_structure/prelude`) for binary layout control.

### `sources/base-system/glibc/locale/programs/md5-block.c`
- **Purpose:** MD5 compression function implementation for 64-byte blocks.
- **Important symbols/config:** round macros `FF/FG/FH/FI`, cyclic rotate macro, RFC 1321 constants.
- **Dependencies:** included by `md5.c`; expects `SWAP` and `struct md5_ctx` definitions.
- **Integration role:** Crypto primitive used for locale archive dedup checksums.
- **Risks:** Macro-heavy code is performance-focused but hard to audit/modify safely.
- **Study notes:** Assumes `len % 64 == 0`; caller enforces chunking.

### `sources/base-system/glibc/locale/programs/md5.c`
- **Purpose:** MD5 context lifecycle and buffer processing utilities.
- **Important symbols/config:** `__md5_init_ctx`, `__md5_process_bytes`, `__md5_finish_ctx`, `__md5_buffer`.
- **Dependencies:** `md5.h`, endian handling macros, includes `md5-block.c`.
- **Integration role:** Hash provider for archive dedup and content identity.
- **Risks:** MD5 is cryptographically weak (acceptable here for dedup/integrity-ish use, not security auth).
- **Study notes:** Maintains little-endian digest output regardless of host endian.

### `sources/base-system/glibc/locale/programs/md5.h`
- **Purpose:** MD5 API/types for locale programs.
- **Important symbols/config:** `MD5_DIGEST_SIZE`, `struct md5_ctx`, low-level and convenience function declarations.
- **Dependencies:** `<stdint.h>`.
- **Integration role:** Shared interface for `locarchive.c`, `locfile.c`, and md5 implementation.
- **Risks:** Alignment caveats documented for result buffer writes.
- **Study notes:** API split allows streaming updates and one-shot hashing.

### `sources/base-system/glibc/locale/programs/record-status.c`
- **Purpose:** Centralized warning/error/verbose reporting with counters and locale-safe formatting.
- **Important symbols/config:** globals `recorded_warning_count`, `recorded_error_count`, `be_quiet`, `verbose`, warning toggles.
- **Dependencies:** GNU `error` API, locale APIs, `record-status.h`.
- **Integration role:** Shared diagnostics substrate used by `localedef`/parsers.
- **Risks:** Uses global mutable state; not thread-safe (acceptable for single-process CLI flow).
- **Study notes:** Fatal errors print even under `--quiet`; nonfatal warnings still increment counts when suppressed.

### `sources/base-system/glibc/locale/programs/record-status.h`
- **Purpose:** Declarations for diagnostic counters, controls, and locale save/restore helpers.
- **Important symbols/config:** `record_*` prototypes, `struct locale_state`.
- **Dependencies:** stdio/stdbool.
- **Integration role:** Include point for all modules needing consistent error semantics.
- **Risks:** Consumers rely on shared globals; ordering/initialization matters.
- **Study notes:** `push_locale/pop_locale` are used to format messages in user locale without permanently changing parser locale state.

### `sources/base-system/glibc/locale/programs/repertoire.c`
- **Purpose:** Parser and lookup cache for repertoire maps (symbolic names ↔ UCS4, plus sequence memoization).
- **Important symbols/config:** `repertoire_read`, `repertoire_new_char`, `repertoire_find_*`, trees `known`/`unavailable`.
- **Dependencies:** `linereader.h`, `charmap.h`, `repertoire.h`, `simple-hash.h`, `localedef.h`.
- **Integration role:** Supports locale/charmap parsing when repertoire mappings are referenced.
- **Risks:** Range-expansion path is delicate; code shows a suspicious `buf` use in `repertoire_new_char` range loop (appears uninitialized).
- **Study notes:** Honors `I18NPATH` fallback search logic similarly to locale source loader.

### `sources/base-system/glibc/locale/programs/repertoire.h`
- **Purpose:** Repertoire data model and lookup API.
- **Important symbols/config:** `struct repertoire_t` with three hash tables, sentinel constants `ILLEGAL_CHAR_VALUE`/`UNINITIALIZED_CHAR_VALUE`.
- **Dependencies:** obstack, `simple-hash.h`, `charmap.h`.
- **Integration role:** Shared contract used by parser/token translation layers.
- **Risks:** Hash-backed storage lifetime tied to `mem_pool`; callers must not outlive repertoire object.
- **Study notes:** `seq_table` is for UCS4→byte-sequence memoization.

### `sources/base-system/glibc/locale/programs/simple-hash.c`
- **Purpose:** Generic open-addressing hash table with rehashing and iteration.
- **Important symbols/config:** `init_hash`, `insert_entry`, `find_entry`, `set_entry`, `iterate_table`, `next_prime`.
- **Dependencies:** `simple-hash.h`, `hashval.h`, obstack, xmalloc.
- **Integration role:** Utility container for charmap/repertoire and related parsers.
- **Risks:** Not thread-safe; collision behavior depends on `compute_hashval`; no delete operation (only rebuild by resize).
- **Study notes:** Keeps linked circular order (`first`/`next`) to support deterministic table iteration.

### `sources/base-system/glibc/locale/programs/simple-hash.h`
- **Purpose:** Hash table type and API declarations.
- **Important symbols/config:** `struct hash_table` fields (`size`, `filled`, `first`, `table`, `mem_pool`), hash/prime utilities.
- **Dependencies:** obstack, stdint.
- **Integration role:** Imported by parser/data modules requiring lightweight keyed maps.
- **Risks:** Interface exposes internals, so callers can inadvertently violate invariants.
- **Study notes:** Keys are raw byte sequences (`void* + keylen`), not only C strings.

### `sources/base-system/glibc/locale/programs/xasprintf.c`
- **Purpose:** Checked `asprintf` wrapper that exits on OOM.
- **Important symbols/config:** `xasprintf(format, ...)`.
- **Dependencies:** stdio/stdarg, gettext, GNU `error`.
- **Integration role:** Safer formatting helper used in CLI/help text paths.
- **Risks:** Hard-exit behavior unsuitable for library-style recovery flows (fine for tool binaries).
- **Study notes:** Minimal utility, no special locale handling beyond gettext in error path.

### `sources/base-system/glibc/locale/programs/xmalloc.c`
- **Purpose:** Checked allocation wrappers (`xmalloc/xcalloc/xrealloc`) with OOM termination.
- **Important symbols/config:** `xmalloc_exit_failure` default exit code 4, `fixup_null_alloc`.
- **Dependencies:** stdlib, gettext, `error.h`.
- **Integration role:** Common allocation primitive across locale programs.
- **Risks:** Process-exit on allocation failure; zero-size allocation semantics forced to non-NULL.
- **Study notes:** Legacy GNU style; centralizes memory-exhaustion messaging.

### `sources/base-system/glibc/locale/programs/xstrdup.c`
- **Purpose:** Checked strdup implementation via `xmalloc`.
- **Important symbols/config:** `xstrdup(char *string)`.
- **Dependencies:** string headers and external `xmalloc`.
- **Integration role:** Small utility for callers needing guaranteed allocation or fatal exit.
- **Risks:** Non-const parameter type (`char *`) is outdated and may force casts at callsites.
- **Study notes:** Straight wrapper: allocate `strlen+1`, then `strcpy`.

