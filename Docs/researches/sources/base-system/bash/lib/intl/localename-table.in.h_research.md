# Research: sources/base-system/bash/lib/intl/localename-table.in.h

## Purpose
Template header defining ABI/layout for shared `locale_t`-to-category-name mapping table.

## Important Symbols / Config
- `struct locale_categories_names { const char *category_name[6]; }`.
- `struct locale_hash_node { next, locale, names }`.
- `LOCALE_HASH_TABLE_SIZE` = `101`.
- Symbol renames: `locale_hash_function/table/lock -> libintl_*` to unify gnulib/libintl visibility.
- Conditional on `HAVE_WORKING_USELOCALE && HAVE_NAMELESS_LOCALES`.

## Dependencies
- `locale.h`, `lock.h`/`glthread/lock.h`, `stddef.h`.

## Integration Role
Ensures gnulib and GNU libintl share one global hash table and lock when both override locale functions.

## Risks
- Header explicitly forbids changing hash internals/layout without symbol-versioning; ABI break risk is high.

## Study Notes
- Comments document dynamic-link symbol collision/resolution expectations (shared library behavior).
