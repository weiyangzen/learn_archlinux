# Research: sources/desktop/gtk/testsuite/css/parser/freed-string-in-error-messages.ref.css

Source group: `group-010734-73b0b51ec088`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-02.ref.css`
Purpose/integration: canonical expected normalization for a valid `font` shorthand parse.  
Symbols/config: expanded longhands (`font-family`, `font-size`, `font-stretch`, `font-style`, `font-variant-caps`, `font-weight`).  
Dependencies/risks/study: depends on parser shorthand expansion rules; regressions show up as changed defaults or missing longhands.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-03.css`
Purpose/integration: input fixture for shorthand font parsing (`font: 15px Sans`).  
Symbols/config: uses universal selector `*` and a minimal two-token font shorthand.  
Dependencies/risks/study: paired with `.ref.css`; risk is ambiguous token interpretation across CSS grammar revisions.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-03.ref.css`
Purpose/integration: expected expanded form of `declarations-valid-03.css`.  
Symbols/config: same longhand expansion and defaults as valid-02.  
Dependencies/risks/study: validates stable canonicalization; useful baseline when debugging font shorthand regressions.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-04.css`
Purpose/integration: input fixture for weighted font shorthand.  
Symbols/config: `font: bold 15px sans;` tests keyword weight + family tokenization.  
Dependencies/risks/study: paired with `.ref.css`; risk is case/family normalization drift.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-04.ref.css`
Purpose/integration: expected parse result for valid-04 shorthand.  
Symbols/config: weight normalized to numeric `700`; family preserved as `"sans"`.  
Dependencies/risks/study: confirms keyword-to-numeric mapping and default longhands.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-05.css`
Purpose/integration: simple color keyword parse fixture.  
Symbols/config: `color: red`.  
Dependencies/risks/study: paired with `.ref.css`; checks keyword-to-RGB canonical conversion.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-05.ref.css`
Purpose/integration: canonical output for `color: red`.  
Symbols/config: normalized `rgb(255,0,0)`.  
Dependencies/risks/study: regression signal for color parser and serializer.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-06.css`
Purpose/integration: fixture ensuring declaration blocks with only comments are accepted.  
Symbols/config: comment-only rule body.  
Dependencies/risks/study: paired empty ref; protects comment tokenizer handling.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-06.ref.css`
Purpose/integration: expected empty normalized stylesheet.  
Symbols/config: no declarations emitted.  
Dependencies/risks/study: confirms comment-only blocks do not synthesize output.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-07.css`
Purpose/integration: same as valid-06 but multiline comment.  
Symbols/config: multiline comment token handling.  
Dependencies/risks/study: protects newline/comment lexing edge cases.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-07.ref.css`
Purpose/integration: expected empty output for valid-07.  
Symbols/config: no surviving declarations.  
Dependencies/risks/study: confirms comment stripping is line-break safe.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-08.css`
Purpose/integration: tests comments inside shorthand token stream.  
Symbols/config: `font: /* comment */ 15px Sans`.  
Dependencies/risks/study: paired ref checks parser resumes correctly after inline comments.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-08.ref.css`
Purpose/integration: expected canonical expansion for valid-08.  
Symbols/config: same longhands as valid-03.  
Dependencies/risks/study: validates comment-insensitive shorthand parsing.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-09.css`
Purpose/integration: mixed valid declaration with deprecated function usage.  
Symbols/config: `color: red; background-color: shade(@bg_color, 0.5)`.  
Dependencies/risks/study: paired `.errors` expects deprecation warnings while still accepting style.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-09.errors`
Purpose/integration: expected diagnostic fixture for valid-09.  
Symbols/config: two `GTK_CSS_PARSER_WARNING_DEPRECATED` ranges over `shade(...)` tokens.  
Dependencies/risks/study: ensures warning surfaces without turning parse into hard failure.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-09.ref.css`
Purpose/integration: expected normalized style despite deprecations.  
Symbols/config: preserves `shade(@bg_color, 0.5)` and normalizes red to RGB.  
Dependencies/risks/study: confirms warnings are non-fatal and declaration order is stable.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-10.css`
Purpose/integration: margin shorthand with one value.  
Symbols/config: `margin: 5px`.  
Dependencies/risks/study: checks 1-value expansion to all sides.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-10.ref.css`
Purpose/integration: expected expanded margins (top/right/bottom/left all `5px`).  
Symbols/config: four longhand margin properties.  
Dependencies/risks/study: catches shorthand expander regressions.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-11.css`
Purpose/integration: margin shorthand with two values.  
Symbols/config: `margin: 5px 10px`.  
Dependencies/risks/study: checks vertical/horizontal expansion rule.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-11.ref.css`
Purpose/integration: expected `top/bottom=5px`, `left/right=10px`.  
Symbols/config: explicit margin longhands.  
Dependencies/risks/study: canonical ordering and expansion correctness.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-12.css`
Purpose/integration: margin shorthand with three values.  
Symbols/config: `margin: 5px 10px 3px`.  
Dependencies/risks/study: validates CSS 3-value mapping logic.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-12.ref.css`
Purpose/integration: expected mapping `top=5`, `left/right=10`, `bottom=3`.  
Symbols/config: four longhands.  
Dependencies/risks/study: parser regression detector for 3-value shorthand.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-13.css`
Purpose/integration: full 4-value margin shorthand fixture.  
Symbols/config: `margin: 5px 10px 3px 5px`.  
Dependencies/risks/study: confirms positional mapping preservation.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-13.ref.css`
Purpose/integration: expected 4-side explicit margins.  
Symbols/config: top/right/bottom/left values expanded.  
Dependencies/risks/study: baseline for side-order serialization.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-14.css`
Purpose/integration: one-value padding shorthand parse fixture.  
Symbols/config: `padding: 5px`.  
Dependencies/risks/study: checks all-side padding expansion.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-14.ref.css`
Purpose/integration: expanded longhand padding on all sides.  
Symbols/config: four `padding-*` properties.  
Dependencies/risks/study: verifies shorthand expander parity with margin behavior.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-15.css`
Purpose/integration: two-value padding shorthand fixture.  
Symbols/config: `padding: 5px 10px`.  
Dependencies/risks/study: checks vertical/horizontal split.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-15.ref.css`
Purpose/integration: expected `top/bottom=5`, `left/right=10`.  
Symbols/config: expanded `padding-*`.  
Dependencies/risks/study: canonicalization consistency test.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-16.css`
Purpose/integration: tests non-px units and border shorthands.  
Symbols/config: `border-width: 5em; border-radius: 10ex`.  
Dependencies/risks/study: validates unit acceptance and side/corner expansion.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-16.ref.css`
Purpose/integration: expected expansion to all border widths and corner radii.  
Symbols/config: `border-*-width`, `border-*-radius` longhands with `em/ex`.  
Dependencies/risks/study: catches corner-mapping or unit normalization errors.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-17.css`
Purpose/integration: border-color shorthand parse fixture.  
Symbols/config: `border-color: #ff00ff`.  
Dependencies/risks/study: validates hex parsing and all-side propagation.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-17.ref.css`
Purpose/integration: expected RGB normalization on all border sides.  
Symbols/config: side-specific `border-*-color` longhands.  
Dependencies/risks/study: checks shorthand expansion + color serialization.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-18.css`
Purpose/integration: font family token acceptance even for non-existent families.  
Symbols/config: `font: 10pt definitelydoesnotexist`.  
Dependencies/risks/study: parser should not validate installed font availability at parse time.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-18.ref.css`
Purpose/integration: expected canonical font expansion with quoted family string.  
Symbols/config: family `"definitelydoesnotexist"` retained; defaults for other longhands.  
Dependencies/risks/study: separates syntax validation from runtime font resolution.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-22.css`
Purpose/integration: border-image shorthand with URL, slices, repeat mode.  
Symbols/config: `border-image: url("./test.png") 3 4 3 4 stretch`.  
Dependencies/risks/study: paired ref shows current parser limitations (`source: none /* FIXME */`).

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-22.ref.css`
Purpose/integration: expected normalized border-image longhands.  
Symbols/config: `border-image-repeat: stretch`, `slice: 3 4`, `source: none /* FIXME */`.  
Dependencies/risks/study: documents known incomplete URL handling; useful when fixing FIXME.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-23.css`
Purpose/integration: border-image shorthand with two repeat keywords.  
Symbols/config: `repeat stretch` plus URL and slice values.  
Dependencies/risks/study: tests repeat tuple parsing.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-23.ref.css`
Purpose/integration: expected longhand repeat tuple normalization.  
Symbols/config: `border-image-repeat: repeat stretch`; source still `none /* FIXME */`.  
Dependencies/risks/study: same URL-source limitation as valid-22.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-24.css`
Purpose/integration: transition shorthand parse fixture.  
Symbols/config: `transition: 150ms ease-in-out`.  
Dependencies/risks/study: checks default property (`all`) and delay (`0`).

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-24.ref.css`
Purpose/integration: expanded transition longhands.  
Symbols/config: `duration`, `timing-function`, default `property` and `delay`.  
Dependencies/risks/study: ensures shorthand slot inference is stable.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-25.css`
Purpose/integration: transition shorthand where final identifier becomes property name.  
Symbols/config: `transition: 1s linear loop`.  
Dependencies/risks/study: tests parser disambiguation between keyword slots and custom property idents.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-25.ref.css`
Purpose/integration: expected transition longhands with `transition-property: loop`.  
Symbols/config: duration `1s`, timing `linear`, delay `0`.  
Dependencies/risks/study: catches property-ident parsing regressions.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-26.css`
Purpose/integration: combined color and transparent keyword fixture.  
Symbols/config: `color: red; background-color: transparent`.  
Dependencies/risks/study: tests transparent normalization semantics.

