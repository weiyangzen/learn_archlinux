# Research: sources/base-system/acl/test/test_group.c

## Purpose
Implements exported `getgrnam(_r)` and `getgrgid(_r)` replacements that read `test/test.group`, intended for LD_PRELOAD-based deterministic group lookup during tests.

## Important Symbols / Config
- Fixture path constant: `BASEDIR "/test/test.group"`.
- Core parsers:
  - `test_getgrent_r()` parses one group line and member list.
  - `test_getgr_match()` scans fixture file with predicate matching.
- Exported symbols: `getgrnam_r`, `getgrnam`, `getgrgid_r`, `getgrgid` (with `EXPORT` macro).
- Deliberate ERANGE behavior in `getgrnam_r`: returns `ERANGE` until buffer >= 170000, asserting retry growth logic in callers.

## Dependencies
- Standard C/POSIX headers (`grp.h`, stdio/string/errno).
- Build-time `BASEDIR` define from Automake.

## Integration Role
Critical test isolation component: replaces host NSS/group lookups so ACL tools emit predictable owner/group text independent of machine configuration.

## Risks
- Parser uses `strtok`/`strtok_r` with in-buffer mutation and limited validation.
- High ERANGE threshold is synthetic and can mask real-world sizing behavior differences.

## Study Notes
- Includes alignment logic to place `gr_mem` pointer array in remaining caller buffer space.
