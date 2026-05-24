# Research: sources/desktop/glib/gio/tests/schema-tests/array-default-not-in-choices.gschema.xml

Source group: `group-009809-2e44ea64f84e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/glib/gio/tests/schema-tests/array-default-not-in-choices.gschema.xml`
- **Purpose:** Negative fixture for `as` key where default array contains a value not allowed by `choices`.
- **Key symbols/config:** `schema id="test"`, key `test` type `as`, choices `{first,last}`, default includes `second`.
- **Dependencies/integration:** Consumed by GLib/GSettings schema compiler validation tests for array-choice enforcement.
- **Risks/study notes:** Confirms element-wise validation in arrays, not just type-level acceptance.

### `sources/desktop/glib/gio/tests/schema-tests/bad-choice.gschema.xml`
- **Purpose:** Negative fixture: default string is outside declared choice set.
- **Key symbols/config:** key `test` type `s`, default `'how'`, choices `who/what/where/when/why`.
- **Dependencies/integration:** Parser/validator path for choice membership checks.
- **Risks/study notes:** Similar to `choice-bad`; useful to catch regressions in strict default validation.

### `sources/desktop/glib/gio/tests/schema-tests/bad-key.gschema.xml`
- **Purpose:** Negative fixture for invalid key naming (`bad_key`).
- **Key symbols/config:** key name includes underscore; empty-string default.
- **Dependencies/integration:** Key-name lexical rules in schema compiler.
- **Risks/study notes:** Distinguishes naming constraints from value/type validity.

### `sources/desktop/glib/gio/tests/schema-tests/bad-key2.gschema.xml`
- **Purpose:** Negative fixture for invalid key name casing/format.
- **Key symbols/config:** key `BAD-key` contains uppercase letters.
- **Dependencies/integration:** Key identifier validation logic.
- **Risks/study notes:** Ensures lower-case/hyphen conventions are enforced.

### `sources/desktop/glib/gio/tests/schema-tests/bad-key3.gschema.xml`
- **Purpose:** Negative fixture for malformed key tokenization.
- **Key symbols/config:** key `bad--key` has repeated hyphen.
- **Dependencies/integration:** Key-name grammar checker.
- **Risks/study notes:** Prevents ambiguous or sloppy key naming patterns.

### `sources/desktop/glib/gio/tests/schema-tests/bad-key4.gschema.xml`
- **Purpose:** Negative fixture for trailing-hyphen key name.
- **Key symbols/config:** key `bad-key-`.
- **Dependencies/integration:** Same key lexical validator path.
- **Risks/study notes:** Checks boundary cases in key name parser.

### `sources/desktop/glib/gio/tests/schema-tests/bad-type.gschema.xml`
- **Purpose:** Negative fixture for invalid GVariant type string.
- **Key symbols/config:** key type `-%$#*(a!`, empty `<default>`.
- **Dependencies/integration:** GVariant type parser and schema compiler error reporting.
- **Risks/study notes:** Ensures malformed type signatures fail early.

### `sources/desktop/glib/gio/tests/schema-tests/bare-alias.gschema.xml`
- **Purpose:** Negative fixture for empty `<aliases/>` in string-choice-like context.
- **Key symbols/config:** key `test` type `s` with aliases tag but no entries/choices.
- **Dependencies/integration:** Alias block structural validation.
- **Risks/study notes:** Verifies aliases are not accepted as empty/no-op metadata.

### `sources/desktop/glib/gio/tests/schema-tests/cdata.gschema.xml`
- **Purpose:** Positive fixture for parsing defaults wrapped in CDATA.
- **Key symbols/config:** key `bla` type `as`, default `['<bla>','<bla>']` via CDATA.
- **Dependencies/integration:** XML parsing + GVariant literal parsing interoperability.
- **Risks/study notes:** Ensures escaping/content preservation works for special chars.

### `sources/desktop/glib/gio/tests/schema-tests/choice-alias.gschema.xml`
- **Purpose:** Positive fixture for valid choices plus aliases.
- **Key symbols/config:** choices `before/after`, aliases `pre->before`, `post->after`, default `'after'`.
- **Dependencies/integration:** Alias resolution tied to choice domain.
- **Risks/study notes:** Baseline for valid alias behavior against several invalid alias fixtures.