### `sources/desktop/gtk/testsuite/css/parser/declarations-valid-26.ref.css`
Purpose/integration: expected normalized colors.  
Symbols/config: `rgba(0,0,0,0)` for transparent, red as RGB.  
Dependencies/risks/study: confirms transparent maps to alpha-zero black in serializer.

### `sources/desktop/gtk/testsuite/css/parser/declarations.css`
Purpose/integration: malformed declaration recovery stress test across many selector blocks.  
Symbols/config: missing colons/values/semicolons, stray separators, mixed valid+invalid declarations.  
Dependencies/risks/study: paired `.errors` + `.ref.css` verify error recovery and selective retention of valid declarations.

### `sources/desktop/gtk/testsuite/css/parser/declarations.errors`
Purpose/integration: expected diagnostics for malformed `declarations.css`.  
Symbols/config: mix of `WARNING_SYNTAX` and `ERROR_SYNTAX` with precise source ranges.  
Dependencies/risks/study: validates parser recovery boundaries and error classification granularity.

### `sources/desktop/gtk/testsuite/css/parser/declarations.ref.css`
Purpose/integration: expected surviving declarations after error recovery in `declarations.css`.  
Symbols/config: only valid declarations retained (`margin-top`, `padding-top` in selected rules).  
Dependencies/risks/study: critical for non-fatal parsing behavior and “keep parsing after bad declaration” guarantees.

