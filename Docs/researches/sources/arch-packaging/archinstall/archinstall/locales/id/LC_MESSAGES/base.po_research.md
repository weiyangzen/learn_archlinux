# Research: sources/arch-packaging/archinstall/archinstall/locales/id/LC_MESSAGES/base.po

## Purpose
Primary Indonesian gettext source catalog for `archinstall` (`base` domain). It localizes installer text prompts, menu labels, warnings, and workflow guidance across storage, bootloader, network, profile, and post-install stages.

## Important symbols / config
- Header metadata:
  - `Language: id`
  - `Last-Translator: Ali Rohman <laymoth@pm.me>`
  - `Content-Type: text/plain; charset=UTF-8`
  - `X-Generator: Poedit 3.2.2`
- Message structure:
  - `msgid` (English source)
  - `msgstr` (Indonesian target)
  - flags such as `#, fuzzy` and `#, python-brace-format`
- Formatting-sensitive tokens used throughout:
  - Python brace placeholders: `{}`, `{max_downloads}`, etc.
  - Embedded control text and key hints (`ESC`, `CTRL+C`, `TAB`)
  - Multiline strings for menu and warning blocks.

## Quantitative snapshot
- File length: `2013` lines
- Detected `msgid` entries: `572` (includes header entry)
- `msgfmt --statistics` summary:
  - `240 translated`
  - `156 fuzzy`
  - `175 untranslated`
- Quick raw indicator from grep: `197` lines with `msgstr ""` (includes multiline/structural cases; not equal to final untranslated count).

## Dependencies
- gettext toolchain for validation and compilation (`msgfmt`, `msgunfmt`).
- `archinstall` i18n layer that resolves this domain into runtime translations.
- Source-string stability in upstream code; frequent UI/prompt changes can create new fuzzy/untranslated entries.

## Integration role
- Feeds compilation into `LC_MESSAGES/base.mo` for deployment/runtime.
- Couples tightly to installer interaction flows:
  - disk partitioning / encryption / mountpoint screens
  - network and Wi-Fi setup
  - profile selection and package installation
  - localization, mirrors/repos, and system post-install actions.

## Risks
- Translation completeness risk is currently high (substantial fuzzy + untranslated backlog).
- Potential runtime formatting errors if placeholder keys/order diverge from `msgid` (especially `python-brace-format` entries).
- Terminology inconsistency risk due to mixed translated/untranslated UI lexicon (e.g., partial English terms preserved in Indonesian text).
- UX ambiguity risk where fuzzy mappings appear semantically mismatched to newer source prompts.

## Study notes
- Catalog includes both legacy and newer installer UX strings (e.g., newer device/LVM/HSM/seat-access/help flows), indicating active upstream evolution.
- Several modern prompts remain untranslated while older core prompts are translated, suggesting incremental maintenance rather than full sync.
- QA priority should focus on:
  1. `python-brace-format` entries
  2. security/crypto prompts
  3. destructive partitioning confirmations
  4. bootloader and removable-media install decisions.
