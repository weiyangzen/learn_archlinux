# Research: sources/input/libxkbcommon/test/data/rules/base.xml

Source group: `group-022783-4ae12506e27a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/input/libxkbcommon/test/data/rules/base.xml`

**Purpose**
- Canonical XKB rules registry fixture in XML form (`xkbConfigRegistry` v1.1) describing keyboard `modelList`, `layoutList` (+ per-layout `variantList`), and `optionList`.
- Acts as metadata/selection layer (human-readable descriptions + machine names), not keymap symbol definitions themselves.

**Important symbols / configuration**
- Root + schema hooks:
  - XML declaration UTF-8, `<!DOCTYPE xkbConfigRegistry SYSTEM "xkb.dtd">`.
  - `<xkbConfigRegistry version="1.1">`.
- Models:
  - `<model><configItem><name>…</name><description>…</description><vendor>…</vendor></configItem></model>`.
  - Includes optional hardware IDs (`<hwList><hwId>046d:c313</hwId></hwList>`).
- Layouts/variants:
  - `<layout><configItem>…</configItem><variantList>…</variantList></layout>`.
  - Uses ISO metadata (`iso639Id`, `iso3166Id`) and short indicators (`shortDescription`).
- Options:
  - Organized as `<group allowMultipleSelection="true|false">`.
  - Key families include `grp`, `lv3`, `ctrl`, `caps`, `altwin`, `compose:*`, `compat`, `currencysign`, `lv5`, `nbsp`, `japan`, `korean`, `esperanto`, `solaris`, `terminate`.

**Dependencies**
- Structural dependency on `xkb.dtd`.
- Semantic dependency on XKB rules consumers that resolve these names to actual rules/symbols elsewhere.
- Requires robust UTF-8/XML handling due to multilingual descriptions and wide ISO code coverage.

**Integration role**
- In `libxkbcommon/test/data/rules/`, this functions as a realistic upstream-style registry sample for parser/loader behavior.
- Likely used to verify:
  - Large registry ingestion,
  - variant/option grouping semantics (`allowMultipleSelection`),
  - handling of optional fields (`vendor`, `languageList`, `countryList`, `hwList`),
  - international text handling.

**Risks / edge cases visible in file**
- Duplicate identifiers exist (for example repeated model names like `teck227`/`teck229`; repeated variant name `tel-kagapa`), which can expose dedup/last-write ambiguity.
- Inconsistent completeness (some entries missing `vendor` or `languageList`).
- Mixed naming/casing conventions (`Sundeadkeys`, names containing `/`, spaces in config item name `Compose key`).
- Extremely large single XML document: maintainability and parser performance sensitivity.
- Contains commented-out option blocks in `lv5`, so tools must ignore comments correctly.

**Study notes**
- Treat `<name>` tokens as the stable keys; descriptions are display metadata.
- `optionList` group boundaries are crucial: selection cardinality is enforced at group level, not per option.
- Good target file for testing normalization and conflict behavior (duplicates, optional fields, multilingual strings).