### `sources/desktop/glib/gio/tests/schema-tests/choice-bad.gschema.xml`
- **Purpose:** Negative fixture: default not among choices (ordering variation vs other files).
- **Key symbols/config:** choices present, default `'how'` invalid.
- **Dependencies/integration:** Choice/default consistency check.
- **Risks/study notes:** Redundant-by-design fixture helps guard parser-order sensitivity.

### `sources/desktop/glib/gio/tests/schema-tests/choice-badtype.gschema.xml`
- **Purpose:** Negative fixture for applying choices to non-string type.
- **Key symbols/config:** key type `i` with `<choices/>`.
- **Dependencies/integration:** Type compatibility rules for `choices`.
- **Risks/study notes:** Ensures string-only (or restricted) usage of choices is enforced.

### `sources/desktop/glib/gio/tests/schema-tests/choice-invalid-alias.gschema.xml`
- **Purpose:** Negative fixture for alias target not in choices.
- **Key symbols/config:** alias `pre->befor` typo; `post->after` valid.
- **Dependencies/integration:** Alias target lookup/validation.
- **Risks/study notes:** Checks partial-valid alias lists still fail globally.

### `sources/desktop/glib/gio/tests/schema-tests/choice-missing-value.gschema.xml`
- **Purpose:** Negative fixture for `<choice>` missing required `value`.
- **Key symbols/config:** empty `<choice />` under string key.
- **Dependencies/integration:** XML attribute presence validation for choice entries.
- **Risks/study notes:** Important for schema authoring diagnostics quality.

### `sources/desktop/glib/gio/tests/schema-tests/choice-shadowed-alias.gschema.xml`
- **Purpose:** Negative fixture for alias value colliding with real choice nick.
- **Key symbols/config:** alias `before->after` where `before` already a choice.
- **Dependencies/integration:** Namespace collision checks between aliases and canonical values.
- **Risks/study notes:** Prevents ambiguous input normalization.

### `sources/desktop/glib/gio/tests/schema-tests/choice-upside-down.gschema.xml`
- **Purpose:** Positive fixture showing default-before/after choices ordering flexibility (by contrast to invalid tests).
- **Key symbols/config:** choices list plus valid default `'who'`.
- **Dependencies/integration:** Parser should not depend on textual ordering of valid elements.
- **Risks/study notes:** Guards against one-pass parsers that require choices before default.

### `sources/desktop/glib/gio/tests/schema-tests/choice.gschema.xml`
- **Purpose:** Canonical positive fixture for string choices with valid default.
- **Key symbols/config:** default `'who'`, choices include `'who'`.
- **Dependencies/integration:** Baseline success case for choice constraint implementation.
- **Risks/study notes:** Reference fixture for expected behavior.

### `sources/desktop/glib/gio/tests/schema-tests/choices-wrong-type.gschema.xml`
- **Purpose:** Negative fixture for using choices on tuple type `(is)`.
- **Key symbols/config:** key type `(is)`, empty choices, tuple default `(1,"a")`.
- **Dependencies/integration:** Type gate for choices on compound/non-string types.
- **Risks/study notes:** Ensures structural types cannot silently accept choice metadata.

### `sources/desktop/glib/gio/tests/schema-tests/default-in-aliases.gschema.xml`
- **Purpose:** Likely positive fixture: default uses alias token instead of canonical choice.
- **Key symbols/config:** choices `before/after`, aliases `pre/post`, default `'pre'`.
- **Dependencies/integration:** Default normalization through alias resolution.
- **Risks/study notes:** Clarifies whether defaults may be alias forms; this file documents intended policy.

### `sources/desktop/glib/gio/tests/schema-tests/default-not-in-choices.gschema.xml`
- **Purpose:** Negative fixture: string default outside `choices`.
- **Key symbols/config:** choices `first/last`; default `"next-to-last"`.
- **Dependencies/integration:** Choice membership validation.
- **Risks/study notes:** Complements array variant by testing scalar path.

### `sources/desktop/glib/gio/tests/schema-tests/default-out-of-range.gschema.xml`
- **Purpose:** Negative fixture for integer default violating declared range.
- **Key symbols/config:** range `0..100`, default `-1`.
- **Dependencies/integration:** Range checking at compile time.
- **Risks/study notes:** Catches off-by-one/bounds-sign issues.

### `sources/desktop/glib/gio/tests/schema-tests/description-xmllang.gschema.xml`
- **Purpose:** Positive i18n metadata fixture using `xml:lang` on repeated `<description>`.
- **Key symbols/config:** base description plus localized variants (`an`, `ar`, `as`, `ast`).
- **Dependencies/integration:** XML language attribute handling and translation extraction pipeline.
- **Risks/study notes:** Confirms multilingual metadata can coexist with default entry.

