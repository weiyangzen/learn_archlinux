# Research: sources/arch-packaging/pacman/scripts/po/sv.po

## Purpose
Swedish (`sv`) GNU gettext catalog for pacman script-layer UX text (makepkg/pacman-key/repo-add/libmakepkg helpers). It localizes runtime status, warnings, option help, and failure guidance emitted by shell scripts.

## Important Symbols and Config
- Catalog format: GNU gettext `.po` (UTF-8 text).
- Header highlights:
  - `Project-Id-Version: Arch Linux Pacman package manager`
  - `POT-Creation-Date: 2025-11-01 20:25+1000`
  - `Language: sv`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Entry structure uses standard `msgid`/`msgstr`, source refs (`#:`), and shell format flags (`#, sh-printf-format`) to preserve `%s`/`%d` placeholders.
- Coverage metrics (via `msgfmt --statistics`): `361 translated`, `16 untranslated`.
- File facts: 1,954 lines, 65,868 bytes, SHA-256 `f7321ccb017d036efa5939deb7742dd2cc50bd3ed0f65f0cd1348086c763339b`.

## Dependencies
- Runtime dependency on gettext lookup path used by pacman scripts.
- Semantic dependency on upstream POT/template sync from pacman script sources.
- Placeholder safety depends on preserving printf-style tokens exactly.

## Integration Role
- Provides localized messaging for many script modules; highest reference density comes from:
  - `scripts/makepkg.sh.in` (119 refs)
  - `scripts/pacman-key.sh.in` (77 refs)
  - `scripts/repo-add.sh.in` (63 refs)
  - `scripts/libmakepkg/integrity/verify_signature.sh.in` (22 refs)
- Participates in script UX consistency; untranslated strings fall back to English and create mixed-language CLI output.

## Risks
- 16 untranslated strings remain; user-facing help/error output is partially mixed-language.
- Low-level option/help text can drift if POT updates outpace translation refresh.
- Any placeholder mismatch in translated entries can break formatting or produce misleading diagnostics.

## Study Notes
- No fuzzy or obsolete entries detected in current file snapshot.
- Untranslated sample topics include overwrite prompts and some option documentation lines.
- Plural behavior is simple (singular only when `n == 1`), suitable for Swedish grammar.
