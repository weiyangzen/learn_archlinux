# Research: sources/gaming/dxvk-nvapi/inc/trompeloeil/trompeloeil/matcher/set_predicate.hpp

Source group: `group-017774-14f6991c3541`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/dxvk-nvapi/inc/trompeloeil/trompeloeil/matcher/any.hpp`
- **Purpose:** Defines the `ANY` matcher (`TROMPELOEIL_ANY(type)`) that accepts any value of a target type in Trompeloeil expectations.
- **Important symbols/config:** `lambdas::any_predicate` (always `true`), `lambdas::any_printer`, `any_matcher_impl`, `any_matcher`, macro aliases `TROMPELOEIL_ANY` and `ANY`.
- **Dependencies:** `../matcher.hpp`, `make_matcher`, `make_matcher_return`, `wildcard`, `TROMPELOEIL_TRAILING_RETURN_TYPE`, `std::is_array`.
- **Integration role:** Core wildcard-style matcher used across expectation expressions to ignore argument value while still binding expected type.
- **Risks/edge cases:** Explicit `static_assert` rejects array types to avoid decay confusion (`ANY(T[N])`).
- **Study notes:** Array-specialized `any_matcher_impl` returning `wildcard` is declaration-only here; behavior relies on generic matcher infrastructure in `matcher.hpp`.

### FILE: `sources/gaming/dxvk-nvapi/inc/trompeloeil/trompeloeil/matcher/compare.hpp`
- **Purpose:** Provides relational matchers (`eq/ne/ge/gt/lt/le`) for argument comparison.
- **Important symbols/config:** Macro-generated predicate structs (`equal`, `less`, etc.) and corresponding printer structs; public factory functions `eq`, `ne`, `ge`, `gt`, `lt`, `le`.
- **Dependencies:** `../matcher.hpp`, `make_matcher`, `make_matcher_return`, `wildcard`, forwarding utilities.
- **Integration role:** Primary value-comparison layer in matcher DSL; enables typed or wildcard comparisons with readable failure output.
- **Risks/edge cases:** Comparison operators must be valid for supplied types; failures are template-substitution/compile-time errors. VS2015 workaround explains struct-over-lambda design.
- **Study notes:** Printers emit operator text (`" == "`, `" < "`) then delegate value formatting to `trompeloeil::print`.

### FILE: `sources/gaming/dxvk-nvapi/inc/trompeloeil/trompeloeil/matcher/deref.hpp`
- **Purpose:** Adds pointer-dereference matcher adapter so `*matcher` applies matcher to pointee.
- **Important symbols/config:** `ptr_deref<M>`, `matches(const U&)` with null check, overload `operator*(M&&)` for matcher types.
- **Dependencies:** `../matcher.hpp`, matcher trait checks (`is_matcher`, `can_match_parameter`), type utilities in `detail`.
- **Integration role:** Compositional helper for APIs passing pointers; lets tests assert pointed-to object properties directly.
- **Risks/edge cases:** Null pointers always fail; `matches` assumes `u` supports `!= nullptr` and dereference.
- **Study notes:** `param_name_prefix` prepends `"*"` to nested matcher naming for diagnostics.

### FILE: `sources/gaming/dxvk-nvapi/inc/trompeloeil/trompeloeil/matcher/member_is.hpp`
- **Purpose:** Builds matcher against a member (or accessor via `std::mem_fn`) and compares that member against another matcher/value.
- **Important symbols/config:** `impl::member_is_matcher<M>`, `match_member_is`, macro `TROMPELOEIL_MEMBER_IS(member_name, compare)` and alias `MEMBER_IS`.
- **Dependencies:** `../matcher.hpp`, `std::mem_fn`, `trompeloeil::param_matches`, `make_matcher`.
- **Integration role:** Expressive field-level matching for struct/class arguments in expectations.
- **Risks/edge cases:** `member_name` must be valid for `std::mem_fn`; comparison object `C` must remain valid after forwarding/capture rules in matcher storage.
- **Study notes:** Predicate evaluates `m(v)` then reuses generic matcher dispatch via `param_matches(compare, std::ref(member_value))`.

### FILE: `sources/gaming/dxvk-nvapi/inc/trompeloeil/trompeloeil/matcher/not.hpp`
- **Purpose:** Logical negation adapter for matchers via unary `!`.
- **Important symbols/config:** `not_matcher<M>`, `matches` returning `!m.matches(u)`, overload `operator!(M&&)`.
- **Dependencies:** `../matcher.hpp`, matcher trait gating (`is_matcher`, `can_match_parameter`), detail type traits.
- **Integration role:** Enables matcher composition and inversion in expectation clauses.
- **Risks/edge cases:** Only participates for matcher types; diagnostics depend on nested matcher print behavior.
- **Study notes:** `param_name_prefix` prepends `"not "` for clearer expectation strings.

### FILE: `sources/gaming/dxvk-nvapi/inc/trompeloeil/trompeloeil/matcher/range.hpp`
- **Purpose:** Large suite of range/container matchers: exact sequence, permutation, inclusion, quantifiers (`all/none/any`), prefix/suffix checks.
- **Important symbols/config:** Type traits (`is_range`, `value_type_t`, `store_as`), checker/printer structs, public APIs:
  - `range_is`, `range_is_permutation`, `range_includes`
  - `range_all_of`, `range_none_of`, `range_any_of`
  - `range_starts_with`, `range_ends_with`
  - Each has element-pack and range-overload variants.
- **Dependencies:** `../matcher.hpp`, `<vector>`, STL algorithms (`equal`, `find_if`, `all_of`, `none_of`, `any_of`, `mismatch`, `distance`, `advance`), `std::function`, `mini_span`.
- **Integration role:** Core for matching containers/array-like arguments with rich semantics and matcher-aware element comparison (`param_matches`).
- **Risks/edge cases:** Mixed overload resolution can be subtle (SFINAE guards used). Some implementations assume capabilities like `.size()` (e.g., `ends_with_range_checker`). Complexity can be O(n*m) for permutation/inclusion variants due to matcher scans.
- **Study notes:** `store_as` preserves C-array references as `mini_span` to avoid decay; most comparisons wrap runtime values with `std::ref` before matcher dispatch.

### FILE: `sources/gaming/dxvk-nvapi/inc/trompeloeil/trompeloeil/matcher/re.hpp`
- **Purpose:** Regex-based matcher factory `re(...)` for string-like arguments.
- **Important symbols/config:** `lambdas::regex_check` with internal `string_helper` view type, `regex_printer`, two `re` overloads (with syntax+match flags or match flags only).
- **Dependencies:** `../matcher.hpp`, `<regex>`, `<cstring>`, `std::regex_search`.
- **Integration role:** Enables pattern-based argument assertions while keeping expected regex string for diagnostics.
- **Risks/edge cases:** `std::regex` construction may throw on invalid patterns; `string_helper` expects `data()` + `length()` for non-C-string types; null `char*` treated as non-match.
- **Study notes:** Matcher compiles regex once at matcher construction, then reuses it per `matches` call.

### FILE: `sources/gaming/dxvk-nvapi/inc/trompeloeil/trompeloeil/matcher/set_predicate.hpp`
- **Purpose:** Defines set-style logical matchers over one value: `any_of`, `none_of`, `all_of`.
- **Important symbols/config:** Checker/printer pairs in `impl` (`any_of_checker`, `none_of_checker`, `all_of_checker`), public factory functions with `wildcard` default type.
- **Dependencies:** `../matcher.hpp`, `param_matches`, `make_matcher`, `make_matcher_return`, forwarding utilities.
- **Integration role:** Common compositional primitive for expressing disjunction/conjunction over candidate comparisons in expectation clauses.
- **Risks/edge cases:** Uses initializer-list side effects for fold-like evaluation; all compare operands are instantiated and may affect compile errors for incompatible comparisons.
- **Study notes:** Printers render human-readable sets (`{...}`) and rely on `detail::exchange` for separator handling.

