# Research: sources/security/openssl/external/perl/Text-Template-1.56/t/template-encoding.t

Source group: `group-027015-07534ca395f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `t/author-pod-syntax.t`
- **Purpose:** Author-only quality gate for POD syntax across distribution files.
- **Important symbols/config:** `AUTHOR_TESTING` env gate; `all_pod_files_ok()`.
- **Dependencies:** `Test::More`, `Test::Pod >= 1.41`.
- **Integration role:** Not runtime-facing; used in maintainer CI/release workflows.
- **Risks/study notes:** Skipped by default for users/packagers; failures usually indicate documentation syntax regressions, not engine bugs.

## `t/author-signature.t`
- **Purpose:** Author-only signature verification test.
- **Important symbols/config:** `AUTHOR_TESTING` gate; `Test::Signature::signature_ok()`.
- **Dependencies:** `Test::More`, optional `Test::Signature`.
- **Integration role:** Release integrity check for signed distributions.
- **Risks/study notes:** Optional dependency means silent skip in most environments; useful when auditing supply-chain/release process.

## `t/basic.t`
- **Purpose:** Core behavior regression suite for template creation/fill and parser escaping.
- **Important symbols/config:** `Text::Template->new` with `TYPE`=`FILE|FILEHANDLE|ARRAY|STRING`; `fill_in`, `fill_this_in`; package-scoped variable resolution (`PACKAGE => 'X'/'Y'`); `_scrubpkg`; `FILENAME` error attribution.
- **Dependencies:** `Test::More`, `File::Temp`, `Text::Template`.
- **Integration role:** Canonical baseline for rendering semantics and repeated `fill_in` correctness.
- **Risks/study notes:** Heavy backslash/brace escaping matrix is easy to regress; also checks internal package cleanup and error line reporting behavior.

## `t/broken.t`
- **Purpose:** Verifies `BROKEN` error-handling hook behavior.
- **Important symbols/config:** `BROKEN` passed via constructor or `fill_in`; callback args (`lineno`, `error`, `text`); handling `undef` return from callback.
- **Dependencies:** `Test::More`, `Text::Template`.
- **Integration role:** Defines extension contract for graceful handling of code-fragment failures.
- **Risks/study notes:** Callback shape/arg names are compatibility-sensitive for downstream custom handlers.

## `t/delimiters.t`
- **Purpose:** Tests custom tag delimiters and escaping semantics under custom delimiters.
- **Important symbols/config:** `DELIMITERS => ['<<','>>']`, `['[',']']`, `['{','}']`; constructor-time vs fill-time delimiter selection.
- **Dependencies:** `Test::More`, `Text::Template`.
- **Integration role:** Protects alternate syntax support used by apps avoiding `{...}` collisions.
- **Risks/study notes:** Delimiter regex metacharacters and backslash handling are subtle; behavior differs from `basic.t` expectations when delimiter logic changes.

## `t/error.t`
- **Purpose:** Input validation and error-surface tests.
- **Important symbols/config:** `new()` usage errors (missing `SOURCE`/`TYPE`), invalid `TYPE`, non-existent file path via `$Text::Template::ERROR`.
- **Dependencies:** `Test::More`, `Text::Template`.
- **Integration role:** Defines expected diagnostics for misuse and missing files.
- **Risks/study notes:** Tests assert specific message prefixes; wording changes can break tests even if behavior is fine.

## `t/exported.t`
- **Purpose:** Validates exported helpers and package/default scope behavior.
- **Important symbols/config:** `import('fill_in_file','fill_in_string')`; `DELIMITERS => ['[%','%]']`; `HASH` value as scalar-ref.
- **Dependencies:** `Test::More`, `File::Temp`, `Text::Template`.
- **Integration role:** Confirms procedural API parity with OO API.
- **Risks/study notes:** Includes regressions around package inference and helper behavior in alternate package (`Q2`).

## `t/hash.t`
- **Purpose:** Tests `HASH` variable injection semantics and precedence.
- **Important symbols/config:** `fill_in(HASH => ...)`, with/without `PACKAGE`; array-of-hashes merge order; `undef` hash values under warnings.
- **Dependencies:** `Test::More`, `Text::Template`.
- **Integration role:** Defines how caller-supplied variables enter template execution context.
- **Risks/study notes:** Package clobbering behavior is intentional in tests; multi-hash precedence and undef handling are common bug sources.

## `t/inline-comment.t`
- **Purpose:** Verifies inline `#comment` inside expression block does not break evaluation.
- **Important symbols/config:** Template `Hello {$name#comment}` with `HASH => { name => 'Bob' }`.
- **Dependencies:** `Test::More`, `Text::Template`.
- **Integration role:** Parser edge-case guard.
- **Risks/study notes:** Small test but protects lexer/tokenizer correctness around in-fragment comments.

