# Research: sources/desktop/gnome-control-center/po/am.po

Source group: `group-010155-7369324d3280`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-control-center/po/am.po`

- **Purpose**
  - Amharic (`Language: am`) gettext catalog for GNOME Control Center UI text.
  - Localizes strings from many components: capplets (keyboard, mouse, display, theme, network, sound), `gnome-settings-daemon`, schemas, typing-break, font/theme VFS helpers.

- **Important symbols / configuration**
  - Standard PO header metadata: project/version, revision date, translator/team, UTF-8 encoding.
  - Core translation units: `msgid` (source) + `msgstr` (Amharic translation).
  - Quality/status flags:
    - `#, fuzzy` marks uncertain/needs-review translations.
    - Many empty `msgstr ""` entries indicate untranslated strings.
  - Format-sensitive entries:
    - `#, c-format` must preserve placeholders like `%s`, `%d`.
    - Plurals via `msgid_plural` + `msgstr[0]`, `msgstr[1]`.
  - UI semantics embedded in strings:
    - Mnemonics with `_` (accelerator keys).
    - Markup (`<b>`, `<small>`, `<span>`) used by GTK/Pango text renderers.

- **Dependencies**
  - GNU gettext toolchain (`xgettext/msgfmt/msgmerge`) and PO loading at runtime.
  - GNOME/GTK consumers that expect valid format strings, mnemonics, and markup.
  - Build/runtime locale integration (`am` locale catalogs).

- **Integration role**
  - Cross-cutting localization layer for the control-center stack; one catalog supplies translated text for many binaries/modules.
  - Acts as a user-facing quality gate: translation correctness affects dialogs, warnings, schema descriptions, and accessibility flows.

- **Risks**
  - High untranslated coverage and many `fuzzy` entries -> mixed-language UI and inconsistent UX.
  - Placeholder/markup/mnemonic mismatches can cause runtime warnings, broken labels, or shortcut conflicts.
  - Plural handling appears incomplete in entries; missing/incorrect plural metadata can produce wrong grammar.
  - Old metadata dates suggest staleness versus source strings; likely drift with newer templates.

- **Study notes**
  - Prioritize review of `c-format`, plural, and markup-bearing strings first (highest breakage risk).
  - Run `msgfmt --check` and targeted QA for mnemonics/accelerators.
  - Compare against current POT to quantify obsolete/missing units before translation refresh.

