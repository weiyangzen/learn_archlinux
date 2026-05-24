# Research: sources/desktop/qtbase/tests/auto/gui/util/qundostack/testdata/qundostack.ts

Source group: `group-016319-6e640184c784`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/gui/util/qundostack/testdata/qundostack.ts`

### Purpose
Qt Linguist `.ts` test data file used by `QUndoStack` auto-tests to verify translated text generation for undo/redo action labels.

### Important symbols / configuration
- `<TS version="2.0" language="en">`: declares TS format and language.
- Context: `<name>QUndoStack</name>` so lookups are scoped to `QUndoStack` messages.
- Message keys and translations:
  - `Undo %1` → `undo-prefix %1 undo-suffix`
  - `Undo` (with comment `Default text for undo action`) → `Undo-default-text`
  - `Redo %1` → `redo-prefix %1 redo-suffix`
  - `Redo` (with comment `Default text for redo action`) → `Redo-default-text`
- `%1` placeholder is preserved to test parameter substitution behavior.

### Dependencies
- Qt translation system (`QTranslator`/TS loading pipeline).
- `QUndoStack` action text construction (`Undo`, `Redo`, and command-name variants with `%1`).

### Integration role
- Serves as deterministic fixture for GUI/util `qundostack` tests.
- Lets tests assert exact transformed labels (prefix/suffix markers) rather than ambiguous natural-language output.

### Risks
- Tests can become brittle if source strings or context names change upstream.
- Placeholder misuse (`%1`) would break substitution assertions.
- `language="en"` may mask locale-specific formatting issues.

### Study notes
- In related test code, check whether assertions validate:
  - default action text fallback vs command-specific text,
  - correct `%1` replacement,
  - behavior when translator is/not installed.

