# Research: sources/arch-packaging/pacman/lib/libalpm/po/pt_BR.po

## Purpose
Brazilian Portuguese (`pt_BR`) gettext catalog for libalpm user-visible strings.

## Important Symbols / Config
- File type: GNU gettext `.po` (UTF-8), 1279 lines, 37443 bytes.
- Header highlights:
  - `Language: pt_BR`
  - `Last-Translator: Rafael Fontenelle ... 2025`
  - `Plural-Forms: nplurals=3; plural=(n == 0 || n == 1) ? 0 : ...`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
- Full-file metrics:
  - `entries=235`
  - `c-format flags=234`
  - `fuzzy=0`
  - `empty msgstr entries=27`
- Strongest reference concentration: `error.c`, `util.c`, `hook.c`, `signing.c`.

## Dependencies
- gettext extraction/merge pipeline and `.mo` compilation.
- Same runtime localization path as other libalpm locales.

## Integration Role
- Regional variant paired with `pt.po`; enables Brazil-specific wording choices.
- Covers runtime feedback for sync/install/remove/db/sandbox/network/signature flows.

## Risks
- 27 untranslated strings leave mixed-language output in notable error conditions (db mismatch/filename validity examples present).
- Variant drift risk relative to `pt.po` if updates are not coordinated.

## Study Notes
- Completion slightly better than `pt.po` in this snapshot, but both still incomplete.
- Tail section includes translated download user/temp directory ownership messages, indicating recent maintenance in that area.
