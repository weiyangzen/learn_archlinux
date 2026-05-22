# Research: sources/arch-packaging/archinstall/archinstall/locales/lt/LC_MESSAGES/base.po

## Purpose
Lithuanian translation source catalog (`gettext .po`) for `archinstall` base interaction strings. It defines localized text for installer prompts, partitioning/network workflows, account setup, and confirmation dialogs.

## Important Symbols / Config
- Header fields include:
  - `Language: lt`
  - `Content-Type: text/plain; charset=UTF-8`
  - `X-Generator: Poedit 3.3`
  - `Last-Translator: Florijan Demidov`
- Structure uses standard `msgid`/`msgstr` pairs plus multiline and `python-brace-format` entries.
- Observed scale:
  - Total lines: `1853`
  - `msgid` entries: `572`
  - Non-empty `msgstr`: `129`
  - Empty `msgstr`: `443`
- Contains many formatting placeholders (`{}`, `"{}"`, newline blocks) that must remain structurally exact.

## Dependencies
- Source for MO compilation (`msgfmt`) into `base.mo`.
- Coupled to exact English `msgid` strings emitted by `archinstall` code paths.
- Indirectly depends on translation QA and installer functional tests to catch placeholder/order mismatches.

## Integration Role
- Authoring and maintenance layer for Lithuanian localization.
- Feeds packaged binary translation assets and therefore end-user installer UX.
- Provides partial localization currently; untranslated entries fall back to default language at runtime.

## Risks
- High untranslated ratio (443/572) creates mixed-language installer sessions.
- Several existing translations appear stylistically inconsistent or possibly typo-prone; this can reduce trust/clarity in critical install steps.
- Placeholder-bearing strings risk runtime formatting issues if translators alter braces or spacing incorrectly.
- Security/operations prompts (encryption, user privilege, disk wipe) require precise terminology; ambiguity can cause destructive user mistakes.

## Study Notes
- Coverage is strongest in core navigation/action labels, weaker in newer advanced flows (network/manual config/BTRFS/server profiles).
- Presence of both short and multiline prompts implies QA should test line breaks in TUI rendering.
- Recommended maintenance path: prioritize translating empty entries tied to destructive actions, authentication, and boot/disk configuration first.
