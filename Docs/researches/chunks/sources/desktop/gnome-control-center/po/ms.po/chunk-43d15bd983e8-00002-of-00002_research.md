## `sources/desktop/gnome-control-center/po/ms.po` (chunk `...00002-of-00002`)

**Purpose**
- Malay (`ms`) gettext catalog content for GNOME Control Center UI strings.
- This chunk is dominated by **obsolete/deprecated entries** (`#~`) and some `#, fuzzy` markers, indicating historical translations kept for reference/merge history.

**Important symbols / configuration**
- `msgid` / `msgstr`: source string to Malay translation mapping.
- `#~`: obsolete entry (normally not used in generated runtime `.mo` catalogs).
- `#, fuzzy`: translation marked uncertain/outdated by gettext tooling.
- Plurals: `msgid_plural` with `msgstr[0]`, `msgstr[1]`.
- Placeholder-sensitive strings: `%s`, `%d`, `%u`, plus markup (`<b>`, `<span>`) and mnemonic underscores (`_File`, `_Edit`) that must remain structurally valid.

**Dependencies**
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and GNOME i18n build flow.
- Runtime consumers are GNOME Control Center modules/capplets (keyboard, mouse, themes, accessibility, proxy, screensaver, etc.) that look up exact `msgid`s.

**Integration role**
- Provides localized UI/error/help text across many legacy control-center domains.
- In this specific chunk, entries appear mostly archival; active runtime localization likely depends more on non-`#~` entries elsewhere in the file.

**Risks**
- Obsolete/fuzzy strings can hide untranslated or regressed text when upstream `msgid`s change.
- Placeholder/markup/mnemonic mismatches can cause runtime formatting bugs or broken shortcuts.
- Visible translation quality issues/typos in some strings suggest potential UX inconsistency if similar text remains active in non-obsolete sections.

**Study notes**
- Verify active (non-`#~`) entries in the other chunk(s) before drawing coverage conclusions.
- Run `msgfmt --check` and placeholder checks to catch structural errors.
- Compare against current upstream POT to decide what obsolete/fuzzy entries can be cleaned or refreshed.
