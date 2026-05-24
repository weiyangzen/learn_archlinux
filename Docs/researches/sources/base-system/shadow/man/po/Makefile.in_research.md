# Research: sources/base-system/shadow/man/po/Makefile.in

Source group: `group-004497-22e609109f3f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/man/po/LINGUAS`
- **Purpose:** Declares supported translation locales for man-page i18n and derives locale-specific file target lists.
- **Important symbols/configuration:**
  - `LINGUAS = da de fr it pl pt ro ru sv uk zh_CN`
  - `POFILES`: maps each locale to `$(srcdir)/<lang>.po`
  - `UPDATEPOFILES`: maps to `<lang>.po-update` maintenance targets
  - `DUMMYPOFILES`: maps to `<lang>.nop` helper targets
- **Dependencies:** Consumed by `Makefile.in` (included directly); relies on GNU make `patsubst`.
- **Integration role:** Central locale inventory; drives which `.po` files are distributed and updated.
- **Risks:** Locale list drift (missing new translations or retaining removed ones) silently affects build/update coverage.
- **Study notes:** This file is the single switchboard for language scope; verify it first when translation targets look incomplete.

### `sources/base-system/shadow/man/po/Makefile.in`
- **Purpose:** Full gettext/xml2po build workflow for extracting, updating, packaging, and cleaning man-page translations.
- **Important symbols/configuration:**
  - Tool vars: `MSGFMT`, `XGETTEXT`, `MSGMERGE`, `MSGINIT`, `MSGCONV`, `MSGFILTER`
  - Includes: `LINGUAS`, `XMLFILES`, `Makevars`
  - Domain artifact flow: `$(DOMAIN).pot-update` -> `$(srcdir)/$(DOMAIN).pot` -> `$(POFILES)` / `*.po-update`
  - `stamp-po` optimization avoids repeated unnecessary updates
  - `dist/dist2` ensures POT/PO inputs are packaged
- **Dependencies:**
  - External tools: `itstool`, `sed`, `grep`, `cmp`, `mktemp`, `msgmerge`, `make`, shell utilities
  - Source inputs: DocBook XML files under `$(top_srcdir)/man`, plus `login.defs.d` and injected `config.xml` entity path
- **Integration role:** Operational core linking XML man sources to gettext catalogs; defines maintainer workflow (`make update-po`) and release packaging behavior.
- **Risks:**
  - Toolchain/version sensitivity (`MSGCTXT` branch logic, `itstool` availability, sed portability).
  - XML entity injection logic may break if DocBook headers/marker comments change.
  - Temporary directory operations and in-place transforms can fail in constrained environments.
  - `MSGID_BUGS_ADDRESS`/metadata may become stale if not maintained in `Makevars`.
- **Study notes:** Read `$(DOMAIN).pot-update` recipe line-by-line; it is the critical extraction pipeline and explains most translation regeneration issues.

### `sources/base-system/shadow/man/po/Makevars`
- **Purpose:** Shared gettext variables for this PO subtree.
- **Important symbols/configuration:**
  - `DOMAIN = $(PACKAGE)-man-pages`
  - `subdir = man/po`, `top_builddir = ../..`
  - `XGETTEXT_OPTIONS = --keyword=_ --keyword=N_ --no-location`
  - `COPYRIGHT_HOLDER`, `EXTRA_LOCALE_CATEGORIES`, `MSGID_BUGS_ADDRESS`
- **Dependencies:** Imported by `Makefile.in`; values feed POT header/content and path resolution.
- **Integration role:** Policy/config layer separating project metadata from build logic.
- **Risks:** Outdated bug-report address or copyright metadata propagates into generated catalogs.
- **Study notes:** If catalog headers look wrong, check here before debugging extraction logic.

### `sources/base-system/shadow/man/po/XMLFILES`
- **Purpose:** Enumerates all XML man-page sources containing translatable strings.
- **Important symbols/configuration:**
  - `XMLFILES` multiline list of `$(top_srcdir)/man/*.xml` entries (commands, formats, library docs).
- **Dependencies:** Included by `Makefile.in`; consumed by `$(DOMAIN).pot-update`.
- **Integration role:** Defines translation coverage boundary for man documentation.
- **Risks:** Missing files cause untranslated docs; stale paths break extraction runs; manual list maintenance is error-prone when man pages are added/renamed.
- **Study notes:** When translation gaps appear in specific man pages, first verify their XML path is present in this list.

