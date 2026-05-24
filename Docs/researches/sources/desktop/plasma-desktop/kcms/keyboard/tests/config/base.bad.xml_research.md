# Research: sources/desktop/plasma-desktop/kcms/keyboard/tests/config/base.bad.xml

Source group: `group-011880-d293738e7ae4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/kcms/keyboard/tests/config/base.1.1.xml`

**Purpose**
- Test fixture for parsing an `xkbConfigRegistry` document explicitly marked `version="1.1"`.
- Appears designed to exercise parser tolerance/error handling with mixed valid and invalid variant structures.

**Important symbols/configuration**
- Root: `<xkbConfigRegistry version="1.1">`.
- Models: one `pc101` generic model.
- Layouts:
  - `us` layout with language `eng`.
  - `us` has `variantList` containing:
    - A `variant` with **two** `configItem` blocks (duplicate `name=chr`, differing descriptions `Cherokee` vs `Cherokee2`).
    - A malformed `variant` missing `<configItem>` wrapper (`name`/`description` placed directly under `variant`).
  - `tw` layout with `shortDescription=zh`, language code `fox`.
- Options:
  - One group `grp` with `allowMultipleSelection="true"`.
  - One option `grp:switch`.

**Dependencies**
- XML parser plus DTD reference `xkb.dtd`.
- Keyboard KCM/XKB registry parsing logic in tests.

**Integration role**
- Negative/edge-case input for unit/integration tests validating versioned-registry parsing, duplicate item behavior, and malformed variant handling.

**Risks**
- Ambiguity from duplicate `configItem` in one variant could trigger nondeterministic “last-wins/first-wins” behavior.
- Missing `configItem` in `bad` variant can cause partial parse, skip, or hard failure depending on strictness.
- Nonstandard language code (`fox`) may reveal validation gaps.

**Study notes**
- Compare parser outcomes against `base.xml` to isolate what `version="1.1"` changes vs what malformed structure changes.
- Check whether tests assert warnings vs fatal errors for malformed variants.

---

### `sources/desktop/plasma-desktop/kcms/keyboard/tests/config/base.bad.xml`

**Purpose**
- Minimal intentionally broken XML fixture for parser failure-path testing.

**Important symbols/configuration**
- Has opening `<modelList>` without closing tag.
- Closes `</xkbConfigRegistry>` directly, producing structurally invalid XML.

**Dependencies**
- Same XML parsing layer and DTD declaration path (`xkb.dtd`), but validity fails before semantic interpretation.

**Integration role**
- Ensures test suite covers hard parse errors (well-formedness failure), not just semantic schema/content issues.

**Risks**
- If parser is run in overly permissive mode, this may not fail as expected and could mask regression.
- Error location/reporting quality may vary by XML backend.

**Study notes**
- Verify tests assert explicit parse failure/error object, not just empty registry fallback.

---

### `sources/desktop/plasma-desktop/kcms/keyboard/tests/config/base.xml`

**Purpose**
- Baseline valid registry fixture used as “known-good” input for keyboard config parsing tests.

**Important symbols/configuration**
- Root `<xkbConfigRegistry>` (no explicit `version` attribute).
- One model: `pc101` / `Generic`.
- One layout: `us` with one variant `chr` (Cherokee), language tags present.
- One option group `grp` (`allowMultipleSelection="true"`) containing `grp:switch`.

**Dependencies**
- XML parser and likely implicit defaulting behavior when `version` is absent.
- Shared with keyboard KCM test logic expecting canonical parsed structures.

**Integration role**
- Control fixture for positive-path parsing; reference point for diffs against malformed/extended fixtures (`base.1.1.xml`, `base.bad.xml`).

**Risks**
- Omitted `version` can hide version-specific behavior if parser defaults are changing.
- Small dataset may not cover multi-layout/multi-option edge behavior.

**Study notes**
- Use as normalization target when comparing parser output fields and ordering across fixtures.
- Good candidate for snapshot-style expected parse tree in tests.

