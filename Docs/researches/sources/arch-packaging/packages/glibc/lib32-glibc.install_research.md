# Research: sources/arch-packaging/packages/glibc/lib32-glibc.install

## Purpose
Lifecycle hooks for `lib32-glibc` cache management.

## Important symbols/config
- `post_install()` delegates to `post_upgrade()`.
- `post_upgrade()` regenerates 32-bit gconv cache:
  - `iconvconfig --nostdlib -o /usr/lib32/gconv/gconv-modules.cache /usr/lib32/gconv`
- `pre_remove()` deletes the cache file.

## Dependencies
- `iconvconfig` binary and installed `/usr/lib32/gconv` modules.

## Integration role
- Keeps 32-bit iconv module cache synchronized across installs/upgrades/removal.

## Risks
- Missing cache regeneration can degrade conversion performance or break certain charsets.
- Stale cache file on removal could reference missing modules.

## Study notes
- Explicit `--nostdlib` confines cache generation to multilib path.
