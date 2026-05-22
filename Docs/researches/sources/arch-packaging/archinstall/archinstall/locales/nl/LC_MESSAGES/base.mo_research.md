# Research: sources/arch-packaging/archinstall/archinstall/locales/nl/LC_MESSAGES/base.mo

## Purpose
Compiled GNU gettext catalog (`.mo`) for Dutch (`nl`) UI/runtime strings used by `archinstall`. This is the runtime artifact consumed by gettext lookup APIs, generated from the editable `.po` translation source.

## Important Symbols / Config
- Catalog format: GNU message catalog, little-endian, revision `0.0`.
- Message inventory: `231` entries reported by `file` metadata.
- Header fields visible after `msgunfmt` include:
  - `Language: nl`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `X-Generator: Poedit 3.0.1`
- Path convention ties locale scope to `nl/LC_MESSAGES/base.mo`.

## Dependencies
- Runtime dependency on gettext-compatible loaders in `archinstall`/Python i18n flow.
- Build-time dependency on the paired source catalog:
  - `sources/arch-packaging/archinstall/archinstall/locales/nl/LC_MESSAGES/base.po`
- Tooling dependencies for lifecycle checks/regen: `msgfmt`, `msgunfmt`, gettext suite.

## Integration Role
- Loaded at runtime when installer language is Dutch.
- Provides localized strings for interactive TUI prompts, disk/network/account configuration steps, and post-install flow messaging.
- Acts as deployable binary cache of translation mappings; avoids parsing `.po` at runtime.

## Binary Metadata / Provenance
- File path: `sources/arch-packaging/archinstall/archinstall/locales/nl/LC_MESSAGES/base.mo`
- Size: `22167` bytes (`95` lines by `wc -l` as binary text projection).
- Type: `GNU message catalog (little endian)`.
- Neighbor context: resides alongside `base.po` in the same locale message directory, indicating standard gettext source/compiled pair layout.
- Local decode check: `msgunfmt` succeeded, producing a readable PO-like dump (`/tmp/group59_base_mo_unfmt.po`, `22005` bytes).

## Risks
- Binary/source drift risk: `.mo` can become stale if `.po` changes without recompilation.
- High translation incompleteness upstream (seen in paired `.po`) can propagate missing/fuzzy strings into runtime UX.
- Placeholder integrity risk (`{}` / format fields) if source updates are not synchronized before compile.

## Study Notes
- Treat this as generated artifact; edit `base.po`, then rebuild `.mo`.
- For QA, compare `msgunfmt base.mo` against `base.po` to detect stale binaries and placeholder mismatches.
- If Dutch UI appears partially untranslated, first verify the `.mo` timestamp/content is regenerated from latest `.po`.
