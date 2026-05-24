# Research: sources/input/xkeyboard-config/po/zh_TW.po

Source group: `group-022846-32c7453fe1b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/input/xkeyboard-config/po/zh_TW.po`

**Purpose**
- Traditional Chinese (`zh_TW`) gettext catalog for `xkeyboard-config`.
- Localizes keyboard model names, layout names, and XKB option descriptions shown to users.

**Important symbols / configuration**
- Standard PO structure: `msgid` (source English) -> `msgstr` (Traditional Chinese).
- Header metadata indicates older snapshot lineage:
  - `Project-Id-Version: xkeyboard-config 2.8.99`
  - `POT-Creation-Date: 2013-05-15`
  - `PO-Revision-Date: 2013-05-24`
  - `Plural-Forms: nplurals=1; plural=0;`
  - `charset=UTF-8`
- Source references (`#:`) map entries to generated rule headers:
  - `../rules/base.xml.in.h:*`
  - `../rules/base.extras.xml.in.h:*`
- Contains both human labels and short layout indicators (`en`, `ru`, `zh`, etc.); indicators are intentionally unchanged.

**Dependencies**
- Upstream XKB rule definitions (`base.xml` / `base.extras.xml`, via generated `.in.h` files).
- gettext toolchain (`msgfmt`/i18n build steps) for compilation/validation.
- X keyboard stack / desktop keyboard selector UIs that load localized strings.

**Integration role**
- Acts as locale overlay for XKB option catalogs; it does not define keymaps itself.
- Enables Chinese UI presentation for:
  - keyboard hardware presets
  - language/layout variants
  - behavior toggles (Caps/Alt/Win/Ctrl, compose, keypad, dead keys, etc.)

**Risks**
- **Staleness risk**: catalog metadata is from 2013; newer upstream options may be missing or untranslated.
- **Consistency risk**: mixed translation style (some terms transliterated, some left English like `Laptop/notebook`, `WinKeys`, `Multi_Key`), which can reduce UX consistency.
- **Semantic risk**: technical options are dense; minor wording errors can mislead users on behavior-changing settings (e.g., lock/toggle/level chooser semantics).
- **Coupling risk**: if upstream `msgid` text changes, translations fall back to English until catalog is updated.

**Study notes**
- File is large and mostly data, so review strategy should be:
  1. Validate syntax/encoding (`msgfmt --check`).
  2. Diff against current upstream POT to find obsolete/missing entries.
  3. Prioritize high-impact option strings (layout switching, Caps/Alt/Ctrl behavior) for terminology consistency.
- Keep technical tokens (`AltGr`, `Caps_Lock`, key names, symbols like `&lt;Less/Greater&gt;`) stable to avoid breaking user recognition.

