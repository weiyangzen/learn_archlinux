# Research: sources/desktop/gnome-control-center/po/rw.po

Source group: `group-010177-8f81a1058209`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-control-center/po/rw.po`

- **Purpose**: Kinyarwanda gettext catalog for older GNOME Control Center strings (metadata shows 2005-era POT/revision). It localizes UI text across many capplets, settings-daemon messages, schemas, and helper libraries.
- **Key symbols/config**:
  - Standard PO header: `Language: rw`, `charset=UTF-8`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Translation units include plain, `c-format`, and plural entries (`msgid_plural` + `msgstr[0/1]`).
  - Many entries are marked `#, fuzzy`, and many `msgstr ""` are empty.
  - Uses mnemonic markers (`_`) and UI markup (`<b>`, `<small>`, `<span>`), which must be preserved correctly.
- **Dependencies**:
  - GNU gettext toolchain and runtime locale loading.
  - String producers inferred from references: GNOME capplets (`about-me`, `keyboard`, `mouse`, `network`, `theme-switcher`, etc.), `gnome-settings-daemon`, `libbackground`, `libsounds`, schema templates.
- **Integration role**:
  - Acts as locale data consumed at build/install time to generate binary catalogs (typically `.mo`) and at runtime to render localized GNOME settings UI/messages.
  - Captures a broad cross-module string surface, so translation quality directly affects most desktop settings dialogs.
- **Risks**:
  - High untranslated/fuzzy density risks fallback to English and inconsistent UX.
  - `c-format` and plural strings are error-prone; mismatched placeholders or plural slots can break runtime formatting.
  - Mnemonic (`_`) collisions or dropped underscores can degrade keyboard navigation.
  - Old module layout (pre-appearance consolidation) suggests this file may be historically stale versus newer code paths.
- **Study notes**:
  - Good artifact for understanding legacy GNOME control-center architecture and terminology.
  - Useful to audit for placeholder safety, fuzzy cleanup, and obsolete-string pruning before relying on it for modern builds.

## `sources/desktop/gnome-control-center/po/si.po`

- **Purpose**: Sinhala gettext catalog for a newer GNOME Control Center snapshot (2007 POT), covering both classic capplets and newer components (`appearance`, `shell`, `libslab`).
- **Key symbols/config**:
  - Header includes `Language: si`, `Plural-Forms: nplurals=2; plural=(n != 1);`, `X-Generator: KBabel 1.11.4`.
  - Contains standard PO constructs: `msgid/msgstr`, `msgid_plural/msgstr[0/1]`, `c-format`, mnemonic underscores, markup-bearing strings.
  - Compared to `rw.po`, many strings are translated, but a non-trivial subset remains empty (especially long diagnostics/help text).
- **Dependencies**:
  - Same gettext pipeline.
  - Broader module references than `rw.po`: `appearance/*`, `default-applications/gnome-da-capplet`, `shell/control-center*`, `libslab/*`, plus settings-daemon/libs.
- **Integration role**:
  - Localizes a more evolved control-center UX, including appearance unification and shell/task-based UI.
  - Likely participates in both capplet dialogs and control-center shell/common-task flows.
- **Risks**:
  - Partial translation causes mixed-language UI, especially in error paths and advanced dialogs.
  - Placeholder/markup integrity is critical in long multi-line instructional strings and `c-format` diagnostics.
  - Keyboard shortcut/mnemonic conflicts are likely in large catalogs and should be tested in-dialog.
  - Architectural drift risk: strings tied to deprecated stack pieces may remain untranslated yet unused.
- **Study notes**:
  - This file is a useful “mid-transition” map from older capplet structure to newer appearance/shell/libslab integration.
  - Prioritize QA on: plural forms, accelerator keys, and long auth/password/help messages where user comprehension is highest impact.

