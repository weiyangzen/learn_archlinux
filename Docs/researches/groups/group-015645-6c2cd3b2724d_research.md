### `ibm10v01.xml`
- **Purpose:** Validity test for XML `AttValue` allowing empty attribute values with **double quotes** (`first=""`, `last=""`).
- **Important symbols/configuration:** Internal DTD defines `student` element and required `first`/`last` CDATA attributes; general entity `mylast` is declared as empty string (`""`).
- **Dependencies:** Relies on DTD parsing, required-attribute enforcement, and general entity expansion in element content.
- **Integration role:** Part of Qt `qxmlstream` conformance corpus (`valid/P10`) to ensure parser accepts zero-length attribute values and empty entity replacement text.
- **Risks/edge cases:** Distinguishing empty attribute value from missing required attribute; handling empty entity expansion without dropping surrounding text spacing.
- **Study notes:** Good baseline for lexer/tokenizer behavior around quoted empty strings and entity replacement of length 0.

### `ibm10v02.xml`
- **Purpose:** Same semantic case as `v01`, but with **single-quoted** empty attribute values (`first=''`, `last=''`).
- **Important symbols/configuration:** DTD and required attributes match `v01`; `mylast` is declared with single-quoted empty literal (`''`).
- **Dependencies:** Quote-style equivalence in attribute literal parsing; entity declaration parsing with alternate quote delimiter.
- **Integration role:** Confirms parser symmetry between single- and double-quoted attribute value handling.
- **Risks/edge cases:** Parser implementations sometimes normalize one quote path more heavily than the other; this catches quote-path divergence.
- **Study notes:** Pair with `v01` when bisecting quote-handling regressions.

### `ibm10v03.xml`
- **Purpose:** Valid test where a **single quote appears inside a double-quoted attribute value** (`first="Snow'"`).
- **Important symbols/configuration:** Entity `mylast` contains embedded single quote (`"Man'"`); mixed quote styles across declarations and usage.
- **Dependencies:** Correct delimiter-scoped parsing of attribute/entity literals; no premature termination on non-delimiter quote char.
- **Integration role:** Exercises quote escaping rules by structure (using opposite delimiter) instead of character references.
- **Risks/edge cases:** Tokenizer bugs that treat any quote as terminator could mis-parse.
- **Study notes:** Useful to verify parser differentiates “delimiter quote” vs “literal quote character”.

### `ibm10v04.xml`
- **Purpose:** Mirror of `v03`: **double quote inside single-quoted attribute value** (`first='Snow"'`).
- **Important symbols/configuration:** Entity `mylast` defined with embedded double quote (`'Man"'`).
- **Dependencies:** Alternate quote-delimiter code path for both DTD entity value and instance attribute value parsing.
- **Integration role:** Completes bidirectional quote-literal coverage for `AttValue`.
- **Risks/edge cases:** Same as `v03`, but for single-quoted parsing branch.
- **Study notes:** `v03` + `v04` together are a compact regression set for quote-delimiter correctness.

### `ibm10v05.xml`
- **Purpose:** Tests entity reference usage in attribute values using double quotes; also checks distinction between literal text and entity reference syntax.
- **Important symbols/configuration:** `mylast` expands to `"&myfirst; Man"` (nested entity); instance uses `first="&myfirst;"` and `last="mylast;"` (note: no leading `&` in `last` value).
- **Dependencies:** General entity expansion in attribute and element content; nested expansion (`mylast` -> `myfirst`).
- **Integration role:** Ensures parser expands actual references but leaves plain text that resembles a name unchanged.
- **Risks/edge cases:** Over-eager expansion of `mylast;` literal in `last` attribute would be incorrect.
- **Study notes:** Good case to validate AST/token output before/after entity expansion phases.

### `ibm10v06.xml`
- **Purpose:** Single-quote variant of entity-reference-in-attribute test, with real reference in both `first` and `last`.
- **Important symbols/configuration:** `mylast` declared as `'&myfirst; Man'`; instance uses `first='&myfirst;' last='&mylast;'`.
- **Dependencies:** Entity expansion in single-quoted attribute literals and nested replacement text resolution.
- **Integration role:** Confirms quote-style does not affect entity expansion semantics in attributes.
- **Risks/edge cases:** Incorrect expansion order or one-pass-only substitution could leave unresolved nested references.
- **Study notes:** Compare directly with `v05` to isolate quote effects from reference syntax effects.

### `ibm10v07.xml`
- **Purpose:** Stress test for mixed references inside a double-quoted attribute: named entities, numeric char refs, repeated expansions.
- **Important symbols/configuration:** `first` contains `&myfirst;`, `&#x31;`, and two `&mylast;`; `mylast` itself contains repeated `&myfirst;` plus literal `mymiddle;.` text.
- **Dependencies:** Attribute normalization/expansion pipeline, hex character reference decoding (`&#x31;`, `&#x63;`), repeated/general entity replacement.
- **Integration role:** Broader conformance coverage for complex `AttValue` composition in valid documents.
- **Risks/edge cases:** Expansion ordering, repeated replacement performance, and accidental interpretation of plain `mymiddle;` as entity ref (it is missing `&`).
- **Study notes:** Useful for checking exact post-expansion string expectations and ensuring no unintended recursive behavior.

### `ibm10v08.xml`
- **Purpose:** Single-quote counterpart to `v07`, including embedded quoted text via character refs around entity expansion.
- **Important symbols/configuration:** `first` includes `&#x22;` (double-quote character) surrounding `&mylast;`; `mylast` has internal `&myfirst;` references.
- **Dependencies:** Correct handling of char refs that produce quote characters inside attribute content, plus normal entity expansion.
- **Integration role:** Confirms parser accepts quote characters produced by references without confusing them with literal delimiters.
- **Risks/edge cases:** Lexer/parser boundary bugs where decoded quote chars are mishandled as structural tokens.
- **Study notes:** High-value for testing staged processing: parse literal first, then decode refs/expand entities safely.
