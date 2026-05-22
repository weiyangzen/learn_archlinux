# Research: `sources/arch-packaging/pacman/src/pacman/po/ja.po`

## Purpose
Japanese gettext catalog for Pacman CLI/user-facing messages. It localizes runtime output, prompts, warnings, errors, and help text referenced from `src/pacman/*.c` and `src/util/testpkg.c`.

## Important Symbols / Config
- File type: GNU gettext `.po` (UTF-8), 56,352 bytes, 1,992 lines.
- Header keys:
- `Project-Id-Version: Arch Linux Pacman package manager`
- `Report-Msgid-Bugs-To: https://gitlab.archlinux.org/pacman/pacman/-/issues`
- `POT-Creation-Date: 2025-11-01 17:34+1000`
- `Language: ja`
- `Plural-Forms: nplurals=1; plural=0;`
- Coverage and validation:
- `msgfmt --statistics`: 344 translated, 15 untranslated.
- `msgfmt -c -v`: parses successfully (no format-string validation errors).
- Structure indicators:
- ~360 `msgid` entries.
- 8 pluralized message groups (`msgid_plural`).
- 359 `c-format`-flagged messages.

## Dependencies
- Build/runtime i18n stack: GNU gettext tooling (`msgfmt`, `msgattrib`) and Meson i18n integration in `po/meson.build`.
- Source reference anchors (`#:`) most frequently point to:
- `src/pacman/pacman.c`
- `src/pacman/util.c`
- `src/pacman/callback.c`
- `src/pacman/sync.c`
- `src/pacman/package.c`

## Integration Role
This catalog is loaded as locale data for domain `pacman`. At runtime, `_()` and `_n()` calls in Pacman/libalpm-facing CLI paths resolve to these Japanese strings, including transaction stages, conflict prompts, option help, and diagnostics.

## Risks
- Untranslated non-empty messages remain (12 non-empty msgids), including conflict prompts and sandbox/sysroot-related errors. These create mixed-language UX in important failure paths.
- Header `PO-Revision-Date` is legacy (`2010-11-29`) and does not reflect current update activity; operational freshness must be inferred from translator lines and POT sync.
- Any future argument/placeholder changes in C sources must remain consistent with `%` format usage in translated strings.

## Study Notes
- No `#, fuzzy` markers detected.
- End-of-file entries include `testpkg` utility messages, confirming catalog scope includes both main `pacman` command and utility binaries.
- Prioritize untranslated entries touching conflict resolution and sandbox user switching for higher user impact.
