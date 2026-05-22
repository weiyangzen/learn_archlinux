# Research: `sources/arch-packaging/pacman/scripts/po/hi.po`

## Purpose
Hindi (`Language: hi`) GNU gettext catalog for pacman shell scripts and `libmakepkg` components. It provides localized CLI text for build, keyring, repository, and lint/integrity execution paths.

## Important symbols and config
- Catalog type: UTF-8 PO text, 1893 lines, 81729 bytes.
- Header markers:
  - `Project-Id-Version: Arch Linux Pacman package manager`
  - `POT-Creation-Date: 2025-11-01 20:25+1000`
  - `PO-Revision-Date: 2011-08-08 22:35+0000`
  - `Last-Translator: Panwar108 <caspian7pena@gmail.com>, 2020-2021`
  - `Language-Team: Hindi (.../language/hi/)`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Entry structure:
  - 378 `msgid` entries including header (377 translatable messages).
  - 202 `#, sh-printf-format` entries.
  - 2 pluralized entries.
  - No `fuzzy`, `msgctxt`, `no-wrap`, or obsolete (`#~`) entries.
- Validation: `msgfmt -cv` succeeds; 337 translated and 40 untranslated (89.39% translated).

## Dependencies
- gettext runtime consumption by pacman script layer.
- gettext compile/check pipeline (`msgfmt`, `msgattrib`) for release validation.
- Primary script reference roots:
  - `scripts/makepkg.sh.in`
  - `scripts/pacman-key.sh.in`
  - `scripts/repo-add.sh.in`
  - `scripts/libmakepkg/{executable,lint_pkgbuild,source,integrity,...}` modules.

## Integration role
Provides Hindi output for packaging and repository-management workflows. This catalog maps directly to the same msgid set used by script sources, so translation completeness directly affects UX consistency in Hindi locales.

## Risks
- 40 untranslated messages still cause fallback to English in active paths.
- Untranslated concentration is notable in:
  - `repo-add` lock/retry and database-state messages.
  - `pacman-key` and signature-trust messaging.
  - `libmakepkg/executable/*` dependency-check failures (missing binaries).
- Format-string correctness is critical across 202 entries; accidental placeholder changes can break runtime output.
- Metadata age mismatch (`PO-Revision-Date` vs newer template date) suggests header upkeep lag.

## Study notes
- Highest-value completion target: untranslated `repo-add` and `pacman-key` operational messages.
- Confirm `%s` argument ordering while translating `sh-printf-format` strings.
- Maintain regression checks with `msgfmt -cv` and periodic untranslated diff (`msgattrib --untranslated`).