## `t/nested-tags.t`
- **Purpose:** Regression test for nested-looking delimiters (Dist::Milla breakage in v1.46).
- **Important symbols/config:** `DELIMITERS => ['{{','}}']`; source ` {{ '{{$NEXT}}' }} ` expected literal preservation.
- **Dependencies:** `Text::Template`, `Test::More >= 0.94`.
- **Integration role:** Ensures delimiter scanning does not over-consume tag-like text in string literals.
- **Risks/study notes:** Important for template systems that use mustache-like delimiters.

## `t/ofh.t`
- **Purpose:** Tests `OUTPUT` filehandle mode.
- **Important symbols/config:** `fill_in(OUTPUT => $ofh)` should return truthy `"1"` and write rendered output to filehandle.
- **Dependencies:** `Test::More`, `File::Temp`, `Text::Template`.
- **Integration role:** Confirms streaming/write mode contract versus string-return mode.
- **Risks/study notes:** Return value semantics (`"1"` vs rendered text) can surprise integrators.

## `t/out.t`
- **Purpose:** Compares normal fragment return values vs explicit `$OUT` accumulation.
- **Important symbols/config:** `$OUT` usage inside template code blocks.
- **Dependencies:** `Test::More`, `Text::Template`.
- **Integration role:** Defines equivalence between two rendering styles.
- **Risks/study notes:** Mentions separate safe-compartment path tested elsewhere (`safe.t`/`safe3.t`).

## `t/prepend.t`
- **Purpose:** Tests global/class/instance/per-fill precedence for `PREPEND`.
- **Important symbols/config:** `always_prepend`, constructor `PREPEND`, `fill_in(PREPEND => ...)`; subclass behavior via `@ISA`.
- **Dependencies:** `Test::More`, `Text::Template`.
- **Integration role:** Establishes initialization code layering across inheritance and call sites.
- **Risks/study notes:** Precedence order is core contract and easy to break during refactors.

## `t/preprocess.t`
- **Purpose:** Validates `Text::Template::Preprocess` hook behavior.
- **Important symbols/config:** object-level `preprocessor($sub)` vs per-call `PREPROCESSOR => $sub`; `TYPE`=`STRING|FILEHANDLE`; transliteration preprocessors (`tr/x/y/`, `tr/x/z/`).
- **Dependencies:** `Test::More`, `File::Temp`, `Text::Template::Preprocess`.
- **Integration role:** Tests text transformation pipeline before template evaluation.
- **Risks/study notes:** Confirms precedence/interaction between object and per-fill preprocessors.

## `t/rt29928.t`
- **Purpose:** Regression test for RT #29928 in preprocess+compiled flow.
- **Important symbols/config:** `compile` followed by `fill_in(PREPROCESSOR => \&tester)`.
- **Dependencies:** `Test::More`, `Text::Template::Preprocess`.
- **Integration role:** Guards against compile-time state issues when preprocessors are supplied at fill time.
- **Risks/study notes:** Small but targeted; likely catches lifecycle ordering bugs.

