# Research: sources/desktop/gtk/po/ku.po

Source group: `group-010673-a98359149772`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/po/ku.po`

- **Purpose**: Kurdish (`ku`) gettext catalog for GTK UI/runtime strings across GDK, GTK widgets, file chooser, print stack, input methods, and tooling (`updateiconcache`, print backends, etc.).
- **Important symbols/config**:
  - Header metadata: `Language: ku`, `charset=UTF-8`, `Plural-Forms: nplurals=2; plural=n != 1`.
  - Uses `msgctxt` heavily (`keyboard label`, `Stock label`, `print operation status`, etc.) to disambiguate identical English `msgid`s.
  - Contains plural entries (`msgid_plural` + `msgstr[0/1]`), format strings (`%s`, `%d`, `%H:%M`), and many accelerator markers (`_`).
  - Includes `#, fuzzy` flags and many `#~` obsolete entries (legacy removed strings).
- **Dependencies**:
  - GNU gettext toolchain (`msgfmt`, merge/update workflows).
  - GTK/GDK source domains referenced in comments (`../gtk/...`, `../gdk/...`, `../modules/...`) indicate extraction origin.
- **Integration role**:
  - Loaded at runtime via locale selection to localize GTK apps; covers core dialogs, accessibility labels, keyboard names, printing UI, and error paths.
- **Risks**:
  - Fuzzy/untranslated entries can produce wrong or fallback English text.
  - Placeholder/format-string mismatches (`%s/%d`, markup like `<a href=...>`) can break rendering or cause runtime format issues.
  - Large obsolete block (`#~`) increases maintenance noise and review complexity.
  - Some translations appear stylistically inconsistent/possibly stale against newer GTK string sets.
- **Study notes**:
  - Prioritize auditing `fuzzy` and empty `msgstr`.
  - Validate plural behavior (`n!=1`) in real UI flows.
  - Check accelerator collisions after translation (`_` mnemonics).
  - Consider pruning obsolete entries if workflow permits cleaner maintenance.

## `sources/desktop/gtk/po/ky.po`

- **Purpose**: Kyrgyz (`ky`) gettext catalog for GTK+, newer template snapshot than `ku` (2012 metadata), spanning core toolkit UI and newer GTK3-era surfaces (e.g., app chooser, color chooser/editor, lock button).
- **Important symbols/config**:
  - Header metadata: `Language: ky`, `Plural-Forms: nplurals=1; plural=0;` (single plural form for all counts).
  - Extensive use of `msgctxt`, pluralizable messages, and format placeholders.
  - Many entries remain untranslated (`msgstr ""`), while a subset is translated (notably some stock labels and print/backend terms).
- **Dependencies**:
  - Same gettext/GTK localization pipeline; strings sourced from GTK/GDK/modules and print backends.
  - Depends on correct locale runtime setup for `ky`.
- **Integration role**:
  - Provides Kyrgyz UI text for toolkit-level components used by many desktop apps.
  - Because catalog includes foundational widgets/dialogs, coverage quality directly affects broad UX consistency.
- **Risks**:
  - High untranslated volume means frequent English fallback and mixed-language UI.
  - `nplurals=1` must match Kyrgyz locale expectations; any mismatch with linguistic rules would cause incorrect plural rendering.
  - As with all PO catalogs, format-token or mnemonic mistakes can cause broken messages or awkward shortcuts.
- **Study notes**:
  - Triage untranslated entries by high-visibility modules first (`gtkfilechooser*`, `gtkprint*`, common dialogs).
  - Run `msgfmt --check` to catch format/placeholder issues.
  - Audit context-specific strings (`keyboard label`, `Stock label`) to avoid ambiguous literal carryover.
  - Compare against neighboring Turkic/Cyrillic locale catalogs for terminology consistency.

