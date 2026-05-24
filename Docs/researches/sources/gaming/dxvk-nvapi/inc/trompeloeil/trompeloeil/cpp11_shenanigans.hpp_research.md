# Research: sources/gaming/dxvk-nvapi/inc/trompeloeil/trompeloeil/cpp11_shenanigans.hpp

Source group: `group-017773-114104c2b951`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/dxvk-nvapi/inc/trompeloeil/trompeloeil/coro.hpp`
- **Purpose**: Coroutine-specific extension for Trompeloeil expectations (`CO_RETURN`, `CO_THROW`, `CO_YIELD`) on top of core `mock.hpp`.
- **Important symbols/config**: `TROMPELOEIL_COROUTINES_SUPPORTED`, `coro_value_type(_t)`, `co_return_handler_t`, `co_throw_handler_t`, handlers `handle_co_return/throw/yield`, and macro frontends `TROMPELOEIL_CO_*`.
- **Dependencies**: Requires `__cpp_impl_coroutine` and core types from `mock.hpp` (`return_handler`, `call_modifier`, `yield_expr_list`, `is_coroutine`, `mkarg`, etc.).
- **Integration role**: Injects coroutine-aware return/throw/yield behavior into expectation chains via `template action<...>` modifiers; reuses same matcher/action pipeline as normal `RETURN/THROW`.
- **Risks**: Hard compile error if coroutines unsupported; heavy template `static_assert` logic may produce complex diagnostics; promise type compatibility (`yield_value`, `return_value/return_void`) is strict and easy to mismatch.
- **Study notes**: Read with `mock.hpp`’s `call_modifier` and `return_handler` flow; macro lambdas always bind `_1.._15` and rely on `mkarg` + `ignore`.

### `sources/gaming/dxvk-nvapi/inc/trompeloeil/trompeloeil/cpp11_shenanigans.hpp`
- **Purpose**: C++11 compatibility layer implementing selected C++14 utility/type features and fallback macro forms.
- **Important symbols/config**: `detail::make_unique`, alias templates (`conditional_t`, `decay_t`, etc.), `exchange`, `integer_sequence` family; macro forms for `WITH`, `SIDE_EFFECT`, `RETURN`, `THROW`.
- **Dependencies**: Standard library (`memory`, `type_traits`, `utility`) and Trompeloeil action/mkarg infrastructure expected from `mock.hpp`.
- **Integration role**: Activated by `mock.hpp` when `TROMPELOEIL_CPLUSPLUS == 201103L`; keeps API shape consistent across language levels.
- **Risks**: Polyfills increase maintenance burden and compiler-quirk exposure; macro-heavy argument plumbing can be brittle with complex expressions.
- **Study notes**: Treat as fallback substrate, not primary behavior; compare with non-C++11 macro definitions in `mock.hpp` for parity.

### `sources/gaming/dxvk-nvapi/inc/trompeloeil/trompeloeil/lifetime.hpp`
- **Purpose**: Adds object lifetime expectations (require destruction) via monitor objects.
- **Important symbols/config**: `deathwatched<T>`, `lifetime_monitor`, `lifetime_monitor_modifier`, macros `REQUIRE_DESTRUCTION` / `NAMED_REQUIRE_DESTRUCTION`.
- **Dependencies**: Core locking/reporting/sequence facilities from `mock.hpp` (`get_lock`, `expectation`, `sequence_handler`, `send_report`, `null_on_move`).
- **Integration role**: Bridges object destructor events into Trompeloeil expectation/sequence validation pipeline.
- **Risks**: Requires `T` to have virtual destructor; unexpected destruction reports as nonfatal; missing destruction at monitor teardown also reports; relies on correct monitor attachment and object lifetime discipline.
- **Study notes**: Monitor ownership is via `unique_ptr<expectation>` macros; sequence support mirrors call expectations (`IN_SEQUENCE` via modifier).

### `sources/gaming/dxvk-nvapi/inc/trompeloeil/trompeloeil/matcher.hpp`
- **Purpose**: Typed and duck-typed matcher primitives, plus predicate-based matcher construction.
- **Important symbols/config**: `typed_matcher<T>`, `typed_matcher<std::nullptr_t>`, `duck_typed_matcher`, `matcher_kind(_t)`, `predicate_matcher`, `make_matcher`.
- **Dependencies**: `mock.hpp` traits/utilities (`matcher`, `wildcard`, `is_matcher`, `invoke_result_type`, `detail::index_sequence`).
- **Integration role**: Supplies strongly-typed matcher objects consumed by parameter comparison in core call matching.
- **Risks**: Conversion operators intentionally hard-fail via `static_assert` if misused as values; compiler-version conditionals (old GCC/Clang behavior) can be subtle.
- **Study notes**: `predicate_matcher` stores predicate/printer privately and tuple-captured args; matching path is tuple index expansion.

### `sources/gaming/dxvk-nvapi/inc/trompeloeil/trompeloeil/mock.hpp`
- **Purpose**: Core Trompeloeil engine: compile-time feature detection, expectation modeling, matcher lists, reporting/tracing, call dispatch, and user-facing macros.
- **Important symbols/config**: compiler/version macros, `call_matcher`, `call_modifier`, `return_handler(_t)`, `sequence_handler`, `expectations`, `mock_func`, `REQUIRE_CALL/ALLOW_CALL/FORBID_CALL`, `MAKE_MOCK*`, `RETURN/THROW/WITH/SIDE_EFFECT/TIMES`.
- **Dependencies**: STL core headers, optional coroutine/expected support, optional custom atomic/lock backends, optional user-provided reporter specialization.
- **Integration role**: Central hub all other Trompeloeil headers extend (`matcher.hpp`, `sequence.hpp`, `lifetime.hpp`, `coro.hpp`, tracer headers).
- **Risks**: Extremely macro/template dense; diagnostics can be difficult; global lock/reporter/tracer singletons affect cross-test behavior; intrusive list + manual new/delete paths require careful invariants.
- **Study notes**: Best read by flow: expectation creation macros -> `call_modifier` actions -> `call_matcher` runtime (`matches`, `run_actions`, `return_value`) -> reporting/tracing.

### `sources/gaming/dxvk-nvapi/inc/trompeloeil/trompeloeil/sequence.hpp`
- **Purpose**: Ordered expectation sequencing (`IN_SEQUENCE`) and sequence lifecycle validation.
- **Important symbols/config**: `sequence_type`, `sequence`, `sequence_matcher`, `sequence_matchers<N>`, macro `TROMPELOEIL_IN_SEQUENCE`.
- **Dependencies**: `mock.hpp` list/locking/reporting primitives and `sequence_handler_base`.
- **Integration role**: Enforces relative call order by adding per-expectation sequence matchers and computing sequence cost/eligibility.
- **Risks**: Sequence object destruction with pending expectations emits nonfatal report; order mismatch reporting can be noisy with optional expectations; macro guard typo `TROMPELOEIL_LONG_MACRCOS` likely unintended.
- **Study notes**: `cost()` returns `~0U` when blocked by unsatisfied predecessors; core matcher selection in `mock.hpp::find` uses this cost.

### `sources/gaming/dxvk-nvapi/inc/trompeloeil/trompeloeil/stream_tracer.hpp`
- **Purpose**: Concrete tracer that writes traced calls to an `std::ostream`.
- **Important symbols/config**: `stream_tracer : tracer`, override `trace(file,line,call)`.
- **Dependencies**: `mock.hpp`’s `tracer` interface and `location` formatting.
- **Integration role**: Optional runtime observability hook for expectation matching/execution paths.
- **Risks**: No internal synchronization around output stream; caller must ensure stream lifetime outlives tracer scope.
- **Study notes**: Tracer registration is RAII via base `tracer` (set on construction, restored on destruction).

