# Research: sources/desktop/gtk/testsuite/svg/parser/too-many-elements.svg.gz

Source group: `group-010793-8c669180ed8a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/testsuite/svg/parser/too-many-elements.svg.gz`
- **Purpose**: Parser stress/limit test for extremely large SVG trees.
- **Important symbols/config**: Decompresses to one `<svg viewBox="0 0 10 10" ...>` containing **2,097,152** repeated `<rect width="10" height="10"/>` elements.
- **Dependencies**: Requires test harness support for `compressed = true` (see paired `.test`) and gzip decode before parse.
- **Integration role**: Validates parser behavior under pathological element counts (memory/time limits, element caps, overflow safety).
- **Risks**: OOM, long parse times, integer overflow in node counters, potential CI flakiness on low-memory machines.
- **Study notes**: Check whether expected outcome is graceful rejection vs successful parse with limits; correlate with parser’s max-element guard.

## `sources/desktop/gtk/testsuite/svg/parser/too-many-elements.test`
- **Purpose**: Harness metadata for the `too-many-elements` case.
- **Important symbols/config**: `[testcase] compressed = true`, `[reference] compressed = true`.
- **Dependencies**: Test runner must treat both input and reference as gzip streams.
- **Integration role**: Connects compressed fixture handling to parser normalization/comparison pipeline.
- **Risks**: Misconfigured runner could parse binary bytes as text and produce misleading failures.
- **Study notes**: Confirm matching `.ref.svg.gz` exists in suite and that decompression happens symmetrically.

## `sources/desktop/gtk/testsuite/svg/parser/transforms.ref.svg`
- **Purpose**: Canonicalized expected parse output for transform parsing.
- **Important symbols/config**: `transform='rotate(45, 0, 0) translate(-3, 5) scale(6, 6)'`, path `d='M 0 0 L 100 100'`.
- **Dependencies**: Parser normalization of shorthand transform arguments and path command casing.
- **Integration role**: Expected AST-to-serialized form for `transforms.svg`.
- **Risks**: Differences in default transform argument expansion may cause brittle comparisons.
- **Study notes**: Highlights parser rule: `rotate(a)` -> explicit center `(0,0)` and `scale(s)` -> `scale(s,s)`.

## `sources/desktop/gtk/testsuite/svg/parser/transforms.svg`
- **Purpose**: Input fixture with shorthand transforms and compact path syntax.
- **Important symbols/config**: `transform="rotate(45) translate(-3, 5) scale(6)"`, `d="m0 0 l100 100"`.
- **Dependencies**: SVG transform grammar + path parser.
- **Integration role**: Feeds normalization path validated by `transforms.ref.svg`.
- **Risks**: Ordering/whitespace preservation bugs; shorthand expansion inconsistencies.
- **Study notes**: Good probe for parser canonicalization rather than rendering semantics.

## `sources/desktop/gtk/testsuite/svg/parser/units.ref.svg`
- **Purpose**: Expected normalization for unit parsing acceptance.
- **Important symbols/config**: Circle attributes across unit families: unitless, `%`, `px`, `pt`, `in`, `cm`, `mm`, viewport (`vw`,`vh`,`vmin`,`vmax`), font-relative (`em`,`ex`).
- **Dependencies**: Length/unit tokenizer and serializer.
- **Integration role**: Golden reference for `units.svg`; likely verifies preservation/validity, not numeric conversion.
- **Risks**: Unsupported units could be silently dropped/rewritten; negative percentage handling edge cases.
- **Study notes**: Includes negative `cy` values and fractional radii to stress sign/float parsing.

## `sources/desktop/gtk/testsuite/svg/parser/units.svg`
- **Purpose**: Input covering broad length unit syntax.
- **Important symbols/config**: 13 `<circle>` elements with varied units in `cx/cy/r`.
- **Dependencies**: Parser unit acceptance matrix.
- **Integration role**: Source fixture paired with `units.ref.svg`.
- **Risks**: Divergence between CSS/SVG unit support policy and test expectations.
- **Study notes**: Useful checklist file for which units the GTK SVG parser intends to accept syntactically.

