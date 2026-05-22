# Research: sources/arch-packaging/pacman/scripts/po/eo.po

## Purpose
Esperanto (`Language: eo`) gettext catalog for pacman script-layer UX strings (makepkg, pacman-key, repo-add, pacman-db-upgrade, and libmakepkg helpers). It localizes CLI status, warnings, and errors emitted by shell scripts.

## Important Symbols / Config
- File type: GNU gettext `.po`, UTF-8 text.
- Header metadata:
  - `Project-Id-Version: Arch Linux Pacman package manager`
  - `POT-Creation-Date: 2025-11-01 20:25+1000`
  - `Language-Team: Esperanto (.../language/eo/)`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Uses translator flags like `#, sh-printf-format` heavily (format-string safety relevance).
- Entry structure includes `msgid`, `msgstr`, and plural sections (`msgid_plural`, `msgstr[0..]`).

## Dependencies
- Runtime dependency is GNU gettext loading locale catalogs for pacman scripts.
- Semantic dependency on source strings extracted from script templates such as:
  - `scripts/makepkg.sh.in` (largest reference set)
  - `scripts/pacman-key.sh.in`
  - `scripts/repo-add.sh.in`
  - `scripts/libmakepkg/...`

## Integration Role
- Acts as localization data, not executable logic.
- Maintains message parity with the POT/template set generated from script sources.
- Integrated via locale selection when users run pacman-related scripts under Esperanto locale.

## Risks
- Coverage lag: statistics show notable untranslated content (`321 translated`, `56 untranslated` from `msgfmt --statistics`; parsed untranslated set is also materially non-zero).
- Stale metadata risk: header `PO-Revision-Date` is old relative to `POT-Creation-Date`.
- Format-string risk if `%` placeholders diverge from `msgid` in translated entries marked `sh-printf-format`.
- Inconsistency risk in terminology across newer makepkg/repo-add options that remain untranslated.

## Study Notes
- Size/shape: 63,278 bytes, 1,932 lines.
- No fuzzy entries detected in this snapshot.
- High concentration of messages belongs to packaging workflows (`makepkg`, keyring operations, repository DB manipulation).
- Representative untranslated areas include newer operational/help text (e.g., in-use pacman lock messaging and some option help lines), indicating update backlog rather than structural defects.