## `t/safe.t`
- **Purpose:** Broad tests for `SAFE` compartment execution and error behavior.
- **Important symbols/config:** `fill_in(SAFE => Safe->new)`; operation mask failure (`kill trapped by operation mask`); `BROKEN` in safe mode; `$OUT`/state checks.
- **Dependencies:** `Safe` (optional), `Test::More`, `Text::Template`.
- **Integration role:** Defines security-oriented execution mode semantics versus normal mode.
- **Risks/study notes:** OS/version-specific differences normalized in test; error string normalization indicates fragile compatibility surface.

## `t/safe2.t`
- **Purpose:** Safe-mode tests for package aliasing and hash injection leakage boundaries.
- **Important symbols/config:** `PACKAGE` with/without `SAFE`; safe-root variable initialization via `reval`; `TODO` blocks for Devel::Cover interaction.
- **Dependencies:** `Safe` (optional), `Test::More`, `Text::Template`.
- **Integration role:** Clarifies namespace behavior when combining `SAFE`, `PACKAGE`, and `HASH`.
- **Risks/study notes:** Some expectations are marked flaky under coverage tooling; indicates instrumentation-sensitive behavior.

## `t/safe3.t`
- **Purpose:** Safe-mode regression tests focused on `$OUT` persistence bug.
- **Important symbols/config:** compares standard vs `$OUT` templates under shared `Safe` compartment; repeated `fill_in` loop to detect stale `$OUT`.
- **Dependencies:** `Safe` (optional), `Test::More`, `Text::Template`.
- **Integration role:** Ensures fragment output state resets correctly between fills in safe execution.
- **Risks/study notes:** Critical for long-lived template objects with safe compartments.

## `t/strict.t`
- **Purpose:** Tests `STRICT` option interactions with `PREPEND` and hash variables.
- **Important symbols/config:** `fill_in(STRICT => 1)` expecting strict-vars error; non-strict fallback; `PREPEND` overriding hash-provided values.
- **Dependencies:** `Test::More`, `Text::Template`.
- **Integration role:** Defines strictness behavior and precedence under stricter compilation.
- **Risks/study notes:** Confirms that `PREPEND` can satisfy strict variable requirements and still dominates value resolution.

## `t/taint.t`
- **Purpose:** Taint-mode security tests (`-T`) across source types and untaint controls.
- **Important symbols/config:** helper `taint`, `should_fail/should_work`; `UNTAINT => 1`; internal `_is_clean` and `_unconditionally_untaint`; Windows TEMP/TMP untaint workaround.
- **Dependencies:** `Test::More`, `File::Temp`, `Text::Template`, Perl taint mode.
- **Integration role:** Hardens file/string/array ingestion paths against tainted input misuse.
- **Risks/study notes:** Platform-specific behavior (MSWin32); private/internal helper usage implies tests lock down internals as part of security posture.

## `t/template-encoding.t`
- **Purpose:** Verifies encoded template file decoding via `ENCODING`.
- **Important symbols/config:** `ENCODING => 'UTF-8'` and `'iso-8859-1'`; Unicode literals; `Encode::encode`.
- **Dependencies:** `Test::More`, `Test::More::UTF8` (optional), `Encode`, `File::Temp`, `Text::Template`.
- **Integration role:** Confirms correct decoding before template evaluation for non-ASCII templates.
- **Risks/study notes:** Optional UTF8 test dependency may skip coverage in minimal environments.

## `t/warnings.t`
- **Purpose:** Ensures warning-clean behavior in specific templates and package/hash setup regression.
- **Important symbols/config:** multiline template with conditional and unused variable path; repeated `fill_in` with `hash => { include => sub { ... } }`; `done_testing`.
- **Dependencies:** `Text::Template`, `Test::More >= 0.94`, `Test::Warnings` (optional).
- **Integration role:** Guards against spurious warnings and a known issue (`github issue #10` reference).
- **Risks/study notes:** Warning-sensitive tests can be brittle across Perl versions and warning category changes.

