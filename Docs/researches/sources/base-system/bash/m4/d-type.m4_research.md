# Research: sources/base-system/bash/m4/d-type.m4

- Source path: sources/base-system/bash/m4/d-type.m4
- Size: 1054 bytes
- Lines: 32
- File type: M4 macro processor script text, ASCII text

## Purpose
Checks whether `struct dirent` exposes `d_type` and defines `HAVE_STRUCT_DIRENT_D_TYPE`.

## Important symbols/config
- Primary macros: gl_CHECK_TYPE_STRUCT_DIRENT_D_TYPE
- AC_REQUIRE dependencies: none
- Checks (AC_CHECK_*): none
- Cache variables: gl_cv_struct_dirent_d_type,gl_cv_struct_dirent_d_type=no gl_cv_struct_dirent_d_type=yes
- Defines (AC_DEFINE*): HAVE_STRUCT_DIRENT_D_TYPE
- Substitutions (AC_SUBST): none

## Dependencies
- Relies on standard Autoconf test primitives and gnulib/gettext macro layers visible in AC_REQUIRE and check invocations.
- Direct dependency surface in this file: none

## Integration role
Allows directory traversal code to use fast file-type hints without extra `stat` calls when available.

## Risks
- Some filesystems may return `DT_UNKNOWN` even when `d_type` exists, so compile-time availability is not full runtime guarantee.

## Study notes
Review callers for fallback `lstat` logic to avoid type misclassification.