### `sources/desktop/gtk/testsuite/css/parser/does-not-exist.css`
Purpose/integration: unknown property/value path test.  
Symbols/config: property `does-not-exist: some-value`.  
Dependencies/risks/study: ensures unrecognized declarations do not silently pass.

### `sources/desktop/gtk/testsuite/css/parser/does-not-exist.errors`
Purpose/integration: expected diagnostic for unknown declaration.  
Symbols/config: `GTK_CSS_PARSER_ERROR_UNKNOWN_VALUE` on property span.  
Dependencies/risks/study: verifies unknown-property reporting.

### `sources/desktop/gtk/testsuite/css/parser/does-not-exist.ref.css`
Purpose/integration: expected empty canonical output (invalid declaration discarded).  
Symbols/config: no rules survive.  
Dependencies/risks/study: confirms invalid property does not leak into output AST/serialization.

### `sources/desktop/gtk/testsuite/css/parser/doubled.css`
Purpose/integration: selector duplication specificity/order test.  
Symbols/config: duplicated class/id/pseudo-class/function selectors plus single forms.  
Dependencies/risks/study: checks parser keeps both variants and handles sorting/serialization deterministically.

### `sources/desktop/gtk/testsuite/css/parser/doubled.ref.css`
Purpose/integration: expected canonical selector ordering with normalized color values.  
Symbols/config: grouped by selector type and specificity-relevant forms.  
Dependencies/risks/study: useful for selector comparator or deduplication regressions.

### `sources/desktop/gtk/testsuite/css/parser/empty.css`
Purpose/integration: truly empty stylesheet baseline.  
Symbols/config: no tokens/declarations.  
Dependencies/risks/study: validates parser handles empty input without spurious diagnostics/output.

### `sources/desktop/gtk/testsuite/css/parser/filter-invalid1.css`
Purpose/integration: invalid filter argument bounds test (`blur` negative length).  
Symbols/config: `filter: blur(-1px)`.  
Dependencies/risks/study: paired errors confirm semantic validation, not just syntax.

### `sources/desktop/gtk/testsuite/css/parser/filter-invalid1.errors`
Purpose/integration: expected unknown-value error for invalid blur argument.  
Symbols/config: `GTK_CSS_PARSER_ERROR_UNKNOWN_VALUE`.  
Dependencies/risks/study: catches validation rule weakening.

### `sources/desktop/gtk/testsuite/css/parser/filter-invalid1.ref.css`
Purpose/integration: expected no surviving style for invalid filter case.  
Symbols/config: empty output.  
Dependencies/risks/study: confirms invalid filter is dropped.

### `sources/desktop/gtk/testsuite/css/parser/filter-invalid2.css`
Purpose/integration: invalid negative percentage for `brightness`.  
Symbols/config: `brightness(-100%)`.  
Dependencies/risks/study: numeric domain validation.

### `sources/desktop/gtk/testsuite/css/parser/filter-invalid2.errors`
Purpose/integration: expected unknown-value error for invalid brightness percentage.  
Symbols/config: `GTK_CSS_PARSER_ERROR_UNKNOWN_VALUE`.  
Dependencies/risks/study: ensures clamp/accept behavior is not accidentally relaxed.

### `sources/desktop/gtk/testsuite/css/parser/filter-invalid2.ref.css`
Purpose/integration: expected empty normalized output for invalid filter.  
Symbols/config: none.  
Dependencies/risks/study: same discard behavior check.

### `sources/desktop/gtk/testsuite/css/parser/filter-invalid3.css`
Purpose/integration: invalid negative `contrast`.  
Symbols/config: `contrast(-100%)`.  
Dependencies/risks/study: filter parameter range enforcement.

### `sources/desktop/gtk/testsuite/css/parser/filter-invalid3.errors`
Purpose/integration: expected unknown-value error for contrast.  
Symbols/config: error code and precise location.  
Dependencies/risks/study: guards semantic validator.

### `sources/desktop/gtk/testsuite/css/parser/filter-invalid3.ref.css`
Purpose/integration: expected empty output for invalid contrast.  
Symbols/config: none.  
Dependencies/risks/study: confirms reject-and-drop behavior.

