# Research: `sources/arch-packaging/archinstall/archinstall/locales/ro/LC_MESSAGES/base.po`

## Purpose
Romanian gettext source catalog for `archinstall` base UI strings. It defines translations for installer prompts, menus, warnings, and workflow labels across core install flows.

## Important Symbols / Config
- Header config includes:
  - `Language: ro`
  - `Content-Type: text/plain; charset=UTF-8`
  - `X-Generator: Poedit 3.3.1`
  - `Last-Translator: andrewKode iancu.andrei312@gmail.com`
- Size/shape:
  - `2004` lines
  - `572` `msgid` entries detected
- Translation state (`msgfmt --statistics`):
  - `351 translated`
  - `115 fuzzy`
  - `105 untranslated`
- Uses Python brace-style placeholders (`{}`, `{error}`, `{max_downloads}`), so msgid/msgstr placeholder parity is important.

## Dependencies
- Source input for compiled runtime catalog `base.mo` in the same folder.
- Depends on gettext toolchain semantics (`msgid`/`msgstr`, fuzzy markers, multiline strings).
- Bound to `archinstall` code message keys; key changes in code require synchronized catalog updates.

## Integration Role
- Localizes most of the interactive installer surface: disk partitioning, encryption, networking, profile selection, mirrors/repositories, bootloader handling, post-install prompts.
- Supports both legacy and newer feature text (e.g., LVM options, HSM/FIDO2, seat-access prompts, Wi-Fi guidance), showing active evolution of installer capabilities.
- Acts as the editable source of truth from which package-ready `.mo` files are generated.

## Risks
- Placeholder mismatch risk:
  - `msgid "[!] A log file has been created here: {} {}"` vs `msgstr` with only one `{}` (near line 14).
- Corrupted/malformed interpolation content:
  - Save-confirmation translation contains `"{]"` instead of placeholder block (near line 1149).
- Semantic mismatch:
  - `"All settings will be reset, are you sure?"` maps to unrelated queued-partitions warning text (near line 1022).
- Coverage risk remains high (`115 fuzzy`, `105 untranslated`), especially for newer features (LVM, U2F, removable bootloader location, Wi-Fi flows).
- Minor lexical issues/typos in translated strings (example: `egibootmgr`, `puetrnică`) can reduce trust and UX clarity.

## Study Notes
- `msgfmt -c --check-format` passes, but this does not guarantee semantic correctness; targeted functional review is still needed.
- Prioritize QA on entries marked fuzzy and entries with placeholders or multiline prompts.
- Recommended review pass order: installation-critical warnings/prompts -> auth/encryption flows -> optional feature screens.
