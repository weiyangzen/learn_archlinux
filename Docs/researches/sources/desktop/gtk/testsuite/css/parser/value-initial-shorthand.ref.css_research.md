# Research: sources/desktop/gtk/testsuite/css/parser/value-initial-shorthand.ref.css

Source group: `group-010736-18cbfa0ab81f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/testsuite/css/parser/transition.ref.css`
- **Purpose:** Canonical expected output for transition parser normalization/serialization across a very large matrix of transition lists.
- **Key symbols/config:** Uses `transition-delay/duration/property/timing-function` with mixed tokens (`all`, `none`, `ident`, `-dash-`), varied time units (`s`, `ms`), and timing forms (`ease*`, `steps()`, `cubic-bezier(...)`).
- **Integration/risk/study notes:** Feeds parser regression harness as a golden file; highly brittle to serializer changes (ordering/format). Good file to study list alignment semantics (Nth delay/property/timing pairing).

### `sources/desktop/gtk/testsuite/css/parser/url-invalid1.css`
- **Purpose:** Negative test for malformed `url(...)` tokenization.
- **Key symbols/config:** Missing/incorrect delimiter structure in `url(resource:///...16x16(/places/...)`.
- **Integration/risk/study notes:** Should be rejected by parser before style resolution.

### `sources/desktop/gtk/testsuite/css/parser/url-invalid1.errors`
- **Purpose:** Expected diagnostic contract for `url-invalid1.css`.
- **Key symbols/config:** Single `GTK_CSS_PARSER_ERROR_SYNTAX` at byte span `3:21-87`.
- **Integration/risk/study notes:** Locks exact error location; parser recovery changes may require fixture updates.

### `sources/desktop/gtk/testsuite/css/parser/url-invalid1.ref.css`
- **Purpose:** Expected serialized stylesheet after parse attempt.
- **Key symbols/config:** Empty output.
- **Integration/risk/study notes:** Confirms invalid declaration/rule is dropped entirely.

### `sources/desktop/gtk/testsuite/css/parser/url-invalid2.css`
- **Purpose:** Negative test for invalid unquoted URL containing illegal whitespace.
- **Key symbols/config:** `url(resource:///org/gtk/ libgtk/...)` includes space inside bare URL.
- **Integration/risk/study notes:** Verifies strict URL lexical rules.

### `sources/desktop/gtk/testsuite/css/parser/url-invalid2.errors`
- **Purpose:** Expected diagnostics for `url-invalid2.css`.
- **Key symbols/config:** `GTK_CSS_PARSER_ERROR_SYNTAX` at `3:21-87`.
- **Integration/risk/study notes:** Ensures same failure class/range as invalid1 family.

### `sources/desktop/gtk/testsuite/css/parser/url-invalid2.ref.css`
- **Purpose:** Golden serialization for invalid2 case.
- **Key symbols/config:** Empty file.
- **Integration/risk/study notes:** Confirms parser does not emit partial declaration.

### `sources/desktop/gtk/testsuite/css/parser/url-valid1.css`
- **Purpose:** Positive test for quoted resource URL parsing.
- **Key symbols/config:** `url("resource:///org/gtk/libgdk/cursor/text")`.
- **Integration/risk/study notes:** Distinguishes valid quoted URL from invalid bare forms.

### `sources/desktop/gtk/testsuite/css/parser/url-valid1.ref.css`
- **Purpose:** Expected canonical output for valid1.
- **Key symbols/config:** `background-image: none /* FIXME */;`
- **Integration/risk/study notes:** Parser accepts URL syntax, but fixture indicates unresolved/placeholder serialization for image value in this test path.

### `sources/desktop/gtk/testsuite/css/parser/url-valid2.css`
- **Purpose:** Positive test for unquoted resource URL parsing.
- **Key symbols/config:** Bare `url(resource:///...)`.
- **Integration/risk/study notes:** Ensures lexer accepts bare URI when no illegal chars/spaces.