### `sources/desktop/gtk/testsuite/css/parser/filter-invalid4.css`
Purpose/integration: invalid negative `grayscale`.  
Symbols/config: `grayscale(-100%)`.  
Dependencies/risks/study: percentage domain test.

### `sources/desktop/gtk/testsuite/css/parser/filter-invalid4.errors`
Purpose/integration: expected unknown-value diagnostic.  
Symbols/config: `GTK_CSS_PARSER_ERROR_UNKNOWN_VALUE`.  
Dependencies/risks/study: prevents accidental acceptance of negative factors.

### `sources/desktop/gtk/testsuite/css/parser/filter-invalid4.ref.css`
Purpose/integration: empty expected output after invalid declaration removal.  
Symbols/config: none.  
Dependencies/risks/study: parser cleanup behavior.

### `sources/desktop/gtk/testsuite/css/parser/filter-invalid5.css`
Purpose/integration: invalid negative `invert`.  
Symbols/config: `invert(-100%)`.  
Dependencies/risks/study: same validation family.

### `sources/desktop/gtk/testsuite/css/parser/filter-invalid5.errors`
Purpose/integration: expected unknown-value diagnostic for invert.  
Symbols/config: error code/range.  
Dependencies/risks/study: domain-check regression sentinel.

### `sources/desktop/gtk/testsuite/css/parser/filter-invalid5.ref.css`
Purpose/integration: expected empty canonical output.  
Symbols/config: none.  
Dependencies/risks/study: invalid declaration discard check.

### `sources/desktop/gtk/testsuite/css/parser/filter-invalid6.css`
Purpose/integration: invalid negative `opacity` filter factor.  
Symbols/config: `opacity(-100%)`.  
Dependencies/risks/study: semantic bounds enforcement.

### `sources/desktop/gtk/testsuite/css/parser/filter-invalid6.errors`
Purpose/integration: expected unknown-value error.  
Symbols/config: parser error class.  
Dependencies/risks/study: protects numeric validator behavior.

### `sources/desktop/gtk/testsuite/css/parser/filter-invalid6.ref.css`
Purpose/integration: empty expected output for invalid declaration.  
Symbols/config: none.  
Dependencies/risks/study: no partial serialization allowed.

### `sources/desktop/gtk/testsuite/css/parser/filter-invalid7.css`
Purpose/integration: invalid negative `saturate`.  
Symbols/config: `saturate(-100%)`.  
Dependencies/risks/study: factor-domain checking.

### `sources/desktop/gtk/testsuite/css/parser/filter-invalid7.errors`
Purpose/integration: expected unknown-value diagnostic.  
Symbols/config: parser error span around numeric value.  
Dependencies/risks/study: ensures strict value constraints.

### `sources/desktop/gtk/testsuite/css/parser/filter-invalid7.ref.css`
Purpose/integration: empty expected stylesheet for invalid saturate.  
Symbols/config: none.  
Dependencies/risks/study: declaration is fully rejected.

### `sources/desktop/gtk/testsuite/css/parser/filter-invalid8.css`
Purpose/integration: invalid negative `sepia`.  
Symbols/config: `sepia(-100%)`.  
Dependencies/risks/study: filter function domain enforcement.

### `sources/desktop/gtk/testsuite/css/parser/filter-invalid8.errors`
Purpose/integration: expected unknown-value error.  
Symbols/config: `GTK_CSS_PARSER_ERROR_UNKNOWN_VALUE`.  
Dependencies/risks/study: strict parser semantics test.

### `sources/desktop/gtk/testsuite/css/parser/filter-invalid8.ref.css`
Purpose/integration: empty expected output.  
Symbols/config: none.  
Dependencies/risks/study: invalid declaration must not survive normalization.

### `sources/desktop/gtk/testsuite/css/parser/filter-invalid9.css`
Purpose/integration: syntax-invalid `drop-shadow` argument shape test.  
Symbols/config: `drop-shadow(none)`.  
Dependencies/risks/study: grammar-level (not value-range) rejection.

### `sources/desktop/gtk/testsuite/css/parser/filter-invalid9.errors`
Purpose/integration: expected `GTK_CSS_PARSER_ERROR_SYNTAX`.  
Symbols/config: token range on `none`.  
Dependencies/risks/study: validates parser distinguishes syntax vs unknown-value cases.

### `sources/desktop/gtk/testsuite/css/parser/filter-invalid9.ref.css`
Purpose/integration: empty expected stylesheet after syntax failure.  
Symbols/config: none.  
Dependencies/risks/study: no fallback interpretation.

### `sources/desktop/gtk/testsuite/css/parser/filter-svg-invalid.css`
Purpose/integration: invalid external/SVG URL filter cases (bad scheme/content/missing fragment/file).  
Symbols/config: `url(...)` with malformed/non-SVG/missing-id/no-file scenarios across selectors `a`–`d`.  
Dependencies/risks/study: depends on URI loader and SVG fragment validator; includes IO and semantic failures.

### `sources/desktop/gtk/testsuite/css/parser/filter-svg-invalid.errors`
Purpose/integration: expected mixed diagnostics for invalid SVG filters.  
Symbols/config: `g-io-error-quark` codes plus `GTK_CSS_PARSER_ERROR_UNKNOWN_VALUE`.  
Dependencies/risks/study: checks integration between parser and GIO file/data loading paths.