### `sources/desktop/glib/gio/tests/schema-tests/empty-key.gschema.xml`
- **Purpose:** Negative fixture for missing key name.
- **Key symbols/config:** `name=""` on key.
- **Dependencies/integration:** Mandatory attribute/identifier validation.
- **Risks/study notes:** Ensures empty identifiers aren’t normalized into invalid runtime keys.

### `sources/desktop/glib/gio/tests/schema-tests/enum-with-aliases.gschema.xml`
- **Purpose:** Positive fixture for enum key with aliases.
- **Key symbols/config:** enum `org.gtk.test.MyEnum` nicks; key uses enum; alias `sausages->bangers`; default `'spam'`.
- **Dependencies/integration:** Enum nick table + alias mapping for enum-backed keys.
- **Risks/study notes:** Baseline valid alias-on-enum scenario.

### `sources/desktop/glib/gio/tests/schema-tests/enum-with-bad-default.gschema.xml`
- **Purpose:** Negative fixture for enum default not in enum nicks.
- **Key symbols/config:** default `'nie'` invalid for `MyEnum`.
- **Dependencies/integration:** Enum default membership checks.
- **Risks/study notes:** Prevents invalid enum defaults from compiling.

### `sources/desktop/glib/gio/tests/schema-tests/enum-with-chained-alias.gschema.xml`
- **Purpose:** Negative/edge fixture for alias chaining.
- **Key symbols/config:** `sausages->bangers`, `wurst->sausages`.
- **Dependencies/integration:** Alias resolution policy (likely disallow alias-to-alias).
- **Risks/study notes:** Important for cycle/indirection complexity control.

### `sources/desktop/glib/gio/tests/schema-tests/enum-with-choice.gschema.xml`
- **Purpose:** Negative fixture combining enum key with `<choices/>`.
- **Key symbols/config:** key has `enum=...` plus `choices`.
- **Dependencies/integration:** Mutual exclusivity between enum constraints and choices.
- **Risks/study notes:** Confirms schema model avoids overlapping constraint mechanisms.

### `sources/desktop/glib/gio/tests/schema-tests/enum-with-invalid-alias.gschema.xml`
- **Purpose:** Negative fixture for alias target typo in enum context.
- **Key symbols/config:** alias `sausages->banger` (missing `s`).
- **Dependencies/integration:** Alias target must resolve to enum nick.
- **Risks/study notes:** Validates strict referential integrity for aliases.

### `sources/desktop/glib/gio/tests/schema-tests/enum-with-invalid-value.gschema.xml`
- **Purpose:** Negative fixture for non-integer enum value literal.
- **Key symbols/config:** enum value `' * '` for nick `nospam`.
- **Dependencies/integration:** Numeric parse/validation for enum `value`.
- **Risks/study notes:** Guards parser robustness against malformed numeric fields.

### `sources/desktop/glib/gio/tests/schema-tests/enum-with-repeated-alias.gschema.xml`
- **Purpose:** Negative fixture for duplicate alias name.
- **Key symbols/config:** two `alias value='sausages'` with different targets.
- **Dependencies/integration:** Alias uniqueness enforcement.
- **Risks/study notes:** Prevents non-deterministic alias decoding.

### `sources/desktop/glib/gio/tests/schema-tests/enum-with-repeated-nick.gschema.xml`
- **Purpose:** Negative fixture for duplicate enum nick.
- **Key symbols/config:** `nick='spam'` appears twice.
- **Dependencies/integration:** Enum nick uniqueness check.
- **Risks/study notes:** Essential for stable string->integer mapping.

### `sources/desktop/glib/gio/tests/schema-tests/enum-with-repeated-value.gschema.xml`
- **Purpose:** Negative fixture for duplicate enum numeric value.
- **Key symbols/config:** value `1` used by `spam` and `mash`.
- **Dependencies/integration:** Enum integer uniqueness validation.
- **Risks/study notes:** Prevents many-to-one mapping ambiguity in reverse lookup.

### `sources/desktop/glib/gio/tests/schema-tests/enum-with-shadow-alias.gschema.xml`
- **Purpose:** Negative fixture where alias value shadows existing enum nick.
- **Key symbols/config:** alias `mash->bangers`; `mash` already canonical nick.
- **Dependencies/integration:** Collision detection between aliases and nicks.
- **Risks/study notes:** Avoids overriding canonical identifiers.