### `sources/desktop/gtk/testsuite/css/parser/url-valid2.ref.css`
- **Purpose:** Golden output for valid2.
- **Key symbols/config:** Same `none /* FIXME */` placeholder.
- **Integration/risk/study notes:** Confirms parsing success despite non-preserved URL serialization.

### `sources/desktop/gtk/testsuite/css/parser/url-valid3.css`
- **Purpose:** Positive test for escaped chars and extra whitespace inside `url(...)`.
- **Key symbols/config:** `\6F` escape in `resource:///org/...`.
- **Integration/risk/study notes:** Exercises CSS escape decoding and whitespace tolerance.

### `sources/desktop/gtk/testsuite/css/parser/url-valid3.ref.css`
- **Purpose:** Golden output for valid3.
- **Key symbols/config:** `background-image: none /* FIXME */;`
- **Integration/risk/study notes:** Same known serialization gap as other URL-valid tests.

### `sources/desktop/gtk/testsuite/css/parser/value-inherit-shorthand.css`
- **Purpose:** Tests `inherit` on shorthands.
- **Key symbols/config:** `border-*`, `font`, `margin`, `padding` shorthand assignments.
- **Integration/risk/study notes:** Confirms shorthand expansion pipeline propagates CSS-wide keyword.

### `sources/desktop/gtk/testsuite/css/parser/value-inherit-shorthand.ref.css`
- **Purpose:** Expanded canonical longhand expectation.
- **Key symbols/config:** Shorthands expand into per-side/per-subproperty entries; font maps to explicit font longhands.
- **Integration/risk/study notes:** Good reference for GTK shorthand decomposition behavior.

### `sources/desktop/gtk/testsuite/css/parser/value-inherit.css`
- **Purpose:** Tests `inherit` on direct longhands (including GTK/vendor prop).
- **Key symbols/config:** Includes `-gtk-icon-shadow`, `font-variant`, border/background/text properties.
- **Integration/risk/study notes:** Checks whether parser accepts CSS-wide keyword across property-specific grammars.

### `sources/desktop/gtk/testsuite/css/parser/value-inherit.errors`
- **Purpose:** Expected diagnostics for `value-inherit.css`.
- **Key symbols/config:** Empty (no errors).
- **Integration/risk/study notes:** Confirms all listed declarations parse.

### `sources/desktop/gtk/testsuite/css/parser/value-inherit.ref.css`
- **Purpose:** Canonicalized output for inherit longhands.
- **Key symbols/config:** `font-variant` normalized into subproperties (`font-variant-*`) rather than preserved shorthand.
- **Integration/risk/study notes:** Important for understanding parser-time shorthand normalization rules.

### `sources/desktop/gtk/testsuite/css/parser/value-initial-shorthand.css`
- **Purpose:** Tests `initial` on common shorthands.
- **Key symbols/config:** Same shorthand set as inherit-shorthand.
- **Integration/risk/study notes:** Verifies CSS-wide keyword acceptance in shorthand parser branches.

### `sources/desktop/gtk/testsuite/css/parser/value-initial-shorthand.ref.css`
- **Purpose:** Expected expanded longhands for shorthand `initial`.
- **Key symbols/config:** Per-side/per-subproperty expansion with `initial` values.
- **Integration/risk/study notes:** Baseline for serializer consistency vs inherit counterpart.

### `sources/desktop/gtk/testsuite/css/parser/value-initial.css`
- **Purpose:** Tests `initial` on longhands.
- **Key symbols/config:** Includes `font-variant` shorthand among longhands.
- **Integration/risk/study notes:** Used with ref to verify normalization of `font-variant`.

### `sources/desktop/gtk/testsuite/css/parser/value-initial.errors`
- **Purpose:** Expected diagnostics for `value-initial.css`.
- **Key symbols/config:** Empty.
- **Integration/risk/study notes:** Confirms declarations are syntactically valid.

### `sources/desktop/gtk/testsuite/css/parser/value-initial.ref.css`
- **Purpose:** Canonical output for initial-value test.
- **Key symbols/config:** `font-variant` decomposed to `font-variant-*` subproperties.
- **Integration/risk/study notes:** Mirrors inherit behavior; useful for regression diffing.

