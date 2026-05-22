# Research: sources/arch-packaging/archinstall/archinstall/locales/zh-TW/LC_MESSAGES/base.mo

## Purpose
Compiled GNU gettext message catalog for Traditional Chinese (`zh_TW`) strings used by `archinstall` runtime UI and prompts. This is the runtime-consumed binary localization artifact corresponding to a PO source.

## File Metadata / Provenance
- Path: `sources/arch-packaging/archinstall/archinstall/locales/zh-TW/LC_MESSAGES/base.mo`
- Size: `47508` bytes
- Type: `GNU message catalog (little endian), revision 0.0`
- Catalog count (from `file`): `492 messages`
- Extractability validated with `msgunfmt`.

## Important Symbols / Config
- Gettext domain payload only (no code symbols).
- Header values observed via `msgunfmt`:
- `Language: zh_TW`
- `Plural-Forms: nplurals=1; plural=0;`
- `Content-Type: text/plain; charset=UTF-8`
- `X-Generator: Lokalize 24.12.3`
- `PO-Revision-Date: 2025-04-01 12:18+0800`

## Dependencies
- Produced from gettext PO input (`msgfmt`) and consumed through Python gettext lookup in `archinstall`.
- Depends on matching locale directory structure: `.../locales/zh-TW/LC_MESSAGES/base.mo`.

## Integration Role
- Provides translated UI labels, installer prompts, warnings, and workflow text (disk, network, profiles, encryption, mirrors, etc.) for Traditional Chinese users.
- Runtime selection of `zh_TW` maps to this binary catalog; mismatch or missing file causes fallback to source language strings.

## Risks / Quality Notes
- `base.mo` appears older than current PO source metadata (MO header shows `2025-04-01`; PO shows later revision in this repo), indicating possible stale compilation.
- Binary catalogs are not human-review-friendly; translation correctness requires checking source PO and recompilation consistency.
- Potential string quality regressions exist (format placeholders and wording errors) if outdated MO is shipped.

## Study Notes
- `msgunfmt` output confirms content is valid and decodable.
- For maintainers: treat `.mo` as generated output; rebuild after PO edits and verify placeholder parity (`{}`, `{name}`, `%`-style where applicable).
