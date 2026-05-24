# Research: sources/desktop/glib/gio/xdgmime/xdgmimeparent.h

Source group: `group-009817-ddceed0a61f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/glib/gio/xdgmime/.gitignore`
- **Purpose:** Excludes `test-mime` test artifact/binary from version control.
- **Integration role:** Keeps local test builds from polluting repo status.
- **Risk:** Minimal; if test output name changes, ignore rule may miss new artifacts.
- **Study notes:** Confirms this subtree has (or had) a standalone test executable workflow.

### `sources/desktop/glib/gio/xdgmime/meson.build`
- **Purpose:** Builds `xdgmime` as a static PIC library from all core MIME resolver modules.
- **Important config/symbols:**  
  - `-DHAVE_CONFIG_H` enables config-based feature switches.  
  - `-DXDG_PREFIX=_gio_xdg` namespaces exported/public symbols to avoid collisions.  
  - `gnu_symbol_visibility: 'hidden'` reduces external symbol surface.  
  - `-Wno-sign-conversion` suppresses warnings for legacy code assumptions.
- **Dependencies:** Meson `cc`, `configinc`, and all listed `xdgmime*.c`.
- **Integration role:** Vendorized MIME resolver embedded into GLib/GIO with symbol isolation.
- **Risk:** Warning suppression can hide genuine conversion bugs; static build may duplicate code across consumers if linked multiple times.

### `sources/desktop/glib/gio/xdgmime/xdgmime.c`
- **Purpose:** Main runtime orchestrator: initializes MIME DB sources, reload checks, and public API for MIME sniffing, aliasing, subclassing, icons, and callbacks.
- **Important symbols/configuration:**  
  - Global state: `global_hash`, `global_magic`, `alias_list`, `parent_list`, `icon_list`, `generic_icon_list`, `_caches`, `xdg_dirs`.  
  - Reload control: `need_reread`, `last_stat_time`, 5-second stat throttle.  
  - Public constants: `xdg_mime_type_unknown`, `xdg_mime_type_empty`, `xdg_mime_type_textplain`.
- **Dependencies:** Uses `xdgmimeglob`, `xdgmimemagic`, `xdgmimealias`, `xdgmimeparent`, `xdgmimeicon`, `xdgmimecache`, `xdgmimeint`.
- **Integration role:** Single entry point used by higher layers (GIO content-type detection paths) with either binary `mime.cache` fast path or text DB fallback.
- **Risks:**  
  - Explicitly not thread-safe (`FIXME`); shared mutable globals.  
  - Manual memory/path concatenation patterns are error-prone.  
  - Callback removal appears buggy (`list->next = list->prev` likely intended `list->next->prev = list->prev`).  
  - File checks ignore permission/metadata changes beyond mtime.
- **Study notes:** Understand split between cache-backed and text-backed logic first; many APIs switch behavior on `_caches != NULL`.

### `sources/desktop/glib/gio/xdgmime/xdgmime.h`
- **Purpose:** Public API contract and symbol-prefix indirection macros.
- **Important symbols/configuration:**  
  - `XDG_ENTRY`/`XDG_RESERVED_ENTRY` macro machinery for namespacing (`XDG_PREFIX`).  
  - Public MIME query/comparison/subclass/icon APIs.  
  - Deprecation note: `xdg_mime_get_mime_parents()` vs `xdg_mime_list_mime_parents()`.
- **Dependencies:** `<sys/stat.h>`, C/C++ linkage guards.
- **Integration role:** Boundary used by callers; supports embedding without global symbol collisions.
- **Risks:** API surface mixes public and semi-private helpers; consumers may accidentally rely on internals.
- **Study notes:** Prefix macros are central to understanding why symbol names differ in compiled GLib objects.

### `sources/desktop/glib/gio/xdgmime/xdgmimealias.c`
- **Purpose:** Alias table storage/load/lookup (`alias -> canonical MIME`).
- **Important symbols:** `XdgAlias`, `XdgAliasList`, `_xdg_mime_alias_read_from_file()`, `_xdg_mime_alias_list_lookup()`.
- **Dependencies:** Flat text `aliases` files, `qsort`/`bsearch`.
- **Integration role:** Supports canonicalization before equality/subclass checks.
- **Risks:** 255-byte line buffer and simplistic parsing; UTF-8 limitations noted in comments.
- **Study notes:** Lookup is efficient post-load due to sort+bsearch, but load format handling is fragile.

