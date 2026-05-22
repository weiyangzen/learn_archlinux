# Research: sources/base-system/acl/libacl/Makemodule.am

## Purpose
Autotools module fragment that defines how `libacl.la` is built, versioned, and linked in the ACL project.

## Important symbols/config
- `LT_CURRENT`, `LT_AGE`, `LTVERSION`: libtool ABI version triplet.
- `POSIX_CFILES`, `LIBACL_CFILES`, `INTERNAL_CFILES`: source grouping by public POSIX API, extra libacl API, and internal helpers.
- `libacl_la_LIBADD = -lattr libmisc.la $(LTLIBINTL)`: runtime link dependencies.
- `libacl_la_CFLAGS` force-includes `perm_copy.h` feature macros.

## Dependencies
- Autotools/libtool variables.
- `exports` version script and `libmisc.la`.
- System libattr and gettext/libintl.

## Integration role
This file is the build graph root for all source files in this batch; it determines what gets compiled into `libacl` and which symbols are version-script controlled.

## Risks
- Wrong `LTVERSION` values can break ABI compatibility guarantees.
- If source lists diverge from actual files, APIs may disappear silently from builds.

## Study notes
The source partitioning (`POSIX` vs `LIBACL` vs `INTERNAL`) mirrors API stability levels and is useful when tracing public vs private codepaths.
