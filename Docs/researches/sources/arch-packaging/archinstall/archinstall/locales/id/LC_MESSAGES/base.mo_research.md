# Research: sources/arch-packaging/archinstall/archinstall/locales/id/LC_MESSAGES/base.mo

## Purpose
Compiled GNU gettext catalog (`.mo`) for Indonesian (`id`) translations used by `archinstall` runtime UI and prompts. This is the binary artifact consumed by gettext at execution time.

## File metadata / provenance
- Path: `sources/arch-packaging/archinstall/archinstall/locales/id/LC_MESSAGES/base.mo`
- Size: `26261` bytes
- Type: `GNU message catalog (little endian), revision 0.0`
- Catalog cardinality (from `file`): `241 messages`
- Local sibling context:
  - `base.po` (source editable translations)
  - same locale tree contains many other languages under `sources/arch-packaging/archinstall/archinstall/locales/*/LC_MESSAGES/`

## Important symbols / config surface
- Binary message key/value table generated from PO data.
- Header content is embedded and includes language metadata (visible via `msgunfmt`), such as:
  - `Language: id`
  - `Content-Type: text/plain; charset=UTF-8`
  - `X-Generator: Poedit 3.2.2`

## Dependencies
- Build-time: gettext tooling (`msgfmt`) or equivalent packaging step that compiles PO into MO.
- Runtime: Python gettext/i18n loader in `archinstall` that resolves `LC_MESSAGES/base.mo` for locale `id`.

## Integration role
- Directly affects installer UX localization in Indonesian for menu labels, warnings, partitioning prompts, network prompts, and post-install options.
- Acts as deployment-ready translation payload; drift can occur if `.po` updates are not recompiled to `.mo`.

## Risks
- Staleness risk: this compiled file may not include latest source translations if build pipeline skips regeneration.
- Validation risk: placeholder mismatches (`{}` / format tokens) are harder to detect in binary form and can break runtime interpolation.
- Coverage ambiguity: catalog count differs from PO message count due to compilation behavior and header/plural handling; requires source-level checks for full quality assessment.

## Study notes
- `msgunfmt` successfully decompiled readable entries, confirming this file is a valid gettext catalog.
- For translation QA and edits, treat this file as derived; review/modify `base.po` and recompile.
