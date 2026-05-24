# Research: sources/input/fcitx5/po/zh_CN.po

Source group: `group-022556-0f4904bfee2c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/fcitx5/po/vi.po`
- Purpose: Vietnamese gettext catalog for `fcitx5`, covering UI/config text across core, modules, frontends, scripts, and desktop metadata.
- Important symbols/configuration: Uses standard PO header fields (`Project-Id-Version`, `POT-Creation-Date`, `Language: vi`), `Plural-Forms: nplurals=1; plural=0;`, many format-sensitive entries marked `c++-format`, `sh-format`, `sh-printf-format`, and context-sensitive entries via `msgctxt "Key name"`.
- Dependencies: Depends on source `msgid` extraction from many components (`src/lib/fcitx`, `src/ui/classic`, `src/modules/*`, `data/*.sh`, `*.desktop.in.in`) and gettext runtime lookup.
- Integration role: Supplies Vietnamese text at runtime for settings UI, candidate UI/theme labels, diagnostics output, Wayland/X11 guidance, and addon/module labels.
- Risks: Many untranslated entries (`msgstr ""`), mixed terminology/capitalization, and potential placeholder fragility (`{0}`, `${1}`, `%27` paths). Any placeholder mismatch can break runtime formatting or script output.
- Study notes: Prioritize filling empty strings in high-visibility paths (keyboard/globalconfig/theme/diagnose), then validate placeholders and context-specific key names against source comments and `msgctxt`.

## FILE: `sources/input/fcitx5/po/zh_CN.po`
- Purpose: Simplified Chinese localization catalog for `fcitx5`; appears broadly complete and actively maintained.
- Important symbols/configuration: Same PO/gettext structure with `Language: zh_CN`, single-form plural rule, heavy use of `msgctxt` for key names, and format flags for C++/shell placeholders.
- Dependencies: Same gettext extraction/import pipeline; references nearly all major fcitx5 subsystems including Wayland diagnostics and config tooling.
- Integration role: Primary zh-CN runtime strings for user-facing IM settings, notifications, tray/menu UI, diagnostics, and desktop entries.
- Risks: Mostly quality/consistency issues rather than coverage gaps. A few entries look semantically questionable in-context (for example, some directional/position terms), and long diagnostic strings are sensitive to placeholder integrity.
- Study notes: Use automated checks (`msgfmt --check`) plus targeted semantic QA on suspicious labels (theme position strings, candidate-position terms, and script diagnostics with `${...}` variables).

## FILE: `sources/input/fcitx5/po/zh_TW.po`
- Purpose: Traditional Chinese (Taiwan) localization catalog for `fcitx5`, with good overall coverage but visible untranslated and inconsistent entries.
- Important symbols/configuration: `Language: zh_TW`, `Plural-Forms: nplurals=1; plural=0;`, includes `msgctxt "Key name"` plus `c++-format`/`sh-format` tagged strings that must preserve placeholders.
- Dependencies: Same gettext + source references across core IM, UI themes, Wayland/X11 modules, clipboard/unicode/quickphrase, and diagnose/config scripts.
- Integration role: Provides zh-TW UI/CLI text for runtime input method behavior, theme/config surfaces, troubleshooting scripts, and desktop metadata.
- Risks: Some untranslated entries remain; some translations appear semantically off in context (example patterns: key/action wording drift, mismatched domain wording in clipboard/history lines). Placeholder and escaped URL fragment safety remains critical.
- Study notes: Triage by (1) empty `msgstr`, (2) terminology consistency across key/action labels, (3) placeholder-safe review for all `sh-*`/`c++-format` entries; cross-compare with `zh_CN.po` and source comments for ambiguous strings.

