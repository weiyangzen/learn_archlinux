# Research: sources/virtualization-containers/qemu/po/meson.build

Source group: `group-036555-195da7dd0a23`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/po/LINGUAS`
- **Purpose:** Declares enabled translation locales for QEMU’s gettext build/install flow.
- **Important symbols/configuration:** Locale list: `bg`, `de_DE`, `fr_FR`, `hu`, `it`, `sv`, `tr`, `uk`, `zh_CN`.
- **Dependencies:** Consumed by gettext/`i18n.gettext` tooling during catalog processing.
- **Integration role:** Acts as the allowlist for `.po` catalogs packaged from `po/`.
- **Risks:** Locale code consistency matters (`de_DE`/`fr_FR` vs short codes); mismatch with filename or install expectations can drop a language silently.
- **Study notes:** Compare this list with actual `.po` files and runtime locale lookup behavior in QEMU GTK UI.

## FILE: `sources/virtualization-containers/qemu/po/POTFILES`
- **Purpose:** Source extraction manifest for translatable strings.
- **Important symbols/configuration:** Single entry: `ui/gtk.c`.
- **Dependencies:** `xgettext` reads this when generating/updating template/catalog entries.
- **Integration role:** Confirms this translation domain currently targets GTK UI strings only.
- **Risks:** Missing source files here means untranslated UI paths; stale entries can produce dead msgids.
- **Study notes:** Verify whether other UI frontends (SDL, curses, etc.) intentionally excluded or handled elsewhere.

## FILE: `sources/virtualization-containers/qemu/po/bg.po`
- **Purpose:** Bulgarian message catalog for QEMU GTK UI.
- **Important symbols/configuration:** Standard PO header (UTF-8, plural rule `nplurals=2; plural=(n != 1);`), translated menu/action strings.
- **Dependencies:** Gettext runtime lookup by `Language: bg`; msgids sourced from `ui/gtk.c`.
- **Integration role:** Localizes machine/view/menu actions for Bulgarian users.
- **Risks:** Header dates (`POT-Creation-Date` 2018) suggest possible drift from current source msgids; accelerator markers (`_`) must remain conflict-free.
- **Study notes:** Translation appears complete for shown keys, including “Show Menubar”.

## FILE: `sources/virtualization-containers/qemu/po/de_DE.po`
- **Purpose:** German (Germany) catalog for QEMU GTK UI.
- **Important symbols/configuration:** `Language: de`; plural rule `nplurals=2; plural=(n!=1);`.
- **Dependencies:** Same gettext pipeline; locale naming may map to `de` fallback behavior.
- **Integration role:** Provides German UI text for machine/view controls.
- **Risks:** `msgstr ""` for `"Show Menubar"` indicates incomplete translation; very old revision metadata (2012) increases staleness risk.
- **Study notes:** Check whether this file should be `de.po` vs `de_DE.po` for locale resolution strategy.

## FILE: `sources/virtualization-containers/qemu/po/fr_FR.po`
- **Purpose:** French (France) catalog for GTK UI strings.
- **Important symbols/configuration:** `Language: fr`; plural `n != 1`; many translated menu labels with accelerators.
- **Dependencies:** gettext loading by locale and domain.
- **Integration role:** French localization of core view/machine menu operations.
- **Risks:** `"Show Menubar"` untranslated (`msgstr ""`); old revision year suggests potential mismatch with modern msgids.
- **Study notes:** Review underscore accelerator placement for GTK mnemonic collisions.

## FILE: `sources/virtualization-containers/qemu/po/hu.po`
- **Purpose:** Hungarian translation catalog.
- **Important symbols/configuration:** Has empty `msgstr` entries (`_Quit`, `_Fullscreen`, `_Copy`, `Best _Fit`, `Detach Tab`, `Show Menubar`) and `#, fuzzy` flags on zoom strings.
- **Dependencies:** gettext; fuzzy handling depends on build/update workflow (typically not considered final translations).
- **Integration role:** Partial localization; untranslated/fuzzy entries likely fall back to English.
- **Risks:** Highest quality risk among listed catalogs due to incompleteness and fuzzy markers.
- **Study notes:** Prioritize cleanup: resolve fuzzy entries, fill blanks, then run msgfmt validation.

