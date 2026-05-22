# Research: sources/base-system/attr/libattr/libattr.h

## Purpose
Small internal forced-include header that supplies compile-time feature defines and self-provided capability macros.

## Important symbols/config
- Defines:
  - `HAVE_ATTR_LIBATTR_H 1`
  - `HAVE_CONFIG_H 1`
  - `HAVE_FGETXATTR 1`
  - `HAVE_FLISTXATTR 1`
  - `HAVE_FSETXATTR 1`
  - `HAVE_GETXATTR 1`
  - `HAVE_LISTXATTR 1`
  - `HAVE_SETXATTR 1`

## Dependencies
- No includes; consumed via compiler flag `-include libattr/libattr.h` from `Makemodule.am`.

## Integration role
For this build, it hardcodes feature availability assumptions used by conditional compilation in copy helpers and related units. It also enforces consistent `HAVE_CONFIG_H` behavior.

## Risks
- Hardcoded feature macros can diverge from actual platform capabilities if reused outside intended build context.
- Because include is forced for all library sources, accidental edits can have broad, non-obvious compile-time impact.

## Study notes
- This file is intentionally minimal and acts as a local feature contract for the packaged build, not a general public header.
