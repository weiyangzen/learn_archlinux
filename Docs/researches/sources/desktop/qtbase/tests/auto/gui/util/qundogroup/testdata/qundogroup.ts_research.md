# Research: sources/desktop/qtbase/tests/auto/gui/util/qundogroup/testdata/qundogroup.ts

Source group: `group-016317-8d4a7d5f1701`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/gui/util/qundogroup/testdata/qundogroup.ts`

### Purpose
Translation test fixture for `QUndoGroup` GUI undo/redo action text. It provides deterministic, non-natural translations so tests can verify exact translated output.

### Important symbols / configuration
- TS metadata: `version="2.0"`, `language="en"`.
- Context: `<name>QUndoGroup</name>`.
- Source/translation pairs:
  - `Undo %1` -> `undo-prefix %1 undo-suffix`
  - `Undo` (with comment `Default text for undo action`) -> `Undo-default-text`
  - `Redo %1` -> `redo-prefix %1 redo-suffix`
  - `Redo` (with comment `Default text for redo action`) -> `Redo-default-text`
- `%1` placeholder is preserved to test argument substitution in translated strings.
- `<comment>` entries indicate disambiguation keys for default action text.

### Dependencies
- Qt translation pipeline (`TS` -> typically compiled to `QM` via `lrelease` in test setup).
- `QUndoGroup` translation lookups (`tr(...)`) and action text formatting behavior.

### Integration role
Used by `qtbase` auto tests under `gui/util/qundogroup` to validate:
- Correct lookup by context and source text.
- Correct handling of comment-specific default strings.
- Correct `%1` interpolation in translated undo/redo labels.

### Risks
- Fragile to upstream source text changes (`Undo`, `Redo`, comments, or context name).
- If `%1` is altered/removed, tests may pass/fail for the wrong reason.
- `language="en"` may be misleading; this is pseudo-translation data, not localization quality content.

### Study notes
- This file contains no runtime logic; value is in exact string matching behavior.
- If tests fail around undo/redo text, check context name, comment text, and placeholder preservation first.

