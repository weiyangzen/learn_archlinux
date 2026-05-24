### `sources/desktop/qtbase/tests/auto/other/qcomplextext/data/BidiTest.txt` (chunk `chunk-9b33081cc87d-00029-of-00031`)

- **Purpose**
  - This chunk is conformance test data for the Unicode Bidirectional Algorithm (UBA), focused on dense combinatorial cases with isolates (`LRI`, `RLI`, `FSI`, `PDI`) mixed with strong, weak, neutral, separator, and numeric bidi classes.
  - It encodes expected resolved embedding levels and visual reorder outputs used by Qt’s complex text tests.

- **Key symbols / format**
  - Test-case rows look like: `CLASS CLASS ...; N` (sequence of bidi classes plus a mode/flag field).
  - Directive blocks define expected outcomes for following cases:
    - `@Levels: ...` resolved bidi levels per token position.
    - `@Reorder: ...` expected visual index order.
    - `#Count: ...` count of cases in that block.
  - Bidi classes seen heavily here: `L`, `R`, `AL`, `EN`, `AN`, `ES`, `ET`, `CS`, `NSM`, `S`, `WS`, `ON`, `B`, and isolate controls `LRI/RLI/FSI/PDI`.

- **What this chunk specifically covers**
  - Large matrix expansion across many `@Levels/@Reorder` regimes (examples include `1 2 4 8`, `1 3 3 3`, etc.), showing nested-directionality stress cases.
  - Strong emphasis on RTL/Arabic contexts (`R`, `AL`) interacting with European/Arabic numbers (`EN`, `AN`) and separators (`ES`, `ET`, `CS`).
  - Repeated isolate-closure patterns (`... PDI ...`) to validate correct boundary behavior and pairing logic.

- **Dependencies and integration role**
  - Data dependency for Qt autotest code in `qcomplextext` (parser + assertion logic consume this file).
  - Semantics depend on UBA class definitions and versioned test format conventions from Unicode’s bidi conformance corpus.
  - Serves as a golden reference: Qt’s bidi resolver output must match the listed levels/reorder exactly.

- **Risks / maintenance concerns**
  - High fragility: tiny formatting/parser mismatches (spacing, tokenization, directive handling) can invalidate large portions of tests.
  - Version drift risk if Unicode updates bidi behavior/classes and this file isn’t regenerated in sync.
  - Partial edits are dangerous; `#Count` and directive-group consistency can silently break if cases are added/removed incorrectly.

- **Study notes**
  - Read this file as a block-structured spec, not as independent lines.
  - Start from directive boundaries (`@Levels`, `@Reorder`, `#Count`) and map each case set to one expected outcome tuple.
  - For debugging, isolate one failing block and verify: class sequence parsing -> resolved levels -> reorder indices -> count integrity.
