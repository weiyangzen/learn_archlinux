### CHUNK Notes — `sources/desktop/qtbase/tests/auto/corelib/io/qurluts46/testdata/IdnaTestV2.txt` (chunk `...00003-of-00003`)

- **Purpose**
  - Final segment of a large **UTS #46 / IDNA conformance corpus** used by Qt URL/IDN tests.
  - Encodes expected behavior for Unicode domain processing, normalization/mapping, and ASCII (`xn--`) conversion.

- **Important symbols / structure observed**
  - Data is **semicolon-delimited test vectors** with repeated variant inputs and expected canonical/ASCII forms.
  - Frequent status/tag fields include `B1..B6`, `C1/C2`, `V2/V3/V6/V7`, `U1`, `X4_2`, `A4_2` (test-condition markers).
  - Heavy use of:
    - dot variants (`.`, `。`, `．`, `︒`)
    - joiners (`\u200C`, `\u200D`)
    - confusables / compatibility forms
    - casefold-sensitive chars (notably `ß`/`ss`, Greek `Σ/σ/ς`)
    - mixed-script and combining-mark edge cases
    - punycode labels and case variants (`xn--`, `XN--`, mixed-case prefixes).

- **Dependencies**
  - Depends on Qt’s UTS46/IDNA test harness parser in `qurluts46` tests.
  - Indirectly validates Unicode mapping and Punycode handling behavior in Qt core URL logic.

- **Integration role**
  - Acts as **golden test data** for regression checking: input domain → mapped Unicode/ASCII outputs + validity expectations.
  - This chunk appears to stress late-file edge patterns (joiners, empty labels, odd punctuation, case-variant ACE labels).

- **Risks / fragility**
  - Parser fragility risk from extreme Unicode/control chars and multi-empty-label patterns (`..`, trailing dot behaviors).
  - Easy to introduce false regressions if normalization order or mapping policy changes.
  - Mixed acceptance/rejection markers (`X4_2` vs `A4_2`) imply nuanced expected-failure semantics; misreading these can invert assertions.
  - Case-handling of ACE labels (`xn--` vs `XN--`) and compatibility folds (`ß`, sigma forms) is especially regression-prone.

- **Study notes**
  - Treat this file as **spec-driven fixtures**, not human-edited samples.
  - If debugging failures, first group by marker families (`C*`, `V*`, `X*/A*`) and by transformation type (dot mapping, joiners, casefold, ACE).
  - Preserve exact escaping/comments when updating; tiny textual edits can change test meaning dramatically.