## `sources/desktop/gtk/testsuite/svg/parser/use.ref.svg`
- **Purpose**: Canonical output for `<use>` resolution syntax handling.
- **Important symbols/config**: `<defs><circle id='circle1'.../></defs>`, `<use href='#circle1'>`, second `<use>` with `x='10'`.
- **Dependencies**: ID reference parsing and `<use>` attribute support.
- **Integration role**: Golden output for `use.svg`.
- **Risks**: `href` vs legacy `xlink:href` compatibility gaps; position attribute inheritance bugs.
- **Study notes**: Test is parser-structural; no proof here of runtime clone expansion.

## `sources/desktop/gtk/testsuite/svg/parser/use.svg`
- **Purpose**: Input for minimal `<use>` cases.
- **Important symbols/config**: One referenced circle definition, two `<use>` instances.
- **Dependencies**: XML ID map + URI fragment parsing.
- **Integration role**: Paired with `use.ref.svg` for parse normalization.
- **Risks**: Ambiguous handling if resolver expects namespaced href forms.
- **Study notes**: Good baseline before testing nested/forward references.

## `sources/desktop/gtk/testsuite/svg/parser/view.ref.svg`
- **Purpose**: Expected serialization for `<view>` element parsing.
- **Important symbols/config**: `view1` has `viewBox='0 0 10 20'`; `view2` has `preserveAspectRatio='xMidYMid slice'`.
- **Dependencies**: `<view>` element support and attribute parsing.
- **Integration role**: Golden output for `view.svg`.
- **Risks**: Some engines ignore `<view>`; parser may accept but not use semantically.
- **Study notes**: Distinguishes geometric viewport (`viewBox`) from aspect-ratio policy parsing.

## `sources/desktop/gtk/testsuite/svg/parser/view.svg`
- **Purpose**: Input exercising `<view>` attributes in compact form.
- **Important symbols/config**: Self-closing `<view>` elements with `id`, `viewBox`, `preserveAspectRatio`.
- **Dependencies**: SVG structural parser.
- **Integration role**: Source for `view.ref.svg`.
- **Risks**: Self-closing handling and attribute normalization inconsistencies.
- **Study notes**: Pure parser coverage, no drawing primitives involved.

## `sources/desktop/gtk/testsuite/svg/parser/viewbox.ref.svg`
- **Purpose**: Canonical output for standard `viewBox` handling.
- **Important symbols/config**: Root `width='256' height='256' viewBox='-128 -128 256 256'`; circle `fill='rgb(0,0,0)'`.
- **Dependencies**: Root geometry parsing, color normalization (`black` -> `rgb(...)`).
- **Integration role**: Expected output for `viewbox.svg`.
- **Risks**: Negative min-x/min-y parsing bugs; color canonicalization drift.
- **Study notes**: Confirms parser canonicalizes color names and preserves signed viewBox coordinates.

## `sources/desktop/gtk/testsuite/svg/parser/viewbox.svg`
- **Purpose**: Input for root `viewBox` and basic shape parsing.
- **Important symbols/config**: XML declaration, explicit SVG namespace, `fill="black"`.
- **Dependencies**: XML prolog tolerance, namespace-aware parsing.
- **Integration role**: Source fixture for `viewbox.ref.svg`.
- **Risks**: Namespace/prolog differences affecting deterministic output.
- **Study notes**: Baseline for more complex `viewBox` whitespace/aspect tests.

## `sources/desktop/gtk/testsuite/svg/parser/viewbox2.ref.svg`
- **Purpose**: Expected canonical form for whitespace-tolerant `viewBox` plus `preserveAspectRatio='none'` and `overflow`.
- **Important symbols/config**: `viewBox='0 0 10 10'`, `overflow='hidden'`, `preserveAspectRatio='none'`.
- **Dependencies**: Numeric list trimming + attribute parsing.
- **Integration role**: Golden output for `viewbox2.svg`.
- **Risks**: Trimming/parsing bugs in space-padded numeric lists.
- **Study notes**: Demonstrates normalization of messy whitespace in `viewBox`.

