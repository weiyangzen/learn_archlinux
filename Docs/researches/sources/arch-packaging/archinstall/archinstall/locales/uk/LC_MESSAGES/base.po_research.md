# Research: sources/arch-packaging/archinstall/archinstall/locales/uk/LC_MESSAGES/base.po

## Purpose
Canonical editable Ukrainian translation catalog for `archinstall` gettext domain `base`; source-of-truth for generating `base.mo`.

## Important Symbols / Configuration
- Header keys:
  - `Language: uk`
  - `Last-Translator: TSEPLNK`
  - `Content-Type: text/plain; charset=UTF-8`
  - `X-Generator: Poedit 3.8`
- Message inventory:
  - `687` `msgid` entries including header metadata block.
  - `686 translated messages` reported by `msgfmt --statistics` (normal: header excluded from this count).
- Format constraints:
  - Contains `python-brace-format` entries and many positional `{}` placeholders.
  - Validation passed: `msgfmt --check-format --check-header` produced no errors.
- Quality flags:
  - No `#, fuzzy` entries detected.

## Dependencies
- Runtime consumer: `archinstall/lib/translationhandler.py` (`gettext.translation('base', ...)`, `Language.translation.install()`).
- Coverage denominator: handler compares catalog size against `locales/base.pot` for translation percentages.
- Locale discovery: directory naming conventions + `languages.json` mappings.

## Integration Role
Feeds all translated installer surfaces (disk partitioning/LVM/encryption dialogs, network setup, mirrors/repositories, authentication, profile/desktop selection, Wi-Fi, keybinding help, completion prompts). It is central to Ukrainian UX consistency across TUI flows.

## Risks
- Upstream msgid churn can invalidate translations or leave semantic drift if `base.pot` updates are not merged promptly.
- Placeholder-heavy strings require strict parity to avoid runtime formatting issues.
- A few strings show potential wording/typo inconsistencies (both inherited English msgid typos and localized wording variance), which can reduce polish even when technically valid.

## Study Notes
- Locale is effectively complete and compiles cleanly.
- Practical maintenance loop: refresh from `base.pot` with locale generator, update `msgstr`, run `msgfmt` checks, regenerate `.mo`, then spot-check high-risk flows (encryption/network/profile menus).