### `sources/desktop/gtk/testsuite/css/parser/filter-svg-invalid.ref.css`
Purpose/integration: expected empty output (all invalid filters rejected).  
Symbols/config: none.  
Dependencies/risks/study: confirms failed external resource resolution does not produce partial style.

### `sources/desktop/gtk/testsuite/css/parser/filter-svg.css`
Purpose/integration: valid SVG filter URL acceptance test.  
Symbols/config: one data-URI SVG filter and one external `filters.svg#myfirstfilter`.  
Dependencies/risks/study: exercises URI parsing + fragment references in positive path.

### `sources/desktop/gtk/testsuite/css/parser/filter-svg.ref.css`
Purpose/integration: expected pass-through serialization for valid SVG filter URLs.  
Symbols/config: URLs preserved verbatim.  
Dependencies/risks/study: ensures no unintended normalization/breakage of URL filters.

### `sources/desktop/gtk/testsuite/css/parser/filter.css`
Purpose/integration: broad valid `filter` grammar coverage.  
Symbols/config: global keywords (`initial/inherit/unset`), `none`, multi-function chain, `drop-shadow` argument ordering.  
Dependencies/risks/study: canonical function serialization behavior.

### `sources/desktop/gtk/testsuite/css/parser/filter.ref.css`
Purpose/integration: expected normalized filter serialization.  
Symbols/config: `drop-shadow` reordered to `offsets` then color.  
Dependencies/risks/study: catches serializer/operator ordering changes.

### `sources/desktop/gtk/testsuite/css/parser/filters.svg`
Purpose/integration: external fixture resource for valid SVG filter URL tests.  
Symbols/config: `<filter id='myfirstfilter'><feGaussianBlur stdDeviation='2 4'/></filter>`.  
Dependencies/risks/study: consumed by `filter-svg.css`; path and fragment ID stability are critical.

### `sources/desktop/gtk/testsuite/css/parser/font-family.css`
Purpose/integration: font-family grammar coverage (keywords, quoted/unquoted, lists, multi-word names, Unicode).  
Symbols/config: examples `Macaroni`, comma lists, `楷体`.  
Dependencies/risks/study: tests tokenizer quoting rules and non-ASCII family handling.

### `sources/desktop/gtk/testsuite/css/parser/font-family.ref.css`
Purpose/integration: expected canonical family quoting and list normalization.  
Symbols/config: all family names serialized as quoted strings.  
Dependencies/risks/study: ensures consistent string escaping/serialization for i18n names.

### `sources/desktop/gtk/testsuite/css/parser/font-features-invalid1.css`
Purpose/integration: invalid empty string tag for `font-feature-settings`.  
Symbols/config: `font-feature-settings: ""`.  
Dependencies/risks/study: tag length/format enforcement.

### `sources/desktop/gtk/testsuite/css/parser/font-features-invalid1.errors`
Purpose/integration: expected unknown-value diagnostic.  
Symbols/config: `GTK_CSS_PARSER_ERROR_UNKNOWN_VALUE`.  
Dependencies/risks/study: prevents accepting empty OpenType tags.

### `sources/desktop/gtk/testsuite/css/parser/font-features-invalid1.ref.css`
Purpose/integration: empty output for invalid declaration.  
Symbols/config: none.  
Dependencies/risks/study: strict rejection behavior.

### `sources/desktop/gtk/testsuite/css/parser/font-features-invalid2.css`
Purpose/integration: invalid escaped tag string case.  
Symbols/config: `"abc\A" 1`.  
Dependencies/risks/study: validates 4-char ASCII tag constraints.

### `sources/desktop/gtk/testsuite/css/parser/font-features-invalid2.errors`
Purpose/integration: expected unknown-value error for malformed feature tag.  
Symbols/config: error span covers invalid string token.  
Dependencies/risks/study: protects OpenType feature parser.

### `sources/desktop/gtk/testsuite/css/parser/font-features-invalid2.ref.css`
Purpose/integration: empty expected output.  
Symbols/config: none.  
Dependencies/risks/study: declaration should be dropped.

### `sources/desktop/gtk/testsuite/css/parser/font-features-invalid3.css`
Purpose/integration: syntax-invalid unquoted tag ident case.  
Symbols/config: `font-feature-settings: dlig;` without quotes.  
Dependencies/risks/study: grammar strictness test.

### `sources/desktop/gtk/testsuite/css/parser/font-features-invalid3.errors`
Purpose/integration: expected syntax error.  
Symbols/config: `GTK_CSS_PARSER_ERROR_SYNTAX`.  
Dependencies/risks/study: ensures ident shorthand is not silently accepted.

### `sources/desktop/gtk/testsuite/css/parser/font-features-invalid3.ref.css`
Purpose/integration: empty expected output after syntax failure.  
Symbols/config: none.  
Dependencies/risks/study: no partial parse fallback.

### `sources/desktop/gtk/testsuite/css/parser/font-features.css`
Purpose/integration: valid `font-feature-settings` coverage.  
Symbols/config: global keywords, `normal`, multi-feature list with `off` and numeric values.  
Dependencies/risks/study: checks feature value coercion/normalization.

