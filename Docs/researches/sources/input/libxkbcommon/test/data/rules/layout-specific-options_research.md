# Research: sources/input/libxkbcommon/test/data/rules/layout-specific-options

Source group: `group-022785-329c9533c23b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/libxkbcommon/test/data/rules/evdev.xml`
- **Purpose:** Canonical XKB registry test fixture listing keyboard `modelList`, `layoutList`(+`variantList`), and `optionList`.
- **Important symbols/configuration:** `configItem` blocks (`name`, `description`, optional `vendor`, `countryList`, `languageList`, `hwList`); option groups with `allowMultipleSelection`; many `%`-style rule names mirrored by options (e.g., `grp:*`, `lv3:*`, `caps:*`).
- **Dependencies:** References `xkb.dtd` via `<!DOCTYPE xkbConfigRegistry SYSTEM "xkb.dtd">`; consumed by registry/rules parsers in test suite.
- **Integration role:** Provides broad real-world-like coverage for parsing, normalization, indexing, and option resolution behavior.
- **Risks:** Very large and hand-edited; contains legacy inconsistencies/duplication patterns (e.g., repeated model names, mixed vendor metadata) that can hide regressions or produce ambiguous expectations.
- **Study notes:** Use as a “stress corpus” for XML + semantic handling, not as a clean authoritative catalog.

## FILE: `sources/input/libxkbcommon/test/data/rules/extended-wild-cards`
- **Purpose:** Tests extended wildcard qualifiers (`<none>`, `<some>`, `<any>`, `*`) in layout/variant mapping.
- **Important symbols/configuration:** `layout[any] variant[any]`; expansions like `%l[%i]`, `%(v[%i])`, and `%i`; fallback catch-all order.
- **Dependencies:** XKB rules parser with wildcard qualifier semantics.
- **Integration role:** Verifies priority/compatibility behavior between old wildcard style and extended qualifiers.
- **Risks:** Subtle precedence bugs if matcher order changes.
- **Study notes:** Compare rows top-to-bottom; later broad catch-alls should not override earlier specific rows.

