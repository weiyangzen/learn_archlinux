# Research: `base.mo`

## Source
- Path: `sources/arch-packaging/archinstall/archinstall/locales/he/LC_MESSAGES/base.mo`
- Type: GNU gettext compiled message catalog (`.mo`, little-endian)
- Size: 53,066 bytes
- SHA-256: `92ec72893f39d29380dabd7cc36836cc36ec5dd18170f6024bf7a5b348b64f62`
- Mtime: `2026-05-22 11:16:33` (local workspace time)

## Purpose
Compiled Hebrew runtime localization catalog for `archinstall` UI/CLI strings. This is the artifact actually consumed by gettext at execution time.

## Important Symbols / Config Signals
- Catalog header (from `msgunfmt`) includes:
  - `Language: he`
  - `Content-Type: text/plain; charset=UTF-8`
  - `X-Generator: Poedit 3.5`
  - `Last-Translator: Yaron Shahrabani <sh.yaron@gmail.com>`
- `file` reports ~455 catalog entries (header + translated messages).
- `msgunfmt` + `msgfmt --statistics` indicates 454 translated messages present in compiled output.

## Dependencies
- GNU gettext runtime loader (`gettext`, locale-aware lookup).
- `archinstall` Python i18n call sites that emit the source `msgid` strings.
- Paired source catalog: `base.po` in the same directory.

## Integration Role
- Resides under `archinstall/locales/he/LC_MESSAGES`, matching gettext discovery conventions.
- Loaded when installer language is Hebrew (`he`) so translated prompts/menus appear in TUI flows (disk layout, networking, profiles, encryption, etc.).

## Risks
- Binary artifact is not human-review-friendly; review/audit must happen on `base.po`.
- Only translated, non-fuzzy entries are compiled; untranslated/fuzzy catalog segments in `.po` will fall back to upstream strings at runtime.
- Bidirectional (RTL/LTR) formatting issues are hard to detect from compiled catalog alone.

## Study Notes
- Provenance command set used: `file`, `stat`, `shasum -a 256`, `msgunfmt`, `msgfmt --statistics`.
- Directory context contains only the pair `base.po` + `base.mo`, suggesting a direct 1:1 source-to-compiled relationship for Hebrew locale in this package snapshot.
