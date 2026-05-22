# Research: sources/base-system/bash/lib/intl/localename-table.c

## Purpose
Defines shared hash-table storage/lock used to associate `locale_t` objects with per-category locale names.

## Important Symbols / Config
- `locale_hash_function(locale_t x)`: pointer-based hash.
- `locale_hash_table[LOCALE_HASH_TABLE_SIZE]` global buckets.
- `gl_rwlock_define_initialized(, locale_lock)`.
- Entire unit active only when `HAVE_WORKING_USELOCALE && HAVE_NAMELESS_LOCALES`.

## Dependencies
- Decl API from `localename-table.h`.
- Uses `lock.h` rwlock abstraction via header chain.

## Integration Role
Backing storage for `localename.c` overrides of `newlocale/duplocale/freelocale` on platforms where locale objects do not expose names.

## Risks
- Hashing on raw pointer values assumes stable pointer identity semantics.
- Fixed bucket count (`101`) may degrade if many locale objects are created.

## Study Notes
- Has explicit non-empty dummy declaration in disabled builds to avoid empty translation unit.