## FILE: `sources/input/libxkbcommon/test/data/rules/groups`
- **Purpose:** Tests `$` group variable definitions and expansion in model/layout matching.
- **Important symbols/configuration:** `$model_group`, `$layout_group`; multi-line continuation with `\`; mappings for keycodes/symbols/types/compat.
- **Dependencies:** Variable tokenizer/expander in rules engine.
- **Integration role:** Confirms grouped aliases resolve before wildcard fallback.
- **Risks:** Continuation parsing and whitespace sensitivity.
- **Study notes:** Includes both `layout variant` and `layout` symbol tables to test resolution overlap.

## FILE: `sources/input/libxkbcommon/test/data/rules/inc-dst-loop-twice`
- **Purpose:** Include-target fixture that re-includes `inc-src-loop-twice`, creating a loop path.
- **Important symbols/configuration:** Normal base rules + `! include %S/inc-src-loop-twice`.
- **Dependencies:** Include resolver, cycle detection.
- **Integration role:** Used to verify include-loop handling when recursion path repeats.
- **Risks:** Infinite recursion if loop guard fails.
- **Study notes:** Contains option mapping too, so parser must preserve prior entries even when include loop is detected/stopped.

## FILE: `sources/input/libxkbcommon/test/data/rules/inc-dst-simple`
- **Purpose:** Basic include destination rules file with complete minimal Kc/Sm/Types/Compat and one option.
- **Important symbols/configuration:** Specific `my_model`/`my_layout` rows plus wildcard defaults.
- **Dependencies:** None beyond baseline rules parser.
- **Integration role:** Reused as stable include payload by multiple include-source tests.
- **Risks:** Acts as baseline; any accidental edit can break many tests.
- **Study notes:** Good “control” fixture for include behavior comparisons.

## FILE: `sources/input/libxkbcommon/test/data/rules/inc-no-newline`
- **Purpose:** Tests lexer robustness with multiple `! include` directives and another directive on one line.
- **Important symbols/configuration:** `! include ... !include ... ! layout = symbols` same-line chaining.
- **Dependencies:** Tokenization and directive boundary parsing.
- **Integration role:** Guards against newline-assumption bugs.
- **Risks:** Easy to mis-handle as a single malformed directive.
- **Study notes:** Specifically targets parser state machine, not semantic rules output.

## FILE: `sources/input/libxkbcommon/test/data/rules/inc-src-before-after`
- **Purpose:** Verifies include insertion between pre/post local rule blocks.
- **Important symbols/configuration:** One rule before include, include `inc-dst-simple`, one rule after include.
- **Dependencies:** Include splicing order.
- **Integration role:** Ensures included content is merged at include location, not appended/prepended globally.
- **Risks:** Ordering regressions change effective precedence.
- **Study notes:** Useful when debugging final rule table order.

## FILE: `sources/input/libxkbcommon/test/data/rules/inc-src-loop-twice`
- **Purpose:** Entry fixture that includes `inc-dst-loop-twice`, participating in 2-file include loop.
- **Important symbols/configuration:** Minimal prelude + recursive include.
- **Dependencies:** Include loop detector.
- **Integration role:** Paired with `inc-dst-loop-twice` for loop-twice scenario.
- **Risks:** Same recursion risk as paired file.
- **Study notes:** Distinct from self-loop file (`inc-src-looped`).

## FILE: `sources/input/libxkbcommon/test/data/rules/inc-src-looped`
- **Purpose:** Self-include loop test.
- **Important symbols/configuration:** `! include %S/inc-src-looped`.
- **Dependencies:** Direct self-cycle handling.
- **Integration role:** Fast-path regression test for simplest loop case.
- **Risks:** Infinite include recursion.
- **Study notes:** Smallest possible loop reproducer.

## FILE: `sources/input/libxkbcommon/test/data/rules/inc-src-nested`
- **Purpose:** Nested include chain test.
- **Important symbols/configuration:** Includes `inc-src-simple`, which includes another file.
- **Dependencies:** Recursive include traversal.
- **Integration role:** Ensures multi-level include expansion works.
- **Risks:** Path resolution mistakes across nesting depth.
- **Study notes:** Useful for validating include stack behavior.

## FILE: `sources/input/libxkbcommon/test/data/rules/inc-src-options`
- **Purpose:** Tests option-table merging before/after include.
- **Important symbols/configuration:** Local `option=compat`, include `inc-dst-simple`, then local `option=symbols`.
- **Dependencies:** Section merge logic across include boundaries.
- **Integration role:** Checks that option namespaces (`compat` vs `symbols`) coexist and preserve order.
- **Risks:** Option collision/overwrite bugs.
- **Study notes:** Contains colon in option name (`colon:opt`) to test token parsing.

## FILE: `sources/input/libxkbcommon/test/data/rules/inc-src-relative-path`
- **Purpose:** Tests include path resolution without `%S`.
- **Important symbols/configuration:** `! include inc-dst-simple`.
- **Dependencies:** Relative-path include resolver.
- **Integration role:** Verifies current-directory or rules-path semantics.
- **Risks:** Environment-dependent path resolution regressions.
- **Study notes:** Compare behavior with `%S/...` fixtures.

## FILE: `sources/input/libxkbcommon/test/data/rules/inc-src-simple`
- **Purpose:** Simple include-source fixture with one local mapping then include.
- **Important symbols/configuration:** Local `layout=symbols` row + `%S/inc-dst-simple`.
- **Dependencies:** Include merge.
- **Integration role:** Baseline include expansion scenario.
- **Risks:** Precedence bugs if local/included rows reorder.
- **Study notes:** Good first fixture when debugging include parser.

## FILE: `sources/input/libxkbcommon/test/data/rules/index`
- **Purpose:** Tests numeric layout indices `[1..4]` and option-triggered symbol additions per group.
- **Important symbols/configuration:** `$layouts` variable; `layout[1..4] option = symbols`; `+extra:n` targets.
- **Dependencies:** Group index handling, `%i` routing.
- **Integration role:** Validates per-layout-group symbol augmentation.
- **Risks:** Off-by-one group index bugs.
- **Study notes:** Includes complete default Kc/Sm/Types/Compat fallback set.

## FILE: `sources/input/libxkbcommon/test/data/rules/invalid-group-index`
- **Purpose:** Negative test for invalid group index syntax.
- **Important symbols/configuration:** `layout[+1]`, `layout[+2]` and invalid qualifier usage.
- **Dependencies:** Grammar/validator for group index tokens.
- **Integration role:** Ensures parser rejects malformed group index forms.
- **Risks:** If accepted silently, downstream mapping ambiguity.
- **Study notes:** Comments mark expected invalid constructs explicitly.

## FILE: `sources/input/libxkbcommon/test/data/rules/invalid-group-qualifier`
- **Purpose:** Negative test for invalid group qualifier in mapping output.
- **Important symbols/configuration:** `+default_symbols:+2` marked invalid.
- **Dependencies:** RHS group qualifier validator.
- **Integration role:** Confirms invalid `:+N` forms are diagnosed.
- **Risks:** Silent acceptance could generate wrong symbol group assignment.
- **Study notes:** Keeps otherwise-valid baseline context to isolate one invalid line.

## FILE: `sources/input/libxkbcommon/test/data/rules/layout-specific-options`
- **Purpose:** Tests layout-scoped option application rules (`first`, `any`, explicit `[1]`, `[2]`) vs global option behavior.
- **Important symbols/configuration:** `layout[first]`, `layout[any]`, `layout[1]/[2]` with `option`; `opt1..opt7`.
- **Dependencies:** Special index semantics and option dispatch.
- **Integration role:** Validates feature introducing layout-specific options.
- **Risks:** Misapplication of options to wrong layout groups.
- **Study notes:** `! option = symbols` block (`opt7`) is explicitly “never layout-specific.”

## FILE: `sources/input/libxkbcommon/test/data/rules/merge-mode-replace`
- **Purpose:** Exercises merge operators, especially replace (`^`) vs append (`+`) and alternatives (`|`).
- **Important symbols/configuration:** Option rows `replace:*`, `grp:menu_toggle`; mixed operator chains on RHS.
- **Dependencies:** Merge-mode parser/evaluator.
- **Integration role:** Ensures replacement semantics correctly override prior fragments.
- **Risks:** Operator precedence/order bugs alter final symbols.
- **Study notes:** Contains indexed layout symbol mappings too, so merge effects can be observed across groups.

## FILE: `sources/input/libxkbcommon/test/data/rules/multiple-groups`
- **Purpose:** Tests automatic insertion of `us` as first layout when only one layout provided.
- **Important symbols/configuration:** Dual-row rule on `model layout`; fallback adds `pc+us+%l%(v):2`; includes `evdev`.
- **Dependencies:** Multi-layout composition and include of base rules.
- **Integration role:** Verifies multi-group generation behavior.
- **Risks:** Wrong group numbering/order after insertion.
- **Study notes:** Option `multiple-groups` toggles additional symbol component.

## FILE: `sources/input/libxkbcommon/test/data/rules/multiple-options`
- **Purpose:** Tests handling of multiple options across `compat` and `symbols` sections in one file.
- **Important symbols/configuration:** `option111/option1/option11`, `option3`, `colon:opt`.
- **Dependencies:** Option tokenization, matching, and ordered merges.
- **Integration role:** Baseline for multi-option parse/merge correctness.
- **Risks:** Prefix-like names (`option1` vs `option11` vs `option111`) can expose substring matching bugs.
- **Study notes:** Mirrors `simple` plus expanded options coverage.

## FILE: `sources/input/libxkbcommon/test/data/rules/partial`
- **Purpose:** Base rules intended to be combined with `partial.pre` and `partial.post`.
- **Important symbols/configuration:** Generic model-to-evdev/pc/complete mappings; `layout[any]` expansion `%l[%i]%(v[%i]):%i`.
- **Dependencies:** Test harness that concatenates partial segments.
- **Integration role:** Verifies staged assembly of rules file.
- **Risks:** If segment ordering changes, final precedence changes.
- **Study notes:** Comments explicitly define pre/post composition intent.

## FILE: `sources/input/libxkbcommon/test/data/rules/partial.post`
- **Purpose:** Post-segment for `partial`, adding extra layout and option mappings.
- **Important symbols/configuration:** `l2 = +extra:%i`; `option opt:a = +a:%i`.
- **Dependencies:** Combined with `partial` base.
- **Integration role:** Confirms late-appended rules can refine layout and option behavior.
- **Risks:** `%i` reliance requires valid active layout index context.
- **Study notes:** Minimal lines isolate post-merge effects.

## FILE: `sources/input/libxkbcommon/test/data/rules/partial.pre`
- **Purpose:** Pre-segment for `partial`, adding model-specific overrides.
- **Important symbols/configuration:** `model m1` overrides for `keycodes` and `symbols`.
- **Dependencies:** Combined before `partial`.
- **Integration role:** Ensures early segment overrides participate in final merge.
- **Risks:** Override precedence could be lost if pre segment appended incorrectly.
- **Study notes:** Useful for checking first-match vs last-merge behavior.

## FILE: `sources/input/libxkbcommon/test/data/rules/simple`
- **Purpose:** Canonical minimal complete rules fixture.
- **Important symbols/configuration:** Specific `my_model/my_layout/my_variant` plus wildcard defaults; one `option=compat`.
- **Dependencies:** Core rules parser only.
- **Integration role:** Baseline “known-good” fixture for many parser tests.
- **Risks:** Any syntax/spacing change can ripple through many test expectations.
- **Study notes:** Compare against `inc-dst-simple` and BOM variants.

## FILE: `sources/input/libxkbcommon/test/data/rules/special_indices`
- **Purpose:** Comprehensive test for special indices (`single`, `first`, `later`, `any`) and valid/invalid combinations.
- **Important symbols/configuration:** Extensive blocks with `%i`, variant-index qualifiers, invalid mappings intentionally included, option+layout special-index merges.
- **Dependencies:** Index semantic engine, validator, merge ordering across KcCGST.
- **Integration role:** High-coverage conformance fixture for special-index rules.
- **Risks:** Very dense; easy to break ordering/skip semantics; many lines intentionally invalid.
- **Study notes:** Comments describe expected skip/discard behavior and why some `%i` are invalid (no layout/variant context).

## FILE: `sources/input/libxkbcommon/test/data/rules/special_indices-limit`
- **Purpose:** Boundary test for `first`/`later` splitting with minimal config.
- **Important symbols/configuration:** `x:1` then `+x:%i`; empty `option=symbols` section.
- **Dependencies:** Layout cardinality handling for special indices.
- **Integration role:** Checks behavior near minimum data size.
- **Risks:** Edge-case bugs when only one layout exists.
- **Study notes:** Helpful for distinguishing `single` vs `first/later` code paths.

## FILE: `sources/input/libxkbcommon/test/data/rules/utf-16be_with_bom`
- **Purpose:** Encoding robustness test for UTF-16 BE BOM input.
- **Important symbols/configuration:** Content mirrors `simple` semantics, encoded non-UTF-8.
- **Dependencies:** File loader charset/BOM detection and transcoding.
- **Integration role:** Ensures parser accepts BOM-marked UTF-16 input.
- **Risks:** Misdetected endianness or BOM handling causes total parse failure.
- **Study notes:** Comment text appears to mention UTF-16LE in sample bytes; test likely checks decoder behavior rather than comment accuracy.

## FILE: `sources/input/libxkbcommon/test/data/rules/utf-16le_with_bom`
- **Purpose:** UTF-16 LE BOM decoding test.
- **Important symbols/configuration:** Same logical rule set as `simple`.
- **Dependencies:** BOM-based encoding detector.
- **Integration role:** Complements UTF-16BE test to cover both endian forms.
- **Risks:** LE/BE confusion, NUL-byte handling regressions.
- **Study notes:** Keep expected parsed AST same as plain UTF-8 fixture.

## FILE: `sources/input/libxkbcommon/test/data/rules/utf-32be`
- **Purpose:** UTF-32 BE encoded input robustness test.
- **Important symbols/configuration:** Same logical rules as `simple`, 32-bit code unit representation.
- **Dependencies:** UTF-32 decoder support and BOM/endianness logic.
- **Integration role:** Verifies parser path for wide encodings.
- **Risks:** Loader may reject/garble due to uncommon encoding.
- **Study notes:** Header comment text is not authoritative for encoding validity; byte pattern is the real test.

## FILE: `sources/input/libxkbcommon/test/data/rules/utf-8_with_bom`
- **Purpose:** UTF-8-with-BOM acceptance test.
- **Important symbols/configuration:** Explicit BOM marker before comment; rules content matches `simple`.
- **Dependencies:** UTF-8 BOM stripping.
- **Integration role:** Ensures BOM does not break first token recognition.
- **Risks:** Parser may treat BOM as part of first lexeme.
- **Study notes:** Good baseline for “BOM only” path vs UTF-16/32 transcoding.

## FILE: `sources/input/libxkbcommon/test/data/rules/wildcard`
- **Purpose:** Tests wildcard expansion with indexed layout/variant mappings plus geometry/types/compat sections.
- **Important symbols/configuration:** `*` matching; indexed `%l[n]%(v[n])`; mixed group qualifiers (`:2`, `:3`, `:4`); model+layout matching for compat.
- **Dependencies:** Wildcard matcher and index-aware formatter.
- **Integration role:** Validates default multi-layout symbol composition behavior.
- **Risks:** Index mismatch (e.g., `layout[4] variant[3]` header vs `%(...[4])`) can expose parser assumptions.
- **Study notes:** Includes geometry section unlike many fixtures, increasing section-coverage breadth.

## FILE: `sources/input/libxkbcommon/test/data/rules/xkb.dtd`
- **Purpose:** DTD schema defining valid XML structure for XKB config registry files.
- **Important symbols/configuration:** Element grammar for `xkbConfigRegistry`, `modelList`, `layoutList`, `optionList`, `configItem`, and attributes like `allowMultipleSelection`, `popularity`.
- **Dependencies:** XML validator/parser for `evdev.xml`.
- **Integration role:** Structural contract for registry fixtures and any XML-based registry import logic.
- **Risks:** DTD drift vs fixture content causes validation mismatch; optionality choices affect parser expectations.
- **Study notes:** `configItem` ordering is strict per DTD; useful when diagnosing XML parse/validation errors.

