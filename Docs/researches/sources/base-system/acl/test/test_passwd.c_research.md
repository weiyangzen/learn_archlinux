# Research: sources/base-system/acl/test/test_passwd.c

## Purpose
Provides exported `getpwnam(_r)` and `getpwuid(_r)` overrides backed by `test/test.passwd`, used via LD_PRELOAD to stabilize passwd lookups in tests.

## Important Symbols / Config
- Fixture path constant: `BASEDIR "/test/test.passwd"`.
- Parsing routines:
  - `test_getpwent_r()` parses colon-separated passwd entries.
  - `test_getpw_match()` scans fixture for name/uid predicate.
- Exported symbols: `getpwnam_r`, `getpwnam`, `getpwuid_r`, `getpwuid`.
- Synthetic ERANGE stress behavior in `getpwnam_r` with `buflen < 170000`.

## Dependencies
- Standard C/POSIX headers (`pwd.h`, stdio/string/errno).
- Build-provided `BASEDIR` define.

## Integration Role
Ensures stable uid/name resolution for ACL output and identity parsing tests, independent of host account database.

## Risks
- Contains suspicious assignment `last_buflen =- 1;` (equivalent to `-1` assignment) that is easy to misread and may indicate historical typo.
- Line parsing is simplistic and trusts fixture formatting.

## Study Notes
- Mirrors `test_group.c` strategy, including intentional ERANGE behavior to exercise caller retry logic.
