# Research: sources/base-system/shadow/po/POTFILES.in

Source group: `group-004514-0283cd8f9bc8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/po/LINGUAS`
- **Purpose:** Declares which locale catalogs are part of this package’s i18n set.
- **Important symbols/config:** Plain newline-separated locale codes (`bs`, `ca`, …, `zh_CN`, `zh_TW`); this list is the inclusion gate for translation build/install.
- **Dependencies:** GNU gettext/autotools translation workflow reads this file.
- **Integration role:** Controls which `.po` files are processed into `.mo` files during build/distribution.
- **Risks:** Missing locale code here means an existing `.po` won’t be built; extra code without matching `.po` can cause build noise.
- **Study notes:** Compare this list against actual `po/*.po` files and release expectations before adding/removing languages.

### `sources/base-system/shadow/po/Makevars`
- **Purpose:** Shared gettext configuration for the `po/` subtree.
- **Important symbols/config:**
  - `DOMAIN=$(PACKAGE)` binds message domain to package name.
  - `subdir=po`, `top_builddir=..` define relative build layout.
  - `XGETTEXT_OPTIONS=--keyword=_ --keyword=N_ --no-location` controls extraction and omits source line references.
  - `COPYRIGHT_HOLDER=Free Software Foundation, Inc.`
  - `MSGID_BUGS_ADDRESS=pkg-shadow-devel@lists.alioth.debian.org`
  - `MSGMERGE += --previous` and `MSGMERGE_UPDATE += --previous` preserve previous msgids on merge.
- **Dependencies:** GNU gettext tools (`xgettext`, `msgmerge`) and package build system variables (`PACKAGE`).
- **Integration role:** Central policy for catalog extraction/merge behavior across all languages.
- **Risks:** `--no-location` reduces translator traceability; bug-report address appears legacy (`lists.alioth.debian.org`) and may be stale.
- **Study notes:** If translation maintenance is active, verify contact address and decide whether location metadata tradeoff is still desired.

### `sources/base-system/shadow/po/POTFILES.in`
- **Purpose:** Authoritative list of source files scanned for translatable strings.
- **Important symbols/config:** Enumerates many `lib/*.c` and `src/*.c` units (`login`, `passwd`, `useradd`, `usermod`, etc.), defining extraction coverage.
- **Dependencies:** `xgettext` consumes this list to build the POT template.
- **Integration role:** Connects C sources to i18n pipeline; missing entries mean untranslated runtime strings.
- **Risks:** Drift when new source files are added/renamed; untranslated UX regressions if list is incomplete.
- **Study notes:** During feature work, update this file alongside new CLI/user-facing strings and re-run POT generation.

### `sources/base-system/shadow/po/bs.po`
- **Purpose:** Bosnian translation catalog for shadow utilities.
- **Important symbols/config:**
  - Header shows `Language: bs`, plural rule with 3 forms.
  - `POT-Creation-Date: 2025-12-30`, but `PO-Revision-Date: 2004-05-09` indicates very old maintenance.
  - Many entries are empty `msgstr ""` and/or marked `#, fuzzy`.
- **Dependencies:** Built by gettext into runtime message catalog for Bosnian locale.
- **Integration role:** Localized output for account/group/password management commands.
- **Risks:** High translation incompleteness/staleness; fallback to English likely for many messages; fuzzy/empty strings can degrade UX consistency.
- **Study notes:** Prioritize `msgfmt --check` and completion/fuzzy cleanup; age mismatch suggests this catalog is effectively unmaintained.

### `sources/base-system/shadow/po/ca.po`
- **Purpose:** Catalan translation catalog for shadow utilities.
- **Important symbols/config:**
  - Header shows active maintenance (`PO-Revision-Date: 2024-08-11`, translator/team metadata, `Plural-Forms: nplurals=2`).
  - Broad coverage of current CLI/help/error strings.
  - Contains some `#, fuzzy` entries and many obsolete `#~` historical entries.
- **Dependencies:** Gettext compile/install path for Catalan locale.
- **Integration role:** Provides near-complete localized user/admin messaging for shadow command suite.
- **Risks:** Fuzzy strings may still need review; obsolete backlog increases maintenance noise and can hide drift.
- **Study notes:** Catalog quality appears significantly better than `bs.po`; run targeted fuzzy review after each POT refresh to keep it production-grade.

