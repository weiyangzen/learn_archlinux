# Research: sources/arch-packaging/archinstall/archinstall/locales/ur/LC_MESSAGES/base.po

## Purpose
Primary Urdu translation source for `archinstall` GNU gettext domain `base`. Defines human-facing localized strings for installer prompts, menus, validation errors, hardware/profile options, and post-install actions.

## Important Symbols / Config
- Header metadata:
  - `Language: ur`
  - `Last-Translator: Hannan Javed <hannansahib@gmail.com>`
  - `Content-Type: text/plain; charset=UTF-8`
- Structural metrics (from local scan):
  - `1971` lines
  - `572` `msgid` entries and `572` `msgstr` entries
  - `95` fuzzy-marked entries (`#, fuzzy`)
  - `24` python-brace-format-marked entries (`#, python-brace-format`)
  - `1` obsolete entry block (`#~ msgid ...`)
  - `26` multiline-style `msgstr ""` lines (including header/multiline constructs)
- String families covered:
  - Storage/partition/LUKS/LVM/btrfs/subvolume workflows
  - Network setup, mirrors/repositories, wifi, NTP
  - Profiles/desktop environments/greeters/drivers
  - Credential handling, U2F/HSM, bootloader modes, post-install flow

## Dependencies
- GNU gettext toolchain for validation/compilation (`msgfmt`, optional `msgmerge`).
- `archinstall` message extraction/template lifecycle (`base.pot` upstream).
- Runtime locale discovery under `locales/ur/LC_MESSAGES/` and terminal font support.

## Integration Role
This file is the authoritative editable localization source. It is compiled into `base.mo`, then used during installer runtime for Urdu interface rendering.

## Risks
- High fuzzy count suggests review debt and possible semantic drift from current English source text.
- Placeholder integrity risk in brace-formatted messages if translator text changes token structure.
- Mixed transliteration/orthography consistency issues may affect UX quality.
- Some labels remain partially untranslated or inconsistent with neighboring terminology.

## Study Notes
- Prioritize QA on fuzzy entries and brace-format entries first; they carry the highest regression risk.
- Enforce placeholder parity checks (`{}`, `{name}`, formatting specifiers) before compiling.
- Run translation lint + compile checks after edits to ensure no syntax or format-token breakage.
- Keep `.po` as source of truth; regenerate `.mo` after approved updates.