## `sources/desktop/gtk/testsuite/svg/parser/viewbox2.svg`
- **Purpose**: Input with intentionally padded `viewBox` and attribute formatting.
- **Important symbols/config**: `viewBox="  0 0 10 10  "`, `preserveAspectRatio="none"`, `overflow="hidden"`.
- **Dependencies**: Robust tokenizer for attribute values.
- **Integration role**: Paired with `viewbox2.ref.svg`.
- **Risks**: Parser that requires exact token spacing would fail.
- **Study notes**: Good negative-control for whitespace normalization.

## `sources/desktop/gtk/testsuite/svg/parser/viewbox3.ref.svg`
- **Purpose**: Canonical expected output for non-default `preserveAspectRatio`.
- **Important symbols/config**: `preserveAspectRatio='xMinYMax slice'`, `viewBox='0 0 10 10'`.
- **Dependencies**: PreserveAspectRatio grammar.
- **Integration role**: Golden output for `viewbox3.svg`.
- **Risks**: Incorrect enum parsing/order validation.
- **Study notes**: Covers alignment + meetOrSlice mode combination.

## `sources/desktop/gtk/testsuite/svg/parser/viewbox3.svg`
- **Purpose**: Input for specific preserveAspectRatio policy.
- **Important symbols/config**: `preserveAspectRatio="xMinYMax slice"` on root SVG.
- **Dependencies**: Same as above.
- **Integration role**: Source fixture for comparison against `viewbox3.ref.svg`.
- **Risks**: Case sensitivity or token splitting mistakes.
- **Study notes**: Useful when auditing camera/viewport transform derivation.

## `sources/desktop/gtk/testsuite/svg/parser/wild.errors`
- **Purpose**: Expected parser error log for intentionally malformed parts of `wild.svg`.
- **Important symbols/config**:  
  - `47.26: (mpath / href): GTK_SVG_ERROR_INVALID_ATTRIBUTE`  
  - `47.26: (mpath / href): GTK_SVG_ERROR_MISSING_ATTRIBUTE`
- **Dependencies**: Error-reporting subsystem with stable location + code emission.
- **Integration role**: Asserts parser reports both invalid and missing `href` in `<mpath>`.
- **Risks**: Overly strict line/column coupling may break on formatting changes.
- **Study notes**: Dual error on one site implies validator runs multiple attribute checks.

## `sources/desktop/gtk/testsuite/svg/parser/wild.ref.svg`
- **Purpose**: Canonicalized output for a broad “messy real-world” SVG with animation, masking, clipping, transforms.
- **Important symbols/config**: `<mask>`, `<clipPath>`, `<animate>`, `<animateTransform>`, `<animateMotion>`, time normalization to `ms`, color normalization to `rgb(...)`, transform normalization (`scale(10, 10)`), cleaned URL refs (`url(#id)`).
- **Dependencies**: Many parser subsystems: style/color parsing, path parsing, animation timing grammar, reference URI parsing.
- **Integration role**: High-coverage integration fixture validating normalization and tolerated recovery from invalid constructs.
- **Risks**: Complex interactions may hide regressions; canonicalization policy changes can cascade failures.
- **Study notes**: Compare with `wild.svg` to understand exactly which non-canonical forms are accepted and rewritten.

## `sources/desktop/gtk/testsuite/svg/parser/wild.svg`
- **Purpose**: Stress/compatibility input with mixed syntax quality and partially invalid references.
- **Important symbols/config**: Quoted URL fragments like `url("#soo messy")`, `begin="+5s"`, color keywords, shorthand path commands (`h`, `v`), `<mpath href="p"/>` (missing `#` fragment form).
- **Dependencies**: Error-tolerant parser path plus diagnostics (`wild.errors`).
- **Integration role**: Source fixture that should parse largely successfully while emitting specific `mpath/href` errors.
- **Risks**: Recovery behavior may differ between parser versions, causing nondeterministic normalization/error sets.
- **Study notes**: Key file for studying parser robustness boundaries: accepted loose syntax vs explicitly flagged invalid attributes.

