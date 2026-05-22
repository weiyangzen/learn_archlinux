# Research: sources/arch-packaging/pacman/scripts/po/zh_TW.po

## Purpose
Traditional Chinese (`zh_TW`) GNU gettext catalog for Pacman script stack, localizing textual output for `makepkg`, `pacman-key`, `repo-add`, and `libmakepkg` helper modules.

## Important Symbols / Config
- Header metadata:
  - `Project-Id-Version: Arch Linux Pacman package manager`
  - `POT-Creation-Date: 2025-11-01 20:25+1000`
  - `Language: zh_TW`
  - `Plural-Forms: nplurals=1; plural=0;`
- Format-sensitive strings:
  - 202 entries flagged `#, sh-printf-format`.
- Plural entries:
  - 2 plural blocks in `scripts/pacman-key.sh.in`, mapped to single Chinese plural form (`msgstr[0]`).
- Coverage stats (`msgfmt --check --check-format -v`):
  - `374 translated messages, 3 untranslated messages.`

## Dependencies
- Depends on gettext runtime/catalog compilation behavior and pacman script i18n hooks.
- Strongest integration points by reference count mirror zh_CN:
  - `scripts/makepkg.sh.in` (119)
  - `scripts/pacman-key.sh.in` (77)
  - `scripts/repo-add.sh.in` (63)
  - additional references across `scripts/libmakepkg/*`.

## Integration Role
- Provides zh_TW operator-facing text for package build/sign/check/install/repository maintenance flow.
- Functions as localization layer only; business logic remains in shell scripts referenced by `#:` markers.

## Risks
- Three untranslated entries:
  - `scripts/makepkg.sh.in:777` -> `Failed to install built package(s).`
  - `scripts/pacman-key.sh.in:690` -> `Cannot find the %s binary required for all %s operations.`
  - `scripts/libmakepkg/lint_pkgbuild/arch.sh.in:91` -> `Overriden %s in package_%s() contains value not in global directive: '%s'`
- Same placeholder-risk surface as zh_CN due to 202 format strings.
- One translation quality caveat observed:
  - `The download program %s is not installed.` is translated as `尚未安裝已下載的程式 %s。`, which reads semantically shifted vs. source intent.

## Study Notes
- No fuzzy and no obsolete entries, indicating active cleanup.
- No message contexts (`msgctxt` absent), so translators depend on source refs and English msgid clarity.
- Terminology tends toward Taiwan usage (`依賴軟體包`, `引數`, `目錄`, full-width punctuation and corner quotes).
