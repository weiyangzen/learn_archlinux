# Research: sources/desktop/gtk/po/POTFILES.skip

Source group: `group-010623-bb5fdca93995`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gtk/po/LINGUAS`
- **Purpose:** Authoritative list of locale codes for GTK’s `po/` translation catalogs; drives which `.po` files are expected/built.
- **Important symbols/config:** Plain newline-separated locale IDs (`ab`, `en_GB`, `zh_CN`, etc.); explicit maintainer rule to keep alphabetically sorted.
- **Dependencies:** Coupled to `po-properties/` (comment warns both trees must contain matching locale files); consumed by gettext/autotools i18n targets.
- **Integration role:** Gatekeeper for translation coverage and build inclusion for each language.
- **Risks:** Adding a language here without matching `po-properties` file breaks build; unsorted edits increase merge friction/review noise.
- **Study notes:** Treat as a contract file, not documentation; validate any locale add/remove against both i18n directories.

### FILE: `sources/desktop/gtk/po/Makevars`
- **Purpose:** GNU gettext configuration for GTK’s `po/` domain extraction/merge/init behavior.
- **Important symbols/config:**  
  - `DOMAIN = gtk40` (message domain)  
  - `XGETTEXT_OPTIONS` includes `_`, `N_`, context-aware markers (`C_`, `NC_`), plural keyword `g_dngettext:2,3`  
  - `USE_MSGCTXT = yes` (context keys enabled)  
  - `PO_DEPENDS_ON_POT = no`, `DIST_DEPENDS_ON_UPDATE_PO = no` (avoid forced regen on normal build/dist)
- **Dependencies:** GNU gettext toolchain (`xgettext`, `msgmerge`, `msginit`), build system variables (`top_builddir`, `subdir`).
- **Integration role:** Defines how source/UI strings become POT/PO data and how translators’ workflow is synchronized with source changes.
- **Risks:** Incorrect keyword list silently drops translatable strings or contexts; changing regen flags can destabilize reproducibility in CI/release.
- **Study notes:** Any new i18n macro in C/UI code likely requires updates here to be extractable.

### FILE: `sources/desktop/gtk/po/POTFILES.in`
- **Purpose:** Inclusion manifest of source/UI files scanned to generate translatable message template (`gtk40.pot`).
- **Important symbols/config:** Large curated path list across `gdk/`, `gsk/`, `gtk/`, `modules/`, `tools/`, `.c/.h/.ui`; includes platform backends and inspector/tooling strings.
- **Dependencies:** Parsed by gettext extraction flow using `Makevars` keyword rules; paths must remain valid relative to project root.
- **Integration role:** Main bridge between runtime/user-facing strings in code and translator-visible msgids.
- **Risks:** Missing file entry causes untranslated UI regressions; stale/renamed paths can break extraction or hide string churn; over-inclusion can add noisy/internal strings.
- **Study notes:** When reviewing i18n bugs, first verify whether the originating file is listed here (or intentionally skipped).

### FILE: `sources/desktop/gtk/po/POTFILES.skip`
- **Purpose:** Exclusion manifest for files that should not feed translation extraction.
- **Important symbols/config:** Alphabetized list heavily covering demos, examples, tests, reference test UI assets, generated inspector `.ui.h`, and utility fixtures.
- **Dependencies:** Complements `POTFILES.in`; both are interpreted by gettext tooling to form effective extraction scope.
- **Integration role:** Keeps shipped/catalog strings focused on product/runtime UX, avoiding test/demo noise and unstable fixture text.
- **Risks:** Accidentally skipping production files suppresses real translations; not skipping test/demo additions pollutes catalogs and translator workload.
- **Study notes:** For new file additions in non-runtime trees (`demos/`, `testsuite/`), decide explicitly whether to land in skip list.

### FILE: `sources/desktop/gtk/po/ab.po`
- **Purpose:** Abkhazian (`Language: ab`) translation catalog for GTK domain strings.
- **Important symbols/config:**  
  - Header metadata: bug URL, `POT-Creation-Date`, translator/team, `Plural-Forms: nplurals=2; plural=(n != 1);`  
  - Contains `msgctxt` usage (`keyboard label`, `accessibility`, `paper size`, etc.) and plural pairs (`msgid_plural` with `msgstr[0/1]`).
- **Dependencies:** Generated/merged from POT derived via `POTFILES.in` + `Makevars`; activated only if `ab` remains in `LINGUAS`.
- **Integration role:** Provides runtime localized strings for GTK dialogs/errors/controls, including backend/platform diagnostics and inspector/tool messages.
- **Risks:** Many entries shown are untranslated (`msgstr ""`) or marked fuzzy near tail, indicating incomplete/low-confidence localization; stale `POT-Creation-Date` suggests drift from current sources; incorrect fuzzy carryover can ship wrong semantics.
- **Study notes:** Prioritize high-impact UI/error paths (`file chooser`, `print`, `mount`, accessibility labels) for completion; run `msgfmt --check` and fuzzy triage before release-quality localization.