### `sources/desktop/glib/gio/tests/schema-tests/enum.gschema.xml`
- **Purpose:** Canonical positive enum schema fixture.
- **Key symbols/config:** enum values 0..5; key default `'spam'`.
- **Dependencies/integration:** Baseline enum parsing and default resolution.
- **Risks/study notes:** Control case for enum-related negative fixtures.

### `sources/desktop/glib/gio/tests/schema-tests/extend-and-shadow-indirect.gschema.xml`
- **Purpose:** Negative fixture for key shadowing through indirect inheritance.
- **Key symbols/config:** `c extends b extends a`; `c` redefines `foo` key without default.
- **Dependencies/integration:** Inheritance graph + key override/shadow rules.
- **Risks/study notes:** Tests transitive conflict handling, not just direct parent checks.

### `sources/desktop/glib/gio/tests/schema-tests/extend-and-shadow.gschema.xml`
- **Purpose:** Negative fixture for direct key shadowing in inherited schema.
- **Key symbols/config:** `c extends a`; reintroduces `foo`.
- **Dependencies/integration:** Duplicate key detection across inheritance.
- **Risks/study notes:** Ensures inherited keys cannot be silently replaced by `<key>`.

### `sources/desktop/glib/gio/tests/schema-tests/extend-missing.gschema.xml`
- **Purpose:** Negative fixture for extending unknown schema.
- **Key symbols/config:** `schema a extends='x'` where `x` absent.
- **Dependencies/integration:** Schema ID resolution in extends graph.
- **Risks/study notes:** Detects broken references early.

### `sources/desktop/glib/gio/tests/schema-tests/extend-nonlist.gschema.xml`
- **Purpose:** Negative fixture for list/non-list inheritance mismatch.
- **Key symbols/config:** `b` has `list-of='x'` and `extends='a'` where `a` is non-list.
- **Dependencies/integration:** Type-class compatibility of parent/child schemas.
- **Risks/study notes:** Prevents category errors in schema hierarchy.

### `sources/desktop/glib/gio/tests/schema-tests/extend-self.gschema.xml`
- **Purpose:** Negative fixture for self-referential inheritance.
- **Key symbols/config:** `a extends='a'`.
- **Dependencies/integration:** Cycle detection in extends graph.
- **Risks/study notes:** Minimal recursion guard test.

### `sources/desktop/glib/gio/tests/schema-tests/extend-wrong-list-indirect.gschema.xml`
- **Purpose:** Negative fixture for transitive list-of incompatibility.
- **Key symbols/config:** `ly extends lx2` but changes list-of from `x` lineage to `y`.
- **Dependencies/integration:** Inherited list type consistency across multi-level extends.
- **Risks/study notes:** Harder graph case than direct mismatch.

### `sources/desktop/glib/gio/tests/schema-tests/extend-wrong-list.gschema.xml`
- **Purpose:** Negative fixture for direct list-of mismatch during extension.
- **Key symbols/config:** `ly extends lx` but `list-of='y'` vs parent `x`.
- **Dependencies/integration:** Immediate parent-child list-of compatibility check.
- **Risks/study notes:** Baseline case for indirect variant.

### `sources/desktop/glib/gio/tests/schema-tests/extending.gschema.xml`
- **Purpose:** Positive matrix fixture for valid inheritance and list-of covariance-like relationships.
- **Key symbols/config:** chain `a<-b<-c`; list schemas `la/lb/lc`; mixed extending list schemas with refined `list-of`.
- **Dependencies/integration:** Complex resolver for extends + list-of compatibility.
- **Risks/study notes:** Central coverage for legal hierarchy combinations.

### `sources/desktop/glib/gio/tests/schema-tests/flags-aliased-default.gschema.xml`
- **Purpose:** Positive fixture for flags key using alias in default list.
- **Key symbols/config:** flags values are bitmasks, alias `speaking->talking`, default `['speaking']`.
- **Dependencies/integration:** Flags nick parsing + alias normalization + default list semantics.
- **Risks/study notes:** Mirrors enum alias/default behavior for flags domain.

