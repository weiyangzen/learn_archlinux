# Research: sources/desktop/gtk/po/yi.po

Source group: `group-010711-33c309f83202`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/po/yi.po`

**Purpose**
- Yiddish (`Language: yi`) gettext catalog for GTK/GDK UI and runtime messages.
- Localizes strings across core toolkit areas: windowing, dialogs, file chooser, printing, input methods, icon/theme errors, and keyboard labels.

**Important symbols / configuration**
- Standard PO structure: `msgid` → `msgstr`, with `msgctxt`, `msgid_plural`, translator/source comments, and flags like `#, fuzzy` and `#, c-format`.
- Header metadata is old (`PO-Revision-Date: 2003-02-11`, `POT-Creation-Date: 2010-10-01`), signaling legacy maintenance.
- Locale-behavior strings are present and semantically critical, e.g.:
  - `default:LTR` translated to `default:RTL`
  - `calendar:MY`, `calendar:week_start:0`
  - `default:mm`
  - digit format entries like `%d` / `%Id`
- Contains many obsolete entries prefixed with `#~` (historical translations kept but inactive).

**Dependencies**
- GNU gettext toolchain (`msgfmt`, PO parsing rules, fuzzy handling).
- GTK/GDK source message domains referenced via `#:` (e.g., `gtk/*.c`, `gdk/*.c`, print backends, input modules).
- Runtime locale loading and fallback behavior (untranslated strings fall back to source language).

**Integration role**
- Acts as a central localization asset consumed when GTK apps run under Yiddish locale.
- Bridges many subsystems (desktop UI, printing stack, file system UI, accessibility/status labels) through one catalog.

**Risks**
- Large untranslated surface (`msgstr ""`) and many `fuzzy` entries => inconsistent Yiddish UX and frequent English fallback.
- Some fuzzy mappings appear semantically wrong (example: `"DISPLAY"` mapped to IPA text), indicating potential mistranslation leakage.
- `c-format` and plural entries require strict placeholder/plural correctness; mistakes can break rendering or produce wrong grammar.
- Very old base plus many obsolete strings suggests drift from current GTK string set.

**Study notes**
- Prioritize audit of `fuzzy` + empty translations, especially format-string and plural entries.
- Validate special semantic tokens (`default:*`, `calendar:*`, `%d/%Id`) before editing.
- Check mnemonic markers (`_`) and `msgctxt`-specific keyboard labels for collision/consistency.
- If modernizing, confirm Yiddish plural rules/header completeness and run gettext validation (`msgfmt --check`).