## FILE: `sources/virtualization-containers/qemu/po/it.po`
- **Purpose:** Italian translation catalog for GTK UI.
- **Important symbols/configuration:** Complete-looking set of msgids including `"Show Menubar"` translated.
- **Dependencies:** gettext runtime and extraction from GTK sources.
- **Integration role:** Italian localization for interactive menu commands.
- **Risks:** Older header/version metadata may hide untranslated newly added strings outside this snippet.
- **Study notes:** Good reference catalog for wording consistency across Romance languages.

## FILE: `sources/virtualization-containers/qemu/po/meson.build`
- **Purpose:** Build-system hook enabling i18n/gettext processing in Meson.
- **Important symbols/configuration:** `i18n = import('i18n')`; conditional `find_program('xgettext', required: get_option('gettext'))`; `i18n.gettext(meson.project_name(), args: '--msgid-bugs-address=qemu-devel@nongnu.org', preset: 'glib')`.
- **Dependencies:** Meson i18n module, external `xgettext`, project `gettext` option.
- **Integration role:** Gates translation generation/install based on tool availability and config.
- **Risks:** If `xgettext` missing and gettext option not required, translation update paths can be skipped quietly.
- **Study notes:** `preset: 'glib'` implies GLib gettext conventions; verify alignment with QEMU’s UI stack.

## FILE: `sources/virtualization-containers/qemu/po/sv.po`
- **Purpose:** Swedish localization catalog.
- **Important symbols/configuration:** UTF-8 header, plural `n != 1`, translated menu/view strings including menubar.
- **Dependencies:** gettext + locale `sv`.
- **Integration role:** Swedish UI for GTK frontend.
- **Risks:** Possible wording/grammar nuance (`"Visa _flika"`) may need native QA, but technically complete.
- **Study notes:** Recently revised (2019) relative to several other catalogs; useful quality baseline.

## FILE: `sources/virtualization-containers/qemu/po/tr.po`
- **Purpose:** Turkish translation catalog.
- **Important symbols/configuration:** Plural config `nplurals=1; plural=0;`; modernized revision (2021); full set of shown strings translated.
- **Dependencies:** gettext locale selection for `tr`.
- **Integration role:** Turkish localization for GTK machine/view controls.
- **Risks:** Turkish case/accelerator behavior in GTK mnemonics can create conflicts; should be checked in UI.
- **Study notes:** More recently maintained than many peers; likely closer to current terminology expectations.

## FILE: `sources/virtualization-containers/qemu/po/uk.po`
- **Purpose:** Ukrainian translation catalog.
- **Important symbols/configuration:** Plural rule shown as `nplurals=1; plural=0;`; translated strings include apostrophe punctuation and menu labels.
- **Dependencies:** gettext locale `uk`.
- **Integration role:** Ukrainian UI localization for GTK actions.
- **Risks:** Plural rule appears suspicious for Ukrainian (complex plural forms typically expected), which could break pluralized strings if present elsewhere.
- **Study notes:** Even though shown entries are non-plural, plural header should be audited repository-wide.

## FILE: `sources/virtualization-containers/qemu/po/zh_CN.po`
- **Purpose:** Simplified Chinese translation catalog.
- **Important symbols/configuration:** `Language: zh` in header despite filename `zh_CN.po`; translated mnemonics often embedded as `文本(_X)`.
- **Dependencies:** gettext locale mapping and fallback behavior.
- **Integration role:** Chinese localization for GTK menus and controls.
- **Risks:** Header/file locale mismatch (`zh` vs `zh_CN`) may affect strict locale resolution in some environments.
- **Study notes:** Check mnemonic letter reuse (`(_F)` appears in multiple items) for GTK menu usability.