### `sources/desktop/glib/gio/xdgmime/xdgmimealias.h`
- **Purpose:** Private alias module interface and prefix remapping macros.
- **Important symbols:** list lifecycle, file read, lookup, dump function declarations.
- **Dependencies:** `xdgmime.h` for shared types/macros.
- **Integration role:** Internal contract consumed by `xdgmime.c`.
- **Risks:** Header comment has minor typo in copyright year text (non-functional).
- **Study notes:** Confirms alias API is intentionally private despite broad naming.

### `sources/desktop/glib/gio/xdgmime/xdgmimecache.c`
- **Purpose:** High-performance parser/query engine for binary `mime.cache` via `mmap`.
- **Important symbols/configuration:**  
  - `XdgMimeCache` (`ref_count`, `minor`, mapped `buffer/size`).  
  - Version gates: `MAJOR_VERSION=1`, `MINOR_VERSION_MIN=1`, `MAX=2`.  
  - Safety macro `OUT_OF_BOUNDS(...)` for offset/overflow/alignment checks.  
  - Core APIs for magic/glob/alias/parent/icon queries.
- **Dependencies:** OS file/mmap APIs, network byte-order conversions (`ntoh*`), shared `_caches` from `xdgmime.c`.
- **Integration role:** Preferred fast path whenever `mime.cache` exists in searched dirs.
- **Risks:**  
  - Complex binary-offset arithmetic; relies heavily on defensive bounds checks.  
  - Case-folding helper is ASCII-only (`ascii_tolower`).  
  - Without `HAVE_MMAP`, binary caches are effectively unusable (warning emitted).
- **Study notes:** Binary format access offsets (header slots: aliases/globs/magic/icons) are critical for deeper auditing.

### `sources/desktop/glib/gio/xdgmime/xdgmimecache.h`
- **Purpose:** Private declarations for cache-backed MIME engine and global `_caches`.
- **Important symbols:** cache lifecycle/query/subclass/icon APIs; external `_caches`.
- **Dependencies:** `xdgmime.h`, `struct stat`.
- **Integration role:** Bridges `xdgmime.c` to cache implementation.
- **Risks:** Global `_caches` exposure increases coupling across modules.
- **Study notes:** Some declared functions are not implemented in this file set (e.g., cache_*_equal), suggesting legacy/compat declaration carryover.

### `sources/desktop/glib/gio/xdgmime/xdgmimeglob.c`
- **Purpose:** Text glob database structures and filename pattern matching.
- **Important symbols:**  
  - `XdgGlobHash` with `literal_list`, suffix tree (`simple_node`), `full_list`.  
  - `_xdg_glob_determine_type()` classifies literal/simple/full globs.  
  - Weighted results (`MimeWeight`) with dedupe and sort.
- **Dependencies:** `fnmatch`, UTF-8 helpers from `xdgmimeint`.
- **Integration role:** Fallback path when binary cache unavailable; also conceptual mirror of cache glob lookup behavior.
- **Risks:** ASCII-only case folding, 255-byte line parsing, UTF-8 caveats.
- **Study notes:** Suffix-tree lookup for `*.ext` patterns is the key optimization in text mode.

### `sources/desktop/glib/gio/xdgmime/xdgmimeglob.h`
- **Purpose:** Private glob module API and `XdgGlobType` enum.
- **Important symbols:** file reader, hash lifecycle, lookup, append, type detection, dump.
- **Dependencies:** `xdgmime.h`.
- **Integration role:** Consumed by `xdgmime.c` and tied to magic fallback logic.
- **Risks:** API assumes valid UTF-8 input in several code paths.
- **Study notes:** Good entry point for understanding text-mode filename matching stages.

### `sources/desktop/glib/gio/xdgmime/xdgmimeicon.c`
- **Purpose:** MIME-type to icon-name mapping store/load/lookup for `icons` and `generic-icons`.
- **Important symbols:** `XdgIconList`, `_xdg_mime_icon_read_from_file()`, `_xdg_mime_icon_list_lookup()`.
- **Dependencies:** text files, `qsort`/`bsearch`.
- **Integration role:** Supplies icon metadata APIs when not using cache-backed icon tables.
- **Risks:** Same fixed-line/UTF-8 parsing limitations as alias/parent loaders.
- **Study notes:** Data model is simple sorted array; no merge conflict resolution beyond append order.

### `sources/desktop/glib/gio/xdgmime/xdgmimeicon.h`
- **Purpose:** Private icon module declarations and symbol remapping macros.
- **Important symbols:** list lifecycle/read/lookup/dump.
- **Dependencies:** `xdgmime.h`.
- **Integration role:** Internal module boundary for icon handling.
- **Risks:** Uses `XDG_ENTRY` rather than reserved macro for private funcs (worth consistency check).
- **Study notes:** Small API; easiest module to reason about quickly.