### `sources/desktop/glib/gio/tests/schema-tests/flags-bad-default.gschema.xml`
- **Purpose:** Negative fixture for unknown flags nick in default.
- **Key symbols/config:** default `['speaking']` without alias declaration.
- **Dependencies/integration:** Default token validation against flags nicks/aliases.
- **Risks/study notes:** Confirms strict whitelisting of symbolic names.

### `sources/desktop/glib/gio/tests/schema-tests/flags-more-than-one-bit.gschema.xml`
- **Purpose:** Negative fixture for invalid flag value not single-bit (except zero).
- **Key symbols/config:** `walking` has value `24` (multiple bits set).
- **Dependencies/integration:** Flags definition integrity checks.
- **Risks/study notes:** Prevents overlapping symbolic flags that break set algebra.

### `sources/desktop/glib/gio/tests/schema-tests/flags-with-enum-attr.gschema.xml`
- **Purpose:** Negative fixture for wrong attribute usage (`enum` pointing to flags type).
- **Key symbols/config:** key uses `enum='flags'` while `flags` defined as `<flags>`.
- **Dependencies/integration:** Cross-kind identifier/type matching.
- **Risks/study notes:** Ensures schema metadata kind correctness.

### `sources/desktop/glib/gio/tests/schema-tests/flags-with-enum-tag.gschema.xml`
- **Purpose:** Negative fixture for inverse mismatch (`flags` attr pointing to enum definition).
- **Key symbols/config:** `<enum id='flags'>` then key `flags='flags'`.
- **Dependencies/integration:** Same cross-kind validation path as previous file.
- **Risks/study notes:** Complements attribute/tag mismatch coverage in both directions.

### `sources/desktop/glib/gio/tests/schema-tests/from-docs.gschema.xml`
- **Purpose:** Positive “reference-style” fixture mirroring documentation examples.
- **Key symbols/config:** includes range key, choices+aliases key, and enum key.
- **Dependencies/integration:** End-to-end sanity for common documented features together.
- **Risks/study notes:** Useful smoke test that docs examples remain valid as parser evolves.

### `sources/desktop/glib/gio/tests/schema-tests/incomplete-list.gschema.xml`
- **Purpose:** Negative fixture for malformed array default syntax.
- **Key symbols/config:** key type `ai`, default `[1,2,3` missing closing bracket.
- **Dependencies/integration:** GVariant text parser error reporting.
- **Risks/study notes:** Guards against partial parse acceptance.

### `sources/desktop/glib/gio/tests/schema-tests/inherit-gettext-domain.gschema.xml`
- **Purpose:** Positive fixture for gettext-domain inheritance and localized default metadata.
- **Key symbols/config:** `schemalist gettext-domain="foo"` and default with `l10n="messages"` + `context`.
- **Dependencies/integration:** Localization metadata propagation from schemalist to keys.
- **Risks/study notes:** Ensures translation context wiring works without per-schema domain repetition.

### `sources/desktop/glib/gio/tests/schema-tests/invalid-path.gschema.xml`
- **Purpose:** Negative fixture for invalid schema `path` formatting.
- **Key symbols/config:** path `/app/myapp` lacks trailing slash.
- **Dependencies/integration:** Path normalization/validation in schema compiler.
- **Risks/study notes:** Prevents runtime key namespace misaddressing.

### `sources/desktop/glib/gio/tests/schema-tests/key-in-list-indirect.gschema.xml`
- **Purpose:** Negative fixture: key declaration appears in schema that is (indirectly) list-of schema.
- **Key symbols/config:** `z extends x`, where `x list-of y`; `z` defines key `foo`.
- **Dependencies/integration:** Rule that list schemas (and descendants) cannot define keys.
- **Risks/study notes:** Confirms restriction propagates through inheritance.

### `sources/desktop/glib/gio/tests/schema-tests/key-in-list.gschema.xml`
- **Purpose:** Negative fixture: key directly declared inside `list-of` schema.
- **Key symbols/config:** `x list-of y` contains key `foo`.
- **Dependencies/integration:** Structural validation for list schemas.
- **Risks/study notes:** Basic prohibition case for previous indirect variant.

### `sources/desktop/glib/gio/tests/schema-tests/list-of-missing.gschema.xml`
- **Purpose:** Negative fixture for unresolved `list-of` target schema.
- **Key symbols/config:** `schema a list-of='x'` where `x` missing.
- **Dependencies/integration:** ID resolution for list base schemas.
- **Risks/study notes:** Catches dangling type references.

