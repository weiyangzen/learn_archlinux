# Research: sources/base-system/acl/po/Makevars

## Purpose
Provides gettext Makefile variables for the ACL `po/` directory: domain naming, source traversal assumptions, extraction keywords, and translator metadata.

## Important Symbols / Config
- `DOMAIN = $(PACKAGE)` sets message domain to package name.
- `subdir = po`, `top_builddir = ..` anchor build-tree layout.
- `XGETTEXT_OPTIONS = --keyword=_ --keyword=N_` controls string extraction markers.
- `COPYRIGHT_HOLDER = Silicon Graphics, Inc.` sets header owner in generated POT.
- `MSGID_BUGS_ADDRESS = $(PACKAGE_BUGREPORT)` routes translation-msgid issue reports.
- `EXTRA_LOCALE_CATEGORIES =` left empty (only `LC_MESSAGES` expected).

## Dependencies
- GNU gettext (`xgettext`, intl make rules).
- Autotools variables (`PACKAGE`, `PACKAGE_BUGREPORT`).

## Integration Role
Core config bridge between ACL source code and generated POT/PO lifecycle.

## Risks
- Header metadata can become legally/process outdated if copyright holder or bug address changes.
- Keyword list is minimal; any nonstandard translation macro would be silently missed.

## Study Notes
This file is mostly stock gettext template content, but the explicit ownership/bug-routing lines are policy-bearing and should be reviewed during upstream version bumps.
