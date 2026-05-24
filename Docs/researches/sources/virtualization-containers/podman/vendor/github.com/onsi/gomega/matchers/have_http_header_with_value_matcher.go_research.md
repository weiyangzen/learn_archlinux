# Research: sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/have_http_header_with_value_matcher.go

Source group: `group-035406-31b9ac23c0b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/and.go`
- **Purpose/role:** Logical `AND` composition over multiple `types.GomegaMatcher`s with short-circuit on first failure/error.
- **Key symbols/deps:** `AndMatcher.Matchers`, stateful `firstFailedMatcher`; uses `types.MatchMayChangeInTheFuture` and `format.Message`.
- **Risks:** `FailureMessage` assumes `Match()` ran and set `firstFailedMatcher`; concurrent reuse is unsafe due to mutable matcher state.
- **Study notes:** `MatchMayChangeInTheFuture` is intentionally asymmetric: if all pass, any child can flip result; if one failed, only that failed matcher matters.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/assignable_to_type_of_matcher.go`
- **Purpose/role:** Checks whether `actual`’s dynamic type is assignable to `Expected`’s dynamic type.
- **Key symbols/deps:** `AssignableToTypeOfMatcher.Expected`; `reflect.TypeOf(...).AssignableTo(...)`; `format.Message`.
- **Risks:** Rejects `nil` expected and `nil`/`nil` comparisons with explicit errors; behavior is type-assignability, not value equivalence.
- **Study notes:** Good matcher for interface satisfaction and assignment compatibility tests.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/attributes_slice.go`
- **Purpose/role:** Sort helper for XML attributes by local name.
- **Key symbols/deps:** `type attributesSlice []xml.Attr` implementing `Len/Less/Swap`; depends on `encoding/xml`, `strings.Compare`.
- **Risks:** Sort key ignores namespace/prefix; attributes with same `Local` but different spaces are treated equal in order key.
- **Study notes:** Used by XML matcher to normalize attribute order before deep equality.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/be_a_directory.go`
- **Purpose/role:** Filesystem matcher asserting a path exists and is a directory.
- **Key symbols/deps:** `BeADirectoryMatcher.Match`, custom `notADirectoryError`, `os.Stat`.
- **Risks:** String-only input; stores last error in matcher state (`err`) so reuse/concurrency can bleed state.
- **Study notes:** Failure message includes OS/stat context to distinguish missing file vs wrong mode.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/be_a_regular_file.go`
- **Purpose/role:** Asserts a path exists and is a regular file.
- **Key symbols/deps:** `BeARegularFileMatcher`, `notARegularFileError`, `os.Stat`.
- **Risks:** Same mutable error-state pattern as directory matcher; symlinks/non-regular modes fail.
- **Study notes:** Complementary to `BeADirectory`; explicit wrong-type diagnostics improve test triage.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/be_a_slice_matcher.go`
- **Purpose/role:** Type-kind matcher for slices.
- **Key symbols/deps:** `reflect.TypeOf(actual).Kind() == reflect.Slice`.
- **Risks:** Rejects `nil` with error; only checks kind, not element type.
- **Study notes:** Simple guard matcher often used before deeper slice assertions.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/be_an_array_matcher.go`
- **Purpose/role:** Type-kind matcher for arrays.
- **Key symbols/deps:** `reflect.Array` kind check.
- **Risks:** Nil input errors; fixed-size arrays only (not slices).
- **Study notes:** Pair with slice matcher to separate Go array vs slice semantics.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/be_an_existing_file.go`
- **Purpose/role:** Existence check via `os.Stat`.
- **Key symbols/deps:** `BeAnExistingFileMatcher.Match`; handles `os.IsNotExist` as non-match, other stat errors as matcher errors.
- **Risks:** String-path only; permission/IO errors bubble as hard errors.
- **Study notes:** Useful as a precondition matcher before file-type/content checks.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/be_closed_matcher.go`
- **Purpose/role:** Non-blocking channel-closed detection.
- **Key symbols/deps:** `reflect.Select` with recv/default; rejects send-only channels; helper `isChan`.
- **Risks:** For buffered channels, closure semantics depend on immediate recv behavior (intended); consumes one value when available.
- **Study notes:** Uses select-default to avoid blocking tests.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/be_comparable_to_matcher.go`
- **Purpose/role:** Deep comparison using `go-cmp` with optional cmp options and better diffs.
- **Key symbols/deps:** `BeComparableToMatcher.Expected/Options`, `cmp.Equal`, `cmp.Diff`, `bytes.Equal` fast path.
- **Risks:** Recovers panics from `cmp` to matcher errors; nil/nil explicitly rejected.
- **Study notes:** Preferred when custom equivalence is needed (ignores, transformers, etc.) beyond `reflect.DeepEqual`.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/be_element_of_matcher.go`
- **Purpose/role:** Membership check: actual equals any element in provided set.
- **Key symbols/deps:** `flatten(...)`, loops `EqualMatcher` over candidates.
- **Risks:** Requires typed `actual` (`reflect.TypeOf(actual) != nil`); matcher errors on elements are accumulated as `lastError`.
- **Study notes:** Supports passing a single slice/iter as `Elements` via shared `flatten` helper.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/be_empty_matcher.go`
- **Purpose/role:** Emptiness matcher for strings/collections/channels and iterator types.
- **Key symbols/deps:** `miter.IsIter` fast short-circuit, shared `lengthOf`.
- **Risks:** Iterator check reads one element path for early non-empty detection (destructive for one-shot iterators).
- **Study notes:** Iter-aware extension is key difference from classic container-only emptiness checks.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/be_equivalent_to_matcher.go`
- **Purpose/role:** Deep equal after optional type conversion of actual to expected type.
- **Key symbols/deps:** `reflect.Type.ConvertibleTo`, `reflect.DeepEqual`.
- **Risks:** Nil/nil rejected; conversion can hide precision changes (e.g., numeric truncation via type conversion rules).
- **Study notes:** More permissive than `Equal`, but still strict after conversion.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/be_false_matcher.go`
- **Purpose/role:** Boolean false matcher with optional custom reason text.
- **Key symbols/deps:** `isBool`, `Reason` override for messages.
- **Risks:** Non-bool is matcher error; custom `Reason` bypasses structured actual/expected messaging.
- **Study notes:** Negated failure message formats special output when `Reason` is set.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/be_identical_to.go`
- **Purpose/role:** Identity/comparability check via `==`.
- **Key symbols/deps:** `BeIdenticalToMatcher.Expected`; panic recovery for runtime comparability errors.
- **Risks:** Incomparable types trigger recovered runtime errors and return non-match without detailed cause.
- **Study notes:** Distinct from `EqualMatcher` (`DeepEqual`) and intentionally stricter.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/be_key_of_matcher.go`
- **Purpose/role:** Checks whether actual equals one of map keys.
- **Key symbols/deps:** `BeKeyOfMatcher.Map`, iterates `MapKeys()`, uses `EqualMatcher`.
- **Risks:** Requires expected map type and typed `actual`; matching errors from `EqualMatcher` may become `lastError`.
- **Study notes:** Failure message presents values via shared `presentable(valuesOf(...))` formatting path.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/be_nil_matcher.go`
- **Purpose/role:** Nil matcher honoring typed nils.
- **Key symbols/deps:** `isNil` helper from `type_support.go`.
- **Risks:** Behavior depends on reflect-kind nilability rules; non-nil zero values are false as expected.
- **Study notes:** Central primitive used by other matchers (`ConsistOf`, etc.) for nil-aware matching.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/be_numerically_matcher.go`
- **Purpose/role:** Numeric comparator matcher with operators `== ~ > >= < <=` and optional threshold.
- **Key symbols/deps:** `Comparator`, `CompareTo` (1 or 2 args), helper conversions (`toFloat`, `toInteger`, `toUnsignedInteger`).
- **Risks:** Mixed signed/unsigned conversions can overflow/truncate semantics; float equality uses exact `==` unless `~`.
- **Study notes:** `~` means tolerance-based compare (float abs diff; integer diff bounds).

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/be_sent_matcher.go`
- **Purpose/role:** Non-blocking send assertion on channel (did send now?).
- **Key symbols/deps:** `reflect.Select` send/default, assignability check to channel elem type.
- **Risks:** `reflect.TypeOf(matcher.Arg)` nil arg can panic in `AssignableTo`; closed channel handled via panic recovery and state flag.
- **Study notes:** Implements `MatchMayChangeInTheFuture` using `channelClosed` state.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/be_temporally_matcher.go`
- **Purpose/role:** Time comparator (`== ~ > >= < <=`) matcher with optional duration threshold.
- **Key symbols/deps:** `CompareTo time.Time`, optional `Threshold` default `1ms`.
- **Risks:** Strict type assertion to `time.Time` (not pointers/aliases); threshold slice length >1 silently ignores extras.
- **Study notes:** `~` performs bounded `actual.Sub(compareTo)` comparison.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/be_true_matcher.go`
- **Purpose/role:** Boolean true matcher with optional reason override.
- **Key symbols/deps:** `isBool`, `Reason`, direct `actual.(bool)`.
- **Risks:** Custom reason bypasses standard diff-like formatting.
- **Study notes:** Symmetric partner to `BeFalseMatcher`.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/be_zero_matcher.go`
- **Purpose/role:** Checks zero value for dynamic type (or nil as zero).
- **Key symbols/deps:** `reflect.Zero(type).Interface()` + `reflect.DeepEqual`.
- **Risks:** For complex types, deep equal semantics may surprise vs domain-specific “empty”; nil returns true.
- **Study notes:** Useful generic zero check across scalars and structs.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/consist_of.go`
- **Purpose/role:** Multiset equality matcher for collections/iterators (same elements, any order, same cardinality).
- **Key symbols/deps:** `ConsistOfMatcher`, bipartite maximum matching (`support/goraph/bipartitegraph`), shared helpers `flatten`, `matchers`, `valuesOf`, `presentable`.
- **Risks:** Stateful `missingElements/extraElements`; iterator consumption can be one-shot; matching errors in neighbour fn ignored as non-neighbour (`err==nil` condition).
- **Study notes:** Core utility functions here are reused by other element-based matchers.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/contain_element_matcher.go`
- **Purpose/role:** Finds at least one matching element in array/slice/map/iter, optionally stores findings through pointer arg.
- **Key symbols/deps:** `ContainElementMatcher.Element/Result`, rich reflect-based type compatibility checks, iterator support via `miter`.
- **Risks:** Complex pointer/result typing logic is error-prone; iterators are consumed; mutable output semantics vary (scalar vs slice/map).
- **Study notes:** Supports 4 call forms: none/pointer/matcher/pointer+matcher; defaults matcher to `EqualMatcher`.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/contain_elements_matcher.go`
- **Purpose/role:** Subset/multiset containment matcher (actual must contain all expected elements, extras allowed).
- **Key symbols/deps:** Reuses `matchers(...)`, `valuesOf(...)`, bipartite graph matching.
- **Risks:** Stateful `missingElements`; iterators consumed.
- **Study notes:** Diff from `ConsistOf`: no extra-element failure.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/contain_substring_matcher.go`
- **Purpose/role:** String/stringer/[]byte substring matcher with optional `fmt.Sprintf` args.
- **Key symbols/deps:** `toString`, `strings.Contains`, `stringToMatch()`.
- **Risks:** Format string misuse can panic upstream if invalid args/types.
- **Study notes:** Message reflects final expanded substring, not raw format template.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/equal_matcher.go`
- **Purpose/role:** Deep equality matcher (`reflect.DeepEqual`) with string diff-friendly messages.
- **Key symbols/deps:** `EqualMatcher.Expected`, `bytes.Equal` fast path for `[]byte`.
- **Risks:** Nil/nil explicitly rejected to avoid false-positive uninitialized comparisons.
- **Study notes:** Baseline matcher used by many higher-level matchers as fallback.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/have_cap_matcher.go`
- **Purpose/role:** Capacity matcher for array/channel/slice.
- **Key symbols/deps:** `capOf` helper; simple integer compare.
- **Risks:** Unsupported kinds return matcher error; does not apply to maps/strings.
- **Study notes:** Message formatting is custom (not `format.Message`).

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/have_each_matcher.go`
- **Purpose/role:** Asserts every element matches predicate/matcher; rejects empty collections/iterators.
- **Key symbols/deps:** `HaveEachMatcher.Element`, `miter` iteration support, fallback `EqualMatcher`.
- **Risks:** Iterator mode short-circuits and consumes sequence; empty is treated as error/non-match (not vacuously true).
- **Study notes:** Error from submatcher aborts immediately.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/have_exact_elements.go`
- **Purpose/role:** Order-sensitive exact element matching against expected list.
- **Key symbols/deps:** `HaveExactElementsMatcher`, state fields `mismatchFailures`, `missingIndex`, `extraIndex`; uses shared `matchers` and `valuesOf`.
- **Risks:** Not supported for maps/`iter.Seq2`; stateful fields require fresh `Match()` before message generation.
- **Study notes:** Provides detailed per-index mismatch diagnostics.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/have_existing_field_matcher.go`
- **Purpose/role:** Field/method existence check on struct-like data paths.
- **Key symbols/deps:** `extractField(...)`, `missingFieldError` discrimination.
- **Risks:** Non-missing extraction failures (nil deref, wrong type) are hard errors, not simple non-match.
- **Study notes:** Designed specifically to ignore only missing-field cases.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/have_field.go`
- **Purpose/role:** Extracts nested struct fields/method results and matches extracted value.
- **Key symbols/deps:** `extractField`, `HaveFieldMatcher.expectedMatcher()`, recursive dot-path parsing, method call support with `()`.
- **Risks:** Reflection-heavy path resolution may fail on nil/non-struct and method signature constraints; calls methods (possible side effects).
- **Study notes:** `missingFieldError` type exists to let related matcher distinguish “absent” vs “invalid extraction.”

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/have_http_body_matcher.go`
- **Purpose/role:** Matches HTTP response body against string/bytes/custom matcher.
- **Key symbols/deps:** `HaveHTTPBodyMatcher.Expected`, cached `cachedResponse/cachedBody`, `gutil.ReadAll`, supports `*http.Response` and `*httptest.ResponseRecorder`.
- **Risks:** Reading closes body; cache mitigates repeated message calls but matcher reuse across different responses is stateful.
- **Study notes:** Integration point for HTTP handler tests in both net/http and httptest flows.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/have_http_header_with_value_matcher.go`
- **Purpose/role:** Asserts a specific HTTP header matches expected string or sub-matcher.
- **Key symbols/deps:** `extractHeader`, `getSubMatcher`, `EqualMatcher` fallback.
- **Risks:** `FailureMessage`/`NegatedFailureMessage` panic if used without prior successful `Match()` guards.
- **Study notes:** Normalizes transport by accepting `*http.Response` and recorder.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/have_http_status_matcher.go`
- **Purpose/role:** Matches HTTP status by code (`int`) and/or full status line (`string`) against multiple candidates.
- **Key symbols/deps:** `HaveHTTPStatusMatcher.Expected []any`, `formatHttpResponse` with body read via `gutil.ReadAll`.
- **Risks:** Formatter consumes/closes response body when building failure text.
- **Study notes:** Accepts OR-style expectations by iterating all provided expected values.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/have_key_matcher.go`
- **Purpose/role:** Checks existence of a key (or key matching matcher) in map/`iter.Seq2`.
- **Key symbols/deps:** `HaveKeyMatcher.Key`, `miter.IterateKV`, `EqualMatcher` fallback.
- **Risks:** Key matcher errors are wrapped and returned; iterator consumption applies.
- **Study notes:** Message text changes based on whether key is literal or matcher.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/have_key_with_value_matcher.go`
- **Purpose/role:** Checks map/`iter.Seq2` contains key matching `Key` and value matching `Value`.
- **Key symbols/deps:** Dual matcher coercion (`keyMatcher`, `valueMatcher`), `miter` support.
- **Risks:** Stops at first matched key in map path; if multiple keys could match matcher, only first encountered is evaluated.
- **Study notes:** Negated message is nuanced to express both key absence and value mismatch conditions.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/have_len_matcher.go`
- **Purpose/role:** Length matcher for string/array/map/channel/slice/iterator.
- **Key symbols/deps:** Shared `lengthOf` helper with iter support.
- **Risks:** Iter length computation exhausts iterator.
- **Study notes:** Generic length primitive used in many test idioms.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/have_occurred_matcher.go`
- **Purpose/role:** Asserts an error occurred (non-nil error-like value).
- **Key symbols/deps:** `isError`, `isNil`, custom error-type validation.
- **Risks:** Non-error input is hard matcher error; typed-nil handling depends on `isNil`.
- **Study notes:** Logical inverse partner of `SucceedMatcher`.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/have_prefix_matcher.go`
- **Purpose/role:** Prefix matcher for string/stringer with optional format args.
- **Key symbols/deps:** `toString`, internal `prefix()` formatter.
- **Risks:** Uses manual slicing compare; safe due to length check but no Unicode grapheme awareness (byte-based).
- **Study notes:** Similar implementation pattern to suffix/substring/regexp matchers.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/have_suffix_matcher.go`
- **Purpose/role:** Suffix matcher for string/stringer with optional format args.
- **Key symbols/deps:** `toString`, `suffix()` formatter.
- **Risks:** Byte-based suffix compare; format-arg misuse can fail upstream.
- **Study notes:** Symmetric with `HavePrefixMatcher`.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/have_value.go`
- **Purpose/role:** Dereferences pointer/interface chains then applies nested matcher to resolved value.
- **Key symbols/deps:** `HaveValueMatcher.Matcher`, `resolvedActual`, `maxIndirections=31`.
- **Risks:** Deep/recursive pointer chains may hit indirection limit; stateful `resolvedActual` affects message generation.
- **Study notes:** Returns errors (not plain non-match) for nil during dereference, by design.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/match_error_matcher.go`
- **Purpose/role:** Flexible error matcher: by error value/chain, exact message string, predicate function, or string matcher.
- **Key symbols/deps:** `errors.Is`, `errors.Unwrap`, `reflect` function-signature validation, `FuncErrDescription`.
- **Risks:** Function mode requires explicit description arg; matcher runs submatcher against `actualErr.Error()` (string), not error object.
- **Study notes:** Blends strict chain semantics and custom predicates for advanced error assertions.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/match_error_strictly_matcher.go`
- **Purpose/role:** Strict `errors.Is` based error matching with non-nil expected requirement.
- **Key symbols/deps:** `MatchErrorStrictlyMatcher.Expected error`.
- **Risks:** Rejects nil expected and nil actual with explicit errors.
- **Study notes:** More constrained API than `MatchErrorMatcher`, useful for avoiding ambiguous matcher inputs.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/match_json_matcher.go`
- **Purpose/role:** Structural JSON comparison with first-mismatch-path reporting.
- **Key symbols/deps:** `prettyPrint` via `json.Indent`, `deepEqual` + `formattedMessage` from semi-structured support.
- **Risks:** Uses generic unmarshal into `any`; number type normalization follows Go JSON defaults (`float64`), which can affect equality expectations.
- **Study notes:** Error messages include normalized pretty JSON and mismatch path for debugging.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/match_regexp_matcher.go`
- **Purpose/role:** Regex matcher over string/stringer content.
- **Key symbols/deps:** `regexp.Match`, runtime regexp construction from template + args.
- **Risks:** Compiles pattern on each match (no caching); invalid regex becomes matcher error.
- **Study notes:** Good candidate for perf tuning if used in tight loops.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/match_xml_matcher.go`
- **Purpose/role:** Structural XML equivalence matcher (tokenized tree compare) with charset-aware decoder.
- **Key symbols/deps:** `parseXmlContent`, `xmlNode`, `attributesSlice` sorting, `golang.org/x/net/html/charset`.
- **Risks:** Keeps comments/proc-instructions in comparison, which may be stricter than semantic XML equality; parser builds in-memory tree.
- **Study notes:** Trims whitespace for parent nodes with children to reduce formatting noise in comparisons.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/match_yaml_matcher.go`
- **Purpose/role:** Structural YAML comparison with mismatch-path reporting and normalized message output.
- **Key symbols/deps:** `yaml.v3` unmarshal/marshal, shared `deepEqual` and `formattedMessage`.
- **Risks:** `normalise` panics are marked unreachable but depend on assumptions from prior parse.
- **Study notes:** Helpful for config tests where key order/formatting should not matter.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/not.go`
- **Purpose/role:** Logical negation wrapper matcher.
- **Key symbols/deps:** `NotMatcher.Matcher`, swaps failure/negated messages.
- **Risks:** Propagates child matcher errors directly (does not negate errors).
- **Study notes:** `MatchMayChangeInTheFuture` simply delegates to wrapped matcher.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/or.go`
- **Purpose/role:** Logical `OR` composition with short-circuit on first success.
- **Key symbols/deps:** `OrMatcher.Matchers`, state `firstSuccessfulMatcher`, `types.MatchMayChangeInTheFuture`.
- **Risks:** Stateful for negated message and future-change logic; concurrency/reuse caveats similar to `AndMatcher`.
- **Study notes:** Negated failure message comes from the first matcher that succeeded.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/panic_matcher.go`
- **Purpose/role:** Asserts function panics, optionally with expected panic value or value matcher.
- **Key symbols/deps:** Reflect function signature checks (`func()` only), panic recovery storing `object`.
- **Risks:** Requires zero-arg zero-return function exactly; mutable `object` state impacts messages.
- **Study notes:** Supports matcher-based panic value assertions via `omegaMatcher`.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/receive_matcher.go`
- **Purpose/role:** Non-blocking receive assertion with optional pointer assignment and/or submatcher.
- **Key symbols/deps:** Argument grammar parsing, `reflect.Select` recv/default, `channelClosed` and `receivedValue` state.
- **Risks:** Complex arg parsing and reflect assignment paths are easy to misuse; iterator-like channel polling can race in concurrent tests.
- **Study notes:** `MatchMayChangeInTheFuture` uses channel closed-state, enabling async assertions.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/satisfy_matcher.go`
- **Purpose/role:** Generic predicate matcher from user-supplied `func(T) bool`.
- **Key symbols/deps:** `NewSatisfyMatcher` validates signature; `predicateArgType` cached.
- **Risks:** Predicate call can panic (not recovered here); nil actual only accepted when predicate arg is interface type.
- **Study notes:** Good for ad-hoc assertions when no dedicated matcher exists.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/semi_structured_data_support.go`
- **Purpose/role:** Shared utilities for JSON/YAML structural comparisons and failure-path formatting.
- **Key symbols/deps:** `deepEqual`, `formattedMessage`, `formattedFailurePath`.
- **Risks:** `deepEqual` handles only selected decoded shapes (`[]any`, `map[any]any`, `map[string]any`, scalars); type mismatches fail early without path.
- **Study notes:** Path is stored leaf-to-root then rendered reversed with `["key"]`/`[idx]` notation.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/succeed_matcher.go`
- **Purpose/role:** Asserts operation succeeded (`error` is nil or typed nil).
- **Key symbols/deps:** `formattedGomegaError` interface for richer failure output, `isError`, `isNil`.
- **Risks:** Non-error inputs return matcher error; `FailureMessage` asserts `actual.(error)` (safe only after successful `Match` path).
- **Study notes:** Inverse semantic counterpart to `HaveOccurredMatcher`.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/type_support.go`
- **Purpose/role:** Core type/introspection helper layer used across matchers.
- **Key symbols/deps:** `omegaMatcher` interface, helpers (`isNumber`, `toFloat`, `toString`, `lengthOf`, `isNil`, etc.), `miter` integration for iterator lengths.
- **Risks:** Several helpers assume non-nil inputs (`reflect.TypeOf(a).Kind()`), so callers must guard nil; numeric conversions can truncate/overflow.
- **Study notes:** This file defines many behavioral contracts reused throughout matcher package.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/matchers/with_transform.go`
- **Purpose/role:** Applies transform function to actual, then applies downstream matcher on transformed result.
- **Key symbols/deps:** `NewWithTransformMatcher` signature checks (1 arg, 1 or 2 returns with optional error), cached `transformArgType`, `MatchMayChangeInTheFuture` delegation.
- **Risks:** Stateful `transformedValue`; non-deterministic transforms can make future-change logic misleading (explicit TODO notes this).
- **Study notes:** Supports transform functions returning `(value, error)` for validation plus transformation in one step.