### `sources/desktop/gtk/testsuite/css/parser/font-features.ref.css`
Purpose/integration: canonical output for valid font features.  
Symbols/config: `off` normalized to `0`; default tag value shown as `1`.  
Dependencies/risks/study: confirms semantic normalization rules.

### `sources/desktop/gtk/testsuite/css/parser/font-size.css`
Purpose/integration: full `font-size` keyword/unit coverage.  
Symbols/config: absolute/relative keywords and units (`px`, `pt`, `em`, `ex`, `in`, `cm`, `mm`, `%`).  
Dependencies/risks/study: parser acceptance matrix for size syntax.

### `sources/desktop/gtk/testsuite/css/parser/font-size.ref.css`
Purpose/integration: expected pass-through canonical output for accepted size forms.  
Symbols/config: values preserved, global keywords retained.  
Dependencies/risks/study: catches unintended unit conversions/serialization changes.

### `sources/desktop/gtk/testsuite/css/parser/font-stretch.css`
Purpose/integration: validates accepted `font-stretch` keyword set.  
Symbols/config: ultra-condensed through ultra-expanded plus global keywords.  
Dependencies/risks/study: keyword enum coverage.

### `sources/desktop/gtk/testsuite/css/parser/font-stretch.ref.css`
Purpose/integration: canonical output for font-stretch values.  
Symbols/config: values preserved.  
Dependencies/risks/study: detects enum parsing or serialization drift.

### `sources/desktop/gtk/testsuite/css/parser/font-style.css`
Purpose/integration: `font-style` keyword coverage (`normal/oblique/italic` + globals).  
Symbols/config: straightforward value set.  
Dependencies/risks/study: baseline parser sanity for style axis.

### `sources/desktop/gtk/testsuite/css/parser/font-style.ref.css`
Purpose/integration: expected canonical output for style values.  
Symbols/config: unchanged keywords.  
Dependencies/risks/study: safeguards against accidental normalization differences.

### `sources/desktop/gtk/testsuite/css/parser/font-variant.css`
Purpose/integration: shorthand and subproperty interaction test for font variants.  
Symbols/config: `font-variant` plus explicit `font-variant-ligatures/numeric/east-asian`.  
Dependencies/risks/study: verifies shorthand expansion and selective overrides.

### `sources/desktop/gtk/testsuite/css/parser/font-variant.ref.css`
Purpose/integration: expected expansion of shorthand to six subproperties; explicit f-rule keeps only set subproperties.  
Symbols/config: `font-variant-*` longhands with initial/inherit/unset propagation.  
Dependencies/risks/study: critical for shorthand reset semantics.

### `sources/desktop/gtk/testsuite/css/parser/font-weight-invalid.css`
Purpose/integration: invalid out-of-range low numeric weight case.  
Symbols/config: `font-weight: 0`.  
Dependencies/risks/study: numeric domain enforcement.

### `sources/desktop/gtk/testsuite/css/parser/font-weight-invalid.errors`
Purpose/integration: expected unknown-value diagnostic.  
Symbols/config: `GTK_CSS_PARSER_ERROR_UNKNOWN_VALUE`.  
Dependencies/risks/study: guards font-weight validation.

### `sources/desktop/gtk/testsuite/css/parser/font-weight-invalid.ref.css`
Purpose/integration: empty expected output.  
Symbols/config: none.  
Dependencies/risks/study: invalid declaration dropped.

### `sources/desktop/gtk/testsuite/css/parser/font-weight-invalid1.css`
Purpose/integration: duplicate invalid case (`0`) for consistency/coverage.  
Symbols/config: same invalid numeric weight.  
Dependencies/risks/study: ensures duplicate test paths behave identically.

### `sources/desktop/gtk/testsuite/css/parser/font-weight-invalid1.errors`
Purpose/integration: expected unknown-value error for invalid1.  
Symbols/config: same code/range class as invalid baseline.  
Dependencies/risks/study: detects inconsistent diagnostics across equivalent inputs.

### `sources/desktop/gtk/testsuite/css/parser/font-weight-invalid1.ref.css`
Purpose/integration: empty output expectation for invalid1.  
Symbols/config: none.  
Dependencies/risks/study: consistency check with invalid baseline.

### `sources/desktop/gtk/testsuite/css/parser/font-weight-invalid2.css`
Purpose/integration: invalid out-of-range high numeric weight case.  
Symbols/config: `font-weight: 1001`.  
Dependencies/risks/study: upper-bound validation.

### `sources/desktop/gtk/testsuite/css/parser/font-weight-invalid2.errors`
Purpose/integration: expected unknown-value diagnostic for >1000-like invalid input.  
Symbols/config: parser error code/range.  
Dependencies/risks/study: catches weakened validation.

### `sources/desktop/gtk/testsuite/css/parser/font-weight-invalid2.ref.css`
Purpose/integration: expected empty stylesheet after rejection.  
Symbols/config: none.  
Dependencies/risks/study: validates drop behavior.

