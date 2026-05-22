# Research: sources/arch-packaging/archinstall/archinstall/locales/pt/LC_MESSAGES/base.mo

## Purpose
`base.mo` is the compiled GNU gettext catalog for Portuguese (`pt`) used at runtime by archinstall. It is the binary lookup artifact that `gettext.translation('base', ...)` loads when Portuguese is selected.

## File Metadata / Provenance
- Path: `sources/arch-packaging/archinstall/archinstall/locales/pt/LC_MESSAGES/base.mo`
- Size: `56398` bytes
- Type: GNU message catalog (little endian), revision 0.0
- Catalog size reported by tooling: `544` messages (`543` non-header entries from `msgunfmt` parse)
- SHA-256: `8ef4e4a8a74c325bbf6bf58aa722832df8d0a25f5797489303d5befc784ee5d6`
- Adjacent source context: sibling editable source is `base.po` in the same directory (`57916` bytes)

## Important Symbols / Config
- Gettext domain placement follows standard hierarchy: `pt/LC_MESSAGES/base.mo` for domain `base`.
- Header metadata (decompiled) includes:
  - `Project-Id-Version: archinstall`
  - `Language: pt`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Contains runtime strings for installer workflows (disk partitioning, LUKS/LVM, profiles, mirrors, Wi-Fi, seat access for compositors, post-install actions).

## Dependencies
- Build-time: generated from `base.po` using gettext tooling (`msgfmt`/locale generation scripts).
- Runtime: consumed by `sources/arch-packaging/archinstall/archinstall/lib/translationhandler.py` via Python `gettext`.
- Semantic dependency: key parity with `locales/base.pot` and code-side `tr(...)` message IDs.

## Integration Role
- Serves as the executable localization artifact; archinstall runtime does not depend on raw `.po` during normal execution.
- Contributes to translation coverage percentage shown by `TranslationHandler` (`_get_catalog_size` over loaded catalog).

## Risks
- Binary/source drift: `.mo` is behind `.po` in this snapshot (`543` vs `571` non-header entries), so newer Portuguese strings in `.po` may not appear at runtime.
- Format safety risk remains inherited from source entries using brace formatting; invalid placeholder shapes can fail at runtime when formatted.
- Binary auditability is limited; translation quality review should happen in `.po`, not direct `.mo` inspection.

## Study Notes
- `msgunfmt` confirms this binary is structurally valid and decodable.
- The message-count gap strongly suggests recompilation is needed after `.po` updates to keep runtime text current.
