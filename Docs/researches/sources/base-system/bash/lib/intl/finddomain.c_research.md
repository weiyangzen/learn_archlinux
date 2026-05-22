# Research: sources/base-system/bash/lib/intl/finddomain.c
- Purpose: Finds/creates locale-domain lookup nodes and triggers domain loading with fallback chains.
- Important symbols/config: `_nl_find_domain`, static cache list `_nl_loaded_domains`, read/write lock `lock`, alias expansion `_nl_expand_alias`, locale splitting `_nl_explode_name`.
- Dependencies: `gettextP.h`, `loadinfo` routines, locking backend.
- Integration role: Bridge between high-level translation request and concrete catalog candidate graph returned by `_nl_make_l10nflist`.
- Risks: Correctness depends on synchronized cache mutation and proper cleanup of allocated alias/normalized codeset buffers.
- Study notes: Uses read lock for quick cache hits and write lock only when creating new locale entries.