### `sources/desktop/glib/gio/xdgmime/xdgmimeint.c`
- **Purpose:** Internal utility functions (UTF-8 stepping/conversion helpers, basename extraction, text/binary fallback).
- **Important symbols:** `_xdg_utf8_skip`, `_xdg_utf8_to_ucs4`, `_xdg_convert_to_ucs4`, `_xdg_reverse_ucs4`, `_xdg_binary_or_text_fallback`.
- **Dependencies:** C library (`ctype.h`, `string.h`), `xdgmime` MIME constants.
- **Integration role:** Shared low-level helpers used by glob/magic/cache logic.
- **Risks:** `_xdg_utf8_validate()` is stubbed to always `TRUE`; invalid UTF-8 is not actually rejected.
- **Study notes:** Fallback binary-vs-text heuristic checks only first 128 bytes and control chars.

### `sources/desktop/glib/gio/xdgmime/xdgmimeint.h`
- **Purpose:** Internal type/macros/prototypes for utility layer.
- **Important symbols/configuration:**  
  - Typedefs: `xdg_unichar_t`, `xdg_uint16_t`, `xdg_uint32_t`.  
  - Endianness swap macros and UTF-8 char-step macros.
- **Dependencies:** `xdgmime.h`.
- **Integration role:** Common include for all private modules.
- **Risks:** Type-size assumptions are platform-sensitive; comments indicate missing configure checks.
- **Study notes:** Helps decode pointer arithmetic and endian conversions in cache/magic modules.

### `sources/desktop/glib/gio/xdgmime/xdgmimemagic.c`
- **Purpose:** Parser and matcher for text `magic` MIME signatures.
- **Important symbols:**  
  - `XdgMimeMagic`, `XdgMimeMagicMatch`, `XdgMimeMagicMatchlet`.  
  - State machine parser (`SECTION/MAGIC/ERROR/EOF`).  
  - Priority-ordered match insertion and nested-indent match logic.
- **Dependencies:** magic file format (`MIME-Magic\0\n` header), utility helpers, endian macros.
- **Integration role:** Content-based detection fallback (or non-cache mode), combined with glob results.
- **Risks:**  
  - Complex parser with many failure paths; uses manual memory and binary reads.  
  - Byte-swap block depends on `LITTLE_ENDIAN` compile-time definition quality.  
  - On parse errors, recovery skips until newline, potentially dropping malformed sections.
- **Study notes:** Key behavior: successful magic matches can null out conflicting glob candidates by MIME equality logic.

### `sources/desktop/glib/gio/xdgmime/xdgmimemagic.h`
- **Purpose:** Private interface for magic parser/lookup module.
- **Important symbols:** create/read/free/get-extents/lookup APIs.
- **Dependencies:** `xdgmime.h`, `<unistd.h>`.
- **Integration role:** Used by `xdgmime.c` in non-cache mode.
- **Risks:** Macro block includes `_xdg_mime_glob_read_from_file` name here, which is conceptually unrelated (consistency smell).
- **Study notes:** Focus on `lookup_data(..., mime_types[], n)` signature for magic-vs-glob reconciliation.

### `sources/desktop/glib/gio/xdgmime/xdgmimeparent.c`
- **Purpose:** MIME parent/subclass relation table loader and lookup.
- **Important symbols:** `XdgMimeParents`, `XdgParentList`, `_xdg_mime_parent_read_from_file()`, `_xdg_mime_parent_list_lookup()`.
- **Dependencies:** text `subclasses` files, dynamic arrays, `qsort`/`bsearch`.
- **Integration role:** Powers recursive subclass checks in `xdgmime.c` (text mode).
- **Risks:** 255-byte parsing limit; duplicate parent entries possible depending file content/order.
- **Study notes:** Structure is `mime -> char** parents`, sorted by mime for binary search.

### `sources/desktop/glib/gio/xdgmime/xdgmimeparent.h`
- **Purpose:** Private parent-list API declarations and macro remapping.
- **Important symbols:** read/new/free/lookup/dump functions.
- **Dependencies:** `xdgmime.h`.
- **Integration role:** Internal contract consumed by top-level MIME logic.
- **Risks:** Minor header comment typo in copyright year (non-functional).
- **Study notes:** Simple API but central for correctness of subclass and filter behavior.

