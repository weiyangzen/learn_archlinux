# Research: sources/base-system/attr/po/Makevars

## Purpose
Provides GNU gettext `po/` directory variables and extraction policy for message catalog generation.

## Important symbols/config
- `DOMAIN = $(PACKAGE)` binds gettext domain to package name.
- Path anchors: `subdir = po`, `top_builddir = ..`.
- Extraction flags: `XGETTEXT_OPTIONS = --keyword=_ --keyword=N_`.
- Ownership/reporting metadata:
  - `COPYRIGHT_HOLDER = Silicon Graphics, Inc.`
  - `MSGID_BUGS_ADDRESS = $(PACKAGE_BUGREPORT)`
- `EXTRA_LOCALE_CATEGORIES` left empty.

## Dependencies
- Used by gettext-generated `po/Makefile.in.in` and build system.
- Depends on package-level `PACKAGE` and `PACKAGE_BUGREPORT` variables.

## Integration role
Defines how translatable strings are discovered and how POT metadata is stamped across all locale catalogs.

## Risks
- If source code uses additional translation macros beyond `_`/`N_`, strings may be silently missed.
- Historical copyright holder metadata may need governance review.

## Study notes
- File is mostly template comments plus a small set of active knobs; high leverage despite low churn.