### `sources/desktop/gtk/testsuite/css/parser/font-weight.css`
Purpose/integration: valid `font-weight` keyword and numeric coverage.  
Symbols/config: `normal/bold/bolder/lighter` and 100..900 steps.  
Dependencies/risks/study: checks alias mapping and accepted numeric set.

### `sources/desktop/gtk/testsuite/css/parser/font-weight.ref.css`
Purpose/integration: canonical weight output with alias normalization.  
Symbols/config: `normal -> 400`, `bold -> 700`, relatives preserved.  
Dependencies/risks/study: confirms keyword mapping rules.

### `sources/desktop/gtk/testsuite/css/parser/freed-string-in-error-messages.css`
Purpose/integration: regression test for parser error handling safety (likely UAF-related historical bug).  
Symbols/config: invalid `border-image-slice` units (`px` where numbers expected).  
Dependencies/risks/study: ensures error reporting path remains memory-safe and deterministic.

### `sources/desktop/gtk/testsuite/css/parser/freed-string-in-error-messages.errors`
Purpose/integration: expected syntax error for invalid border-image-slice.  
Symbols/config: `GTK_CSS_PARSER_ERROR_SYNTAX`.  
Dependencies/risks/study: verifies failure mode that previously triggered unsafe messaging path.

### `sources/desktop/gtk/testsuite/css/parser/freed-string-in-error-messages.ref.css`
Purpose/integration: empty output for invalid declaration.  
Symbols/config: none.  
Dependencies/risks/study: confirms rejection without crash artifacts.

### `sources/desktop/gtk/testsuite/css/parser/hash-at-end.css`
Purpose/integration: lexer EOF edge case (`#` at file end).  
Symbols/config: incomplete `background: #`.  
Dependencies/risks/study: validates graceful syntax failure at EOF.

### `sources/desktop/gtk/testsuite/css/parser/hash-at-end.errors`
Purpose/integration: expected combination of syntax error/warnings over truncated declaration/rule.  
Symbols/config: one `ERROR_SYNTAX` plus recovery warnings.  
Dependencies/risks/study: important for robust EOF recovery logic.

### `sources/desktop/gtk/testsuite/css/parser/hash-at-end.ref.css`
Purpose/integration: empty output after malformed EOF input.  
Symbols/config: none.  
Dependencies/risks/study: confirms no partial token leakage.

### `sources/desktop/gtk/testsuite/css/parser/hsl.css`
Purpose/integration: broad HSL/HSLA grammar and conversion coverage (legacy commas, modern space-separated, slash alpha, angle units, `calc()`, invalid forms).  
Symbols/config: selectors `a`–`q` with both valid and intentionally invalid syntax variants.  
Dependencies/risks/study: paired errors/ref validate both color conversion math and syntax gatekeeping.

### `sources/desktop/gtk/testsuite/css/parser/hsl.errors`
Purpose/integration: expected syntax diagnostics for invalid HSL forms in `f`, `m`–`q` patterns.  
Symbols/config: multiple `GTK_CSS_PARSER_ERROR_SYNTAX` entries at malformed token positions.  
Dependencies/risks/study: ensures parser distinguishes modern grammar support boundaries.

### `sources/desktop/gtk/testsuite/css/parser/hsl.ref.css`
Purpose/integration: expected RGB/RGBA conversions for valid HSL inputs only.  
Symbols/config: canonical numeric color outputs (including alpha and angle normalization).  
Dependencies/risks/study: catches hue wrapping/percentage interpretation/calc-evaluation regressions.

### `sources/desktop/gtk/testsuite/css/parser/icon-weight.css`
Purpose/integration: GTK-specific property `-gtk-icon-weight` range/keyword coverage.  
Symbols/config: mirrors font-weight set plus extra values `1` and `1000`.  
Dependencies/risks/study: verifies custom property validator differs from standard `font-weight` constraints.

### `sources/desktop/gtk/testsuite/css/parser/icon-weight.ref.css`
Purpose/integration: canonical output for icon-weight values.  
Symbols/config: `normal/bold` normalized to 400/700; unusual endpoints preserved.  
Dependencies/risks/study: confirms GTK-specific semantic mapping.

### `sources/desktop/gtk/testsuite/css/parser/import-cyclic-1.css`
Purpose/integration: cyclic `@import` graph test node 1.  
Symbols/config: imports node 2, then local `a { padding-top: 1px; }`.  
Dependencies/risks/study: validates cycle detection while retaining non-import declarations.

### `sources/desktop/gtk/testsuite/css/parser/import-cyclic-1.errors`
Purpose/integration: expected import-cycle error emitted from the cycle-closing file.  
Symbols/config: `GTK_CSS_PARSER_ERROR_IMPORT` referencing `import-cyclic-3.css`.  
Dependencies/risks/study: checks error attribution path in recursive import stack.

### `sources/desktop/gtk/testsuite/css/parser/import-cyclic-1.ref.css`
Purpose/integration: expected concatenated declarations from traversed imports despite cycle warning.  
Symbols/config: three `a { padding-top: ... }` blocks (3,2,1 order).  
Dependencies/risks/study: verifies partial import resolution and continuation semantics.

