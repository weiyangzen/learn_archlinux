# Research: `sources/base-system/bash/po/sq.gmo`

## Metadata / Provenance (Binary Report)
- Path: `sources/base-system/bash/po/sq.gmo`
- Size: 584 bytes
- Type: GNU message catalog (little endian), revision 0.0
- Catalog cardinality (from file signature/tooling): 2 messages total (header + one translatable entry)
- Extracted with local tooling (`msgunfmt`) for provenance validation.

## Purpose
Binary gettext catalog artifact for Albanian (`sq`) localization of Bash messages. This is a compiled runtime format, not an authoring format.

## Important Symbols / Config
- Embedded header fields include:
  - `Project-Id-Version: bash 5.2-rc1`
  - `PO-Revision-Date: 2022-11-01 22:19-0400`
  - `Language: sq`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
  - `X-Generator: Lokalize 22.08.1`
- Only observed translated payload entry:
  - `msgid "bad array subscript"`
  - `msgstr "element i gabuar is vargut"`

## Dependencies
- Produced from PO input via gettext compilation (`msgfmt`) in packaging/build pipeline.
- Consumed by Bash i18n runtime through locale lookup and message catalog loading.

## Integration Role
- Runtime translation artifact in `po/` tree, paired with PO sources.
- Suggests partial/incremental Albanian localization snapshot rather than full message coverage.

## Risks
- Extremely small catalog (2 total entries) implies almost no localization coverage for Albanian runtime.
- Binary artifact reviewability risk: direct diffs are opaque; provenance should be tracked through PO source and build logs.
- Potential staleness risk due to `5.2-rc1` project marker while neighboring catalogs show newer POT activity.

## Study Notes
- Locate/verify corresponding `sq.po` source in the repository or upstream packaging inputs.
- Regenerate from PO with deterministic tooling to confirm reproducibility.
- If intended for distribution, expand translation scope before relying on this catalog for end-user locale quality.