### `sources/desktop/glib/gio/tests/schema-tests/missing-quotes.gschema.xml`
- **Purpose:** Negative fixture for malformed string default literal.
- **Key symbols/config:** type `s`, default `foo` without quotes.
- **Dependencies/integration:** GVariant literal parser for strings.
- **Risks/study notes:** Distinguishes XML text from valid variant syntax.

### `sources/desktop/glib/gio/tests/schema-tests/no-default.gschema.xml`
- **Purpose:** Negative fixture for key missing required default.
- **Key symbols/config:** string key `test` without `<default>`.
- **Dependencies/integration:** Mandatory-default enforcement.
- **Risks/study notes:** Prevents undefined runtime values in schema.

### `sources/desktop/glib/gio/tests/schema-tests/overflow.gschema.xml`
- **Purpose:** Negative fixture for numeric overflow in default.
- **Key symbols/config:** type `y` (byte), default `512`.
- **Dependencies/integration:** Integer bounds checking by type.
- **Risks/study notes:** Verifies strict range of primitive numeric types.

### `sources/desktop/glib/gio/tests/schema-tests/override-missing.gschema.xml`
- **Purpose:** Negative fixture for override of nonexistent key.
- **Key symbols/config:** `sub extends base`; override name `bar` while base key is `foo`.
- **Dependencies/integration:** Override target lookup in inheritance.
- **Risks/study notes:** Ensures typos in override names are hard failures.

### `sources/desktop/glib/gio/tests/schema-tests/override-range-error.gschema.xml`
- **Purpose:** Negative fixture for override violating key range constraint.
- **Key symbols/config:** base key `ranged` range `0..22`; override `77`.
- **Dependencies/integration:** Override values must pass inherited validators.
- **Risks/study notes:** Confirms override does not bypass constraints.

### `sources/desktop/glib/gio/tests/schema-tests/override-then-key.gschema.xml`
- **Purpose:** Negative/edge fixture mixing override then later key shadow in deeper child.
- **Key symbols/config:** `sub` overrides `foo`; `sub2 extends sub` redeclares `foo`.
- **Dependencies/integration:** Interaction between override records and key shadowing rules.
- **Risks/study notes:** Good regression target for inheritance state machine bugs.

### `sources/desktop/glib/gio/tests/schema-tests/override-twice.gschema.xml`
- **Purpose:** Negative fixture for duplicate override entries of same key.
- **Key symbols/config:** two identical `<override name='foo'>`.
- **Dependencies/integration:** Uniqueness policy for overrides per schema/key.
- **Risks/study notes:** Prevents hidden precedence rules.

### `sources/desktop/glib/gio/tests/schema-tests/override-type-error.gschema.xml`
- **Purpose:** Negative fixture for override type mismatch.
- **Key symbols/config:** base key type `i`; override value `37.5` (float).
- **Dependencies/integration:** Override literal type-checking against original key type.
- **Risks/study notes:** Ensures no implicit numeric coercion.

### `sources/desktop/glib/gio/tests/schema-tests/override.gschema.xml`
- **Purpose:** Positive fixture for legal overrides across multiple constrained key kinds.
- **Key symbols/config:** base has plain string, ranged int, choices string; `sub2` overrides all with valid values; `sub3` overrides inherited override.
- **Dependencies/integration:** Full override resolution pipeline across inheritance layers.
- **Risks/study notes:** Core “happy path” counterpart to override error fixtures.

### `sources/desktop/glib/gio/tests/schema-tests/range-badtype.gschema.xml`
- **Purpose:** Negative fixture for applying numeric range to string-typed key.
- **Key symbols/config:** type `s` with `range min/max`.
- **Dependencies/integration:** Range applicability/type guard.
- **Risks/study notes:** Prevents semantically invalid constraints.

### `sources/desktop/glib/gio/tests/schema-tests/range-default-high.gschema.xml`
- **Purpose:** Negative fixture: default above declared range (`default` before `range`).
- **Key symbols/config:** default `28`, range `22..27`.
- **Dependencies/integration:** Range/default validation independent of element order.
- **Risks/study notes:** Pairs with `range-high-default` for order-insensitive checking.

### `sources/desktop/glib/gio/tests/schema-tests/range-default-low.gschema.xml`
- **Purpose:** Negative fixture: default below declared range (`default` before `range`).
- **Key symbols/config:** default `21`, range `22..27`.
- **Dependencies/integration:** Lower-bound enforcement with alternate element order.
- **Risks/study notes:** Complements low-bound case where range appears first.