### `sources/desktop/gtk/testsuite/css/parser/import-cyclic-2.css`
Purpose/integration: cyclic import graph node 2.  
Symbols/config: imports node 3, declares `padding-top: 2px`.  
Dependencies/risks/study: cycle handling symmetry test.

### `sources/desktop/gtk/testsuite/css/parser/import-cyclic-2.errors`
Purpose/integration: expected cycle import error for node-2 entrypoint.  
Symbols/config: error points to `import-cyclic-1.css`.  
Dependencies/risks/study: confirms cycle detection independent of chosen root.

### `sources/desktop/gtk/testsuite/css/parser/import-cyclic-2.ref.css`
Purpose/integration: expected resolved declaration order for node-2 root.  
Symbols/config: padding values appear 1,3,2.  
Dependencies/risks/study: important for deterministic import traversal order.

### `sources/desktop/gtk/testsuite/css/parser/import-cyclic-3.css`
Purpose/integration: cyclic import graph node 3.  
Symbols/config: imports node 1, declares `padding-top: 3px`.  
Dependencies/risks/study: third root for cycle-handling consistency.

### `sources/desktop/gtk/testsuite/css/parser/import-cyclic-3.errors`
Purpose/integration: expected import cycle error for node-3 entrypoint.  
Symbols/config: points to `import-cyclic-2.css`.  
Dependencies/risks/study: checks diagnostic consistency across cycle permutations.

### `sources/desktop/gtk/testsuite/css/parser/import-cyclic-3.ref.css`
Purpose/integration: expected declaration sequence for node-3 root.  
Symbols/config: padding values 2,1,3.  
Dependencies/risks/study: validates traversal ordering logic.

### `sources/desktop/gtk/testsuite/css/parser/import-nonexistant.css`
Purpose/integration: missing import file handling test.  
Symbols/config: intentionally absurd filename; followed by valid local rule.  
Dependencies/risks/study: ensures parser continues after import failure.

### `sources/desktop/gtk/testsuite/css/parser/import-nonexistant.errors`
Purpose/integration: expected `GTK_CSS_PARSER_ERROR_IMPORT` for missing file.  
Symbols/config: error range covers `@import` directive.  
Dependencies/risks/study: verifies IO failure mapping into parser diagnostics.

### `sources/desktop/gtk/testsuite/css/parser/import-nonexistant.ref.css`
Purpose/integration: expected retention of subsequent local declarations.  
Symbols/config: `font-family` rule preserved.  
Dependencies/risks/study: confirms non-fatal import errors.

### `sources/desktop/gtk/testsuite/css/parser/import-recursive.css`
Purpose/integration: self-import recursion test.  
Symbols/config: `@import url("import-recursive.css");` plus local declaration missing terminal semicolon.  
Dependencies/risks/study: tests both recursion detection and recovery from minor syntax issue.

### `sources/desktop/gtk/testsuite/css/parser/import-recursive.errors`
Purpose/integration: expected import recursion error plus syntax warning on missing semicolon boundary.  
Symbols/config: `ERROR_IMPORT` and `WARNING_SYNTAX`.  
Dependencies/risks/study: validates multiple diagnostic emission in one file.

### `sources/desktop/gtk/testsuite/css/parser/import-recursive.ref.css`
Purpose/integration: expected normalized local rule retained despite recursive import.  
Symbols/config: semicolon restored in canonical output.  
Dependencies/risks/study: confirms parser recovery and serializer normalization.

### `sources/desktop/gtk/testsuite/css/parser/integer.css`
Purpose/integration: numeric token acceptance/rejection matrix via `opacity` property.  
Symbols/config: integers, negatives, large bounds, floats, units, hex/octal-like, idents, strings, unary plus/double minus/space-separated sign.  
Dependencies/risks/study: clarifies tokenizer semantics and numeric coercions (notably octal-like `0377` -> `377` in ref).

### `sources/desktop/gtk/testsuite/css/parser/integer.errors`
Purpose/integration: expected syntax errors for invalid numeric forms (`3px`, `0xFF`, nonumber, string, `--5`, `- 10`).  
Symbols/config: six `GTK_CSS_PARSER_ERROR_SYNTAX` locations.  
Dependencies/risks/study: guards lexer/parser numeric grammar strictness.

### `sources/desktop/gtk/testsuite/css/parser/integer.ref.css`
Purpose/integration: expected accepted subset with normalization (`1.0` -> `1`, `+3` -> `3`, `0377` -> `377`).  
Symbols/config: only valid selectors retained (`a,b,c,d,e,f,i,l`).  
Dependencies/risks/study: documents actual numeric coercion behavior for future parser changes.

### `sources/desktop/gtk/testsuite/css/parser/keyframes-empty.css`
Purpose/integration: exhaustive combinatorial stress test for `@keyframes` parsing with empty blocks.  
Symbols/config: thousands of generated keyframe rules using permutations of `from`, `to`, `12.5%`, `75%`, duplicates, and varying step counts.  
Dependencies/risks/study: high-value fuzz-like corpus for parser performance, duplicate-selector handling, and normalization stability; risks include slow parsing, memory pressure, and nondeterministic ordering bugs if internal keyframe map logic changes.

