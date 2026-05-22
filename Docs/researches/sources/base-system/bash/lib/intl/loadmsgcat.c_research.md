# Research: sources/base-system/bash/lib/intl/loadmsgcat.c
- Purpose: Loads, validates, and materializes `.mo` catalogs into `loaded_domain` runtime structures, including optional sysdep-string expansion and conversion-cache lifecycle.
- Important symbols/config: `_nl_load_domain`, `_nl_unload_domain` (glibc), `get_sysdep_segment_value`, global `_nl_msg_cat_cntr`; mmap/read fallback, magic/revision checks, hash table setup, plural header parsing via `EXTRACT_PLURAL_EXPRESSION`.
- Dependencies: `gmo.h`, `gettextP.h`, `hash-string.h`, `plural-exp.h`, platform I/O/mmap/locking APIs, optional libc gconv/iconv paths.
- Integration role: Data-plane backend feeding `dcigettext` lookups (`_nl_find_msg`) with parsed catalog metadata and conversion caches.
- Risks: Most security-sensitive parser in this subset: malformed file handling, bounds/offset validation, and platform I/O differences are critical. Many compile-time branches increase maintenance risk.
- Study notes: Supports major revisions 0/1, with minor 1 handling system-dependent segments and augmented in-memory hash tables.