### `sources/desktop/glib/gio/tests/schema-tests/range-high-default.gschema.xml`
- **Purpose:** Negative fixture: default above range (`range` before `default`).
- **Key symbols/config:** range `22..27`, default `28`.
- **Dependencies/integration:** Upper-bound check in canonical order.
- **Risks/study notes:** Guards against one-pass parser ordering assumptions.

### `sources/desktop/glib/gio/tests/schema-tests/range-low-default.gschema.xml`
- **Purpose:** Negative fixture: default below range (`range` before `default`).
- **Key symbols/config:** range `22..27`, default `21`.
- **Dependencies/integration:** Lower-bound check canonical order.
- **Risks/study notes:** Completes range-order matrix.

### `sources/desktop/glib/gio/tests/schema-tests/range-missing-max.gschema.xml`
- **Purpose:** Edge/negative fixture for one-sided range with only `min`.
- **Key symbols/config:** `range min="100"` and default `200`.
- **Dependencies/integration:** Validation of optional range endpoints.
- **Risks/study notes:** Clarifies whether open-ended ranges are legal in this schema dialect.

### `sources/desktop/glib/gio/tests/schema-tests/range-missing-min.gschema.xml`
- **Purpose:** Edge/negative fixture for one-sided range with only `max`.
- **Key symbols/config:** `range max="100"` and default `2`.
- **Dependencies/integration:** Same endpoint-optional logic as previous file.
- **Risks/study notes:** Helps pin parser policy on asymmetric ranges.

### `sources/desktop/glib/gio/tests/schema-tests/range-parse-error.gschema.xml`
- **Purpose:** Negative fixture for non-integer bound on integer key.
- **Key symbols/config:** `min='22.5'` for type `i`.
- **Dependencies/integration:** Numeric parsing/type consistency for range bounds.
- **Risks/study notes:** Ensures bound literals respect key numeric type.

### `sources/desktop/glib/gio/tests/schema-tests/range-type-test.gschema.xml`
- **Purpose:** Broad compatibility fixture testing min-only and max-only ranges across numeric scalar types.
- **Key symbols/config:** keys for `y,n,q,i,u,x,t,d`; each has `-min` and `-max` variants with `0` default.
- **Dependencies/integration:** Type-specific range parser/validator coverage matrix.
- **Risks/study notes:** High-value regression set for signed/unsigned/float handling.

### `sources/desktop/glib/gio/tests/schema-tests/range-wrong-type.gschema.xml`
- **Purpose:** Negative fixture for lexical range on string key.
- **Key symbols/config:** type `s`, range `"a"`..`"z"`, default `"a"`.
- **Dependencies/integration:** Rejecting non-numeric range semantics.
- **Risks/study notes:** Prevents accidental support for unsupported lexicographic ranges.

### `sources/desktop/glib/gio/tests/schema-tests/range.gschema.xml`
- **Purpose:** Canonical positive range fixture.
- **Key symbols/config:** int key with range `22..27`, default `25`.
- **Dependencies/integration:** Baseline success path for range constraints.
- **Risks/study notes:** Control case paired with many range-failure fixtures.

### `sources/desktop/glib/gio/tests/schema-tests/summary-xmllang-and-attrs.gschema.xml`
- **Purpose:** Likely negative/compat fixture for localization attribute naming on `<summary>`.
- **Key symbols/config:** localized summaries use `lang=` (not `xml:lang`), plus base summary and description.
- **Dependencies/integration:** XML attribute validation for translatable metadata.
- **Risks/study notes:** Contrasts with `summary-xmllang.gschema.xml` to define accepted attribute form.

### `sources/desktop/glib/gio/tests/schema-tests/summary-xmllang.gschema.xml`
- **Purpose:** Positive i18n fixture for summary translations.
- **Key symbols/config:** `summary xml:lang=...` variants and base description.
- **Dependencies/integration:** Localization metadata parsing for summary nodes.
- **Risks/study notes:** Reference valid form for multilingual summary tags.

### `sources/desktop/glib/gio/tests/schema-tests/wrong-category.gschema.xml`
- **Purpose:** Negative fixture for invalid localization category.
- **Key symbols/config:** `<default l10n="not-a-category">'foo'</default>`.
- **Dependencies/integration:** Validation of allowed `l10n` category values.
- **Risks/study notes:** Protects gettext integration from unsupported category labels.

