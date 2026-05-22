# Research: sources/arch-packaging/archinstall/archinstall/locales/et/LC_MESSAGES/base.po

## Purpose
Primary Estonian gettext translation source for `archinstall` base UI strings, prompts, warnings, and workflow labels.

## Important Symbols / Config
- Header fields:
  - `Language: et`
  - `Content-Type: text/plain; charset=UTF-8`
  - `X-Generator: Poedit 3.3`
  - Revision metadata fields (`Project-Id-Version`, `PO-Revision-Date`, etc.) are present but unfilled.
- Entry volume signals:
  - `msgid` count: `675`
  - Empty `msgstr ""` count: `214` (includes header + untranslated entries)
  - `#, fuzzy` markers: `167`
  - `python-brace-format` markers: `28`
  - General placeholder-bearing lines (`{}` / named braces) appear broadly (format compatibility sensitive).
- Domain coverage in strings: install flow, partitioning, encryption (LUKS/LVM), mirrors/repositories, Wi-Fi/network config, desktop profiles, authentication/U2F, bootloader choices, and TUI help keybindings.

## Dependencies
- Upstream template linkage: derived from project POT/base message templates in archinstall localization system.
- Compiled target dependency: generates sibling runtime catalog:
  - `sources/arch-packaging/archinstall/archinstall/locales/et/LC_MESSAGES/base.mo`
- Runtime consumer: archinstall gettext loading in installer UI.

## Integration Role
- Canonical human-editable translation source in repo.
- Drives installer UX quality for Estonian users across most major setup paths.
- Serves as merge surface for upstream string churn and downstream translator updates.

## Risks
- High incompleteness signal: many untranslated entries (`214`) can cause mixed-language UX.
- High fuzzy count (`167`) indicates approximate carry-forward translations that may be semantically stale.
- Placeholder correctness risk in translated strings (brace-format and dynamic interpolation). Any mismatch can fail formatting at runtime.
- Some translations appear semantically off or copy-forwarded from unrelated keys; this can create confusing installer prompts.
- Blank revision metadata reduces traceability for localization freshness.

## Study Notes
- Prioritize triage on:
  1. `#, fuzzy` entries
  2. Empty `msgstr` entries
  3. `python-brace-format` and brace-placeholder consistency checks
- Recommended maintenance workflow: `msgmerge` against latest POT, targeted linguistic QA for security/partition/encryption prompts, then `msgfmt --check --check-format` before release.
- Because this file spans critical installer decisions, translation QA here has direct impact on install safety and user confidence.
