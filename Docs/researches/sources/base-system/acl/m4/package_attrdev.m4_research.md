# Research: `sources/base-system/acl/m4/package_attrdev.m4`

## Purpose
Defines reusable Autoconf macros that validate presence of the `attr` development headers/libraries required by ACL build/configure flows.

## Important Symbols / Config
- `AC_PACKAGE_NEED_ATTR_ERROR_H`: checks `attr/error_context.h`; hard-fails on absence.
- `AC_PACKAGE_NEED_ATTRIBUTES_H`: checks `attr/attributes.h` or `sys/attributes.h`; hard-fails if neither exists.
- `AC_PACKAGE_WANT_ATTRLIST_LIBATTR`: probes `attr_list` in `-lattr`; exports `have_attr_list`.
- `AC_PACKAGE_NEED_GETXATTR_LIBATTR`: requires `getxattr` in `-lattr`; sets/substitutes `libattr`.
- `AC_PACKAGE_NEED_ATTRGET_LIBATTR`: requires `attr_get` in `-lattr`; sets/substitutes `libattr`.
- `AC_PACKAGE_NEED_ATTRIBUTES_MACROS`: link-checks for `ATTR_SECURE` macro availability.

Supporting Autoconf primitives used: `AC_CHECK_HEADERS`, `AC_CHECK_LIB`, `AC_TRY_LINK`, `AC_SUBST`, `AC_MSG_CHECKING`.

## Dependencies
- Autoconf/M4 toolchain.
- System `attr` development package (headers and `libattr`).
- Shell tools used inside checks (`test`, `pwd`, `echo`, `exit`).
- Optional in-tree attr build artifact: ``../attr/libattr/libattr.la``.

## Integration Role
- Intended for inclusion from `configure.ac` in ACL-related packages.
- Centralizes prerequisite checks and human-readable fatal guidance for missing attr components.
- Exposes `libattr`/`have_attr_list` for later Makefile or conditional build logic.

## Risks
- Uses `AC_TRY_LINK` (legacy Autoconf style), which may need modernization in newer Autoconf environments.
- Hardcoded relative fallback path to ``../attr/libattr/libattr.la`` can be brittle in nonstandard source layouts.
- Direct `exit 1` in macro bodies creates immediate configure termination with limited recovery/customization.

## Study Notes
- There are two library requirement paths (`getxattr` vs `attr_get`) to support API variants across platforms/versions.
- The macros are defensive and biased toward fail-fast behavior for developer setup issues.
- Useful file for understanding historical coupling between ACL and attr projects.