### `sources/desktop/gtk/testsuite/css/parser/value-none.css`
- **Purpose:** Broad negative/edge test for assigning `none` to many properties.
- **Key symbols/config:** Mixes properties where `none` is valid, invalid, or contextually interpreted (e.g., `font-family: none`).
- **Integration/risk/study notes:** Exercises property grammar strictness and keyword ambiguity.

### `sources/desktop/gtk/testsuite/css/parser/value-none.errors`
- **Purpose:** Expected diagnostics for invalid `none` uses.
- **Key symbols/config:** Large list of syntax errors with exact spans across many lines.
- **Integration/risk/study notes:** High sensitivity fixture; any grammar relaxation/tightening will shift both count and offsets.

### `sources/desktop/gtk/testsuite/css/parser/value-none.ref.css`
- **Purpose:** Captures surviving/normalized declarations from `value-none.css`.
- **Key symbols/config:** Keeps valid `none` contexts (`background-image`, shadows, border-style, etc.); converts `font-family: none` to string `"none"`; normalizes `font-variant-*`.
- **Integration/risk/study notes:** Demonstrates partial acceptance plus per-property semantic handling.

### `sources/desktop/gtk/testsuite/css/parser/variables-invalid-01.css`
- **Purpose:** Invalid `var(` with no name/closing content.
- **Key symbols/config:** `color: var(` then EOF/block end.
- **Integration/risk/study notes:** Targets parser recovery for unterminated function.

### `sources/desktop/gtk/testsuite/css/parser/variables-invalid-01.errors`
- **Purpose:** Expected diagnostics for invalid-01.
- **Key symbols/config:** Mix of `WARNING_SYNTAX` (recovery) and `ERROR_SYNTAX` (core failure), including ranges to EOF.
- **Integration/risk/study notes:** Verifies multi-diagnostic recovery behavior, not just single hard fail.

### `sources/desktop/gtk/testsuite/css/parser/variables-invalid-01.ref.css`
- **Purpose:** Serialization after invalid-01 parse.
- **Key symbols/config:** Empty.
- **Integration/risk/study notes:** Rule/declaration discarded.

### `sources/desktop/gtk/testsuite/css/parser/variables-invalid-02.css`
- **Purpose:** Invalid `var()` because argument is not custom property name.
- **Key symbols/config:** `var(color)` (missing leading `--`).
- **Integration/risk/study notes:** Confirms strict custom property name requirement.

### `sources/desktop/gtk/testsuite/css/parser/variables-invalid-02.errors`
- **Purpose:** Expected diagnostics for invalid-02.
- **Key symbols/config:** Single `GTK_CSS_PARSER_ERROR_SYNTAX` at `2:10-14`.
- **Integration/risk/study notes:** No recovery warnings in this compact invalid case.

### `sources/desktop/gtk/testsuite/css/parser/variables-invalid-02.ref.css`
- **Purpose:** Expected serialization for invalid-02.
- **Key symbols/config:** Empty.
- **Integration/risk/study notes:** Invalid declaration dropped.

### `sources/desktop/gtk/testsuite/css/parser/variables-invalid-03.css`
- **Purpose:** Invalid `var(color` missing `)` and invalid name.
- **Key symbols/config:** Unterminated function plus non-`--` identifier.
- **Integration/risk/study notes:** Combines lexical and grammatical failure paths.

### `sources/desktop/gtk/testsuite/css/parser/variables-invalid-03.errors`
- **Purpose:** Expected diagnostic stream for invalid-03.
- **Key symbols/config:** Multiple warnings + one syntax error, similar EOF recovery pattern as invalid-01.
- **Integration/risk/study notes:** Useful for parser recovery regression checks.

### `sources/desktop/gtk/testsuite/css/parser/variables-invalid-03.ref.css`
- **Purpose:** Golden output for invalid-03.
- **Key symbols/config:** Empty.
- **Integration/risk/study notes:** Confirms no partial AST emission.

