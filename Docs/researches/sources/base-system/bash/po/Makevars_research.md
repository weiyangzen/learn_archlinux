# Research: sources/base-system/bash/po/Makevars

## Purpose
Defines package-specific gettext variables that are injected into the generated `po/Makefile` from `Makefile.in.in`.

## Important Symbols / Config
- `DOMAIN = $(PACKAGE)` binds catalog domain to package name.
- `subdir = po`, `top_builddir = $(BUILD_DIR)` anchor path assumptions.
- `XGETTEXT_OPTIONS = --keyword=_ --keyword=N_ -C` controls keyword extraction and comment handling.
- `COPYRIGHT_HOLDER = Free Software Foundation, Inc.` sets POT header ownership metadata.
- `MSGID_BUGS_ADDRESS = bug-bash@gnu.org` routes source-string issues.
- `EXTRA_LOCALE_CATEGORIES =` intentionally empty by default.

## Dependencies
- Consumed by `Makefile.in.in` placeholder insertion.
- Works with gettext utilities and POTFILES list.

## Integration Role
Provides Bash-specific policy knobs for otherwise generic gettext make logic.

## Risks
- Wrong bug address or copyright holder propagates into generated POT headers.
- Changing extraction keywords can miss translatable strings or introduce false positives.

## Study Notes
- Clean separation: generic flow in template makefile, package policy here.
