# Research: `sources/arch-packaging/pacman/src/pacman/po/zh_CN.po`

## Purpose
Simplified Chinese gettext catalog for pacman ecosystem CLIs (`pacman`, `pacman-conf`, `testpkg`). Provides localized status text, prompts, errors, option help, and package metadata labels.

## Important Symbols / Config
- File metadata: UTF-8 text, 1965 lines, 52202 bytes.
- Header keys:
  - `Language: zh_CN`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
  - `Plural-Forms: nplurals=1; plural=0;`
  - Transifex-backed `Language-Team` URL.
- Coverage status (`msgfmt --statistics`): `359 translated`, `0 untranslated`.
- Includes complete translation for newer sandbox/sysroot options and downloader sandbox toggles.

## Dependencies
- Standard GNU gettext catalog semantics and tooling (`msgfmt`, runtime gettext resolution).
- Message-key coupling to same pacman source modules as other locales (`callback/conf/pacman/sync/util/pacman-conf/testpkg`, etc.).

## Integration Role
- Full `zh_CN` runtime UI layer for pacman outputs, including:
  - transaction/check/sync progress
  - conflict/dependency prompts
  - command usage and switch documentation
  - signature trust and verification states
- Helps keep Chinese-localized CLI behavior aligned with upstream source evolution.

## Risks
- No untranslated-string gap detected; primary risk is stylistic consistency (mixed punctuation/spacing styles in some lines).
- Metadata freshness mismatch: `PO-Revision-Date` remains old while template date is recent; provenance may not reflect actual last content update.
- Terminology drift risk in dense technical terms (sandbox/hook/sysroot) if future template changes land without synchronized review.

## Study Notes
- Keep `msgfmt --check --statistics` in periodic QA.
- Run locale lint/style pass for punctuation and spacing normalization (without changing placeholders).
- For future updates, diff against POT and review high-impact prompt strings first (`Do you want...`, conflict/removal messages).