### `sources/desktop/gtk/testsuite/css/parser/variables-invalid-04.css`
- **Purpose:** Invalid `var(color,` with dangling fallback separator.
- **Key symbols/config:** Missing fallback token/closure.
- **Integration/risk/study notes:** Tests fallback grammar enforcement.

### `sources/desktop/gtk/testsuite/css/parser/variables-invalid-04.errors`
- **Purpose:** Expected diagnostics for invalid-04.
- **Key symbols/config:** Warning/error mix with EOF spans.
- **Integration/risk/study notes:** Similar recovery expectations as other unterminated function cases.

### `sources/desktop/gtk/testsuite/css/parser/variables-invalid-04.ref.css`
- **Purpose:** Expected serialized output for invalid-04.
- **Key symbols/config:** Empty.
- **Integration/risk/study notes:** Invalid declaration fully ignored.

### `sources/desktop/gtk/testsuite/css/parser/variables-invalid-05.css`
- **Purpose:** Nested invalid var fallback (`var(color, var())`) with missing close and invalid inner call.
- **Key symbols/config:** Inner `var()` empty args + outer not properly closed.
- **Integration/risk/study notes:** Exercises nested function error recovery.

### `sources/desktop/gtk/testsuite/css/parser/variables-invalid-05.errors`
- **Purpose:** Diagnostic contract for invalid-05.
- **Key symbols/config:** Same pattern of syntax warnings plus core error.
- **Integration/risk/study notes:** Protects against parser crashes in nested malformed function trees.

### `sources/desktop/gtk/testsuite/css/parser/variables-invalid-05.ref.css`
- **Purpose:** Expected serialization for invalid-05.
- **Key symbols/config:** Empty.
- **Integration/risk/study notes:** No surviving declarations.

### `sources/desktop/gtk/testsuite/css/parser/variables-invalid-06.errors`
- **Purpose:** Diagnostics fixture for invalid-06 test case.
- **Key symbols/config:** Single syntax error at `2:10-14`.
- **Integration/risk/study notes:** Source `.css` was not included in provided chunk; treat this as partial manifest context, not infer content.

### `sources/desktop/gtk/testsuite/css/parser/variables-invalid-07.css`
- **Purpose:** Negative tests for invalid custom property references inside `var()` used in custom-property values.
- **Key symbols/config:** `var()`, `var(-)`, `var(a)`, `var(21)`; all violate `--name` requirement.
- **Integration/risk/study notes:** Shows validation applies even when assigning to another custom property.

### `sources/desktop/gtk/testsuite/css/parser/variables-invalid-07.errors`
- **Purpose:** Expected diagnostics for invalid-07.
- **Key symbols/config:** Four syntax errors at each bad `var(...)` site.
- **Integration/risk/study notes:** Clean one-error-per-case fixture; good for pinpointed parser behavior.

### `sources/desktop/gtk/testsuite/css/parser/variables-invalid-07.ref.css`
- **Purpose:** Expected serialization for invalid-07.
- **Key symbols/config:** Empty.
- **Integration/risk/study notes:** Entire invalid declarations dropped.

### `sources/desktop/gtk/testsuite/css/parser/variables.css`
- **Purpose:** Positive coverage of CSS custom properties and `var()` usage in normal rules and keyframes.
- **Key symbols/config:** `:root` declarations (`--color1`, `--color2`), property substitution with fallback, nested `var()` inside `mix(...)`, and custom props inside `@keyframes`.
- **Integration/risk/study notes:** Indicates parser preserves token streams for complex var expressions (including unusual `var(--color1,)`).

### `sources/desktop/gtk/testsuite/css/parser/variables.ref.css`
- **Purpose:** Canonical serializer output for valid variable usage.
- **Key symbols/config:** Reordered blocks (`@keyframes`, `label`, `:root`) and formatted multi-line declarations; var expressions preserved.
- **Integration/risk/study notes:** Demonstrates non-source-order serialization behavior in parser output, which is important when writing stable fixture expectations.

