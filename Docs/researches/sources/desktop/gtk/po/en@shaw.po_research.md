# Research: sources/desktop/gtk/po/en@shaw.po

Source group: `group-010646-7dd80ac1d710`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/po/en.po`

- **Purpose:** English locale catalog for GTK/GDK translatable UI and runtime messages. It effectively serves as an English reference catalog, with many `msgstr` left empty (fallback to `msgid`) and selective normalized labels filled (for example keyboard names like `BackSpace` → `Backspace`).
- **Important symbols/configuration:** PO header metadata (`Project-Id-Version`, dates, `Language: en`, `charset=UTF-8`, `Plural-Forms: nplurals=2; plural=(n != 1);`), contextual keys via `msgctxt` (for example `keyboard label`, `Stock label`, `print operation status`), plural entries (`msgid_plural` + `msgstr[0/1]`), and format-sensitive entries flagged `c-format`.
- **Dependencies:** GNU gettext PO tooling and GTK source extraction flow (`xgettext`/POT merge), plus GTK runtime i18n lookup keyed by `msgid`/`msgctxt`. Correct C/printf placeholders must match calling code.
- **Integration role:** Supplies translated/normalized text for many subsystems (GDK startup options, input methods, file chooser, print backends, icon cache tooling, keyboard labels, stock actions). It is a central UI text layer across desktop interaction paths.
- **Risks:** Empty `msgstr` coverage is expected for English but can hide accidental untranslated intent; placeholder or plural-form mismatches would break runtime formatting; mnemonic markers (`_`) can conflict; context-sensitive duplicates can be mistranslated if `msgctxt` is ignored.
- **Study notes:** Verify with `msgfmt --check`; audit high-risk entries (`c-format`, plural, accelerator `_` labels, keyboard `msgctxt` keys); compare with POT/template drift when updating GTK versions.

## `sources/desktop/gtk/po/en@shaw.po`

- **Purpose:** Shavian-script translation catalog for locale `en@shaw`, providing a script-variant English UI for GTK.
- **Important symbols/configuration:** Header defines `Language: en@shaw`, UTF-8, and plural rule `nplurals=2; plural=n!=1;`. Many entries include `#, fuzzy` flags (needs translator review). Uses `msgctxt`, `msgid_plural`, and many `c-format` messages with `%s/%d/%u` placeholders.
- **Dependencies:** Same gettext pipeline as other locales, plus robust Unicode handling for Shavian glyphs in editors, tooling, and runtime rendering. Correct preservation of format specifiers and mnemonic underscores remains mandatory.
- **Integration role:** Locale-specific override layer used when `en@shaw` is active; covers broad GTK surface area (dialogs, file chooser, printing, icon/theme errors, input modules, image loader diagnostics).
- **Risks:** High `fuzzy` density indicates potentially stale or partially verified translations; version skew is visible (older POT/line references than `en.po`), increasing chance of obsolete strings; mixed transliteration/English tokens may create inconsistent UX; mnemonic placement may be invalid for some translated labels.
- **Study notes:** Prioritize defuzzy pass and `msgfmt --check --check-format`; run merge/update against current POT to resolve obsolete references; test runtime rendering/input in a font stack that supports Shavian to catch display fallback issues.

