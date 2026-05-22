# Research: sources/base-system/bash/lib/intl/dcigettext.c
- Purpose: Core gettext engine: locale resolution, domain binding lookup, catalog selection, message lookup, plural selection, and charset conversion cache.
- Important symbols/config: `DCIGETTEXT`/`gl_dcigettext`, `_nl_find_msg`, `plural_lookup`, `guess_category_value`, `get_output_charset`; translation cache tree (`known_translation_t`, `root`, `tree_lock`); global binding/default domain state; `_nl_state_lock`.
- Dependencies: `gettextP.h`, `plural-exp.h`, `eval-plural.h`, `hash-string.h`, `loadmsgcat` via `_nl_load_domain`, locale helpers, optional `iconv`/glibc gconv, optional `tsearch` fallback.
- Integration role: Central orchestration node called by all public gettext wrappers (`gettext`, `dgettext`, `dngettext`, etc.).
- Risks: High complexity and heavy conditional compilation (_LIBC, IN_LIBGLOCALE, Windows/EMX, iconv availability). Thread-safety and cache invalidation correctness hinge on lock discipline and `_nl_msg_cat_cntr` updates.
- Study notes: Fallback order is `LANGUAGE` list -> locale categories -> platform defaults; secure mode blocks directory-containing locale tokens.
