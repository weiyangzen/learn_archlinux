# Research: sources/multimedia/wireplumber/tests/wplua/scripts/async-activation.lua

Source group: `group-026404-b3d3e3246c3c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/wireplumber/tests/wplua/scripts/async-activation.lua`

- **Purpose**: Verifies async script activation flow using timed callbacks and explicit `Script:finish_activation()`.
- **Important symbols/config**:  
  - `Script.async_activation = true` enables deferred activation completion.  
  - `tags` captures execution order.  
  - `Core.timeout_add(...)` schedules 3 checkpoints at 100/200/300ms.
- **Dependencies**: `Core`, `Log`, `Script`, Lua `table`, `assert`.
- **Integration role**: Guards runtime guarantees that timeout callbacks run in order and activation remains pending until finished explicitly.
- **Risks/edge cases**: Timing-sensitive test; could be flaky under heavily loaded schedulers if callback timing semantics change.
- **Study notes**: Final assertion sequence proves both ordering and that no callback ran before event loop start (`assert(#tags == 0)` at end of top-level code).

---

## `sources/multimedia/wireplumber/tests/wplua/scripts/event-hooks.lua`

- **Purpose**: Tests event hook ordering across `SimpleEventHook` and multi-step `AsyncEventHook`.
- **Important symbols/config**:  
  - `common_interests` filters only `event.type == "test-event"`.  
  - `AsyncEventHook` with `before`/`after` ordering constraints and `steps` (`start` -> `step2`).  
  - `transition:advance()` called asynchronously from `Core.idle_add`.
- **Dependencies**: `EventInterest`, `Constraint`, `AsyncEventHook`, `SimpleEventHook`, `EventDispatcher`, `Core`, `Script`.
- **Integration role**: Validates dispatcher + dependency ordering graph + async state machine transitions.
- **Risks/edge cases**: Hook-order contracts are brittle; renaming hooks or changing dependency resolution could silently reorder execution.
- **Study notes**: `check_results()` encodes the expected total order: first simple hooks, async start/advance/step2, then final hook.

---

## `sources/multimedia/wireplumber/tests/wplua/scripts/json-utils.lua`

- **Purpose**: Exercises rule-based property mutation via `JsonUtils.match_rules_update_properties` and callback-driven `JsonUtils.match_rules`.
- **Important symbols/config**:  
  - `rules_json_str` defines `matches` + `actions` (`update-props`, custom actions).  
  - `match_rules_callback(action, value)` parses action payloads and mutates `match_props`.
- **Dependencies**: `JsonUtils`, `Json.Raw`, Lua tables, `assert`.
- **Integration role**: Tests policy-rule engine behavior used for matching object properties and applying actions/errors.
- **Risks/edge cases**: Type conversion is string-heavy (`tostring` on values), so callers must expect normalized string values; `null` removes keys (`media.class == nil`).
- **Study notes**: Return codes differ by API: `match_rules_update_properties` returns numeric status; `match_rules` returns boolean + error string.

---

## `sources/multimedia/wireplumber/tests/wplua/scripts/json.lua`

- **Purpose**: Broad conformance test for Lua JSON wrapper constructors, parsing, serialization, merge behavior, and recursion-limited parsing.
- **Important symbols/config**:  
  - Constructors: `Json.Null/Boolean/Int/Float/String/Array/Object/Raw`.  
  - Validators: `is_*`, `parse()`, `get_data()`, `get_size()`, `to_string()`, `merge()`.  
  - `parse(depth)` recursion-limit behavior is explicitly tested.
- **Dependencies**: `Json`, `Properties`, Lua tables and asserts.
- **Integration role**: Core contract test for type marshalling between Lua and SPA/JSON representations.
- **Risks/edge cases**:  
  - Loose `Json.Raw` parsing accepts non-strict JSON-like syntax (`[foo, bar]`).  
  - Numeric/string key handling differs between arrays vs objects (mixed keys dropped depending on container).
- **Study notes**: Useful reference for exact coercions (e.g., `Properties` values become strings when wrapped in `Json.Object`).

---

## `sources/multimedia/wireplumber/tests/wplua/scripts/monitor-rules.lua`

- **Purpose**: Tests conversion of declarative monitor rules (`matches`, `apply_properties`) into executable `Interest` constraints and property application.
- **Important symbols/config**:  
  - Rule schema with `matches` clauses and `apply_properties`.  
  - Conversion loop transforms each clause into `Constraint` with `c.type = "pw"` and builds `Interest`.
  - `rulesApplyProperties(properties)` applies matching rule props.
- **Dependencies**: `Interest`, `Constraint`, Lua table iteration.
- **Integration role**: Mirrors how monitor rule config is preprocessed and executed at runtime.
- **Risks/edge cases**: In-place mutation of rule constraints (`c.type = "pw"`) may surprise reuse paths; multiple matching interests can repeatedly apply same keys.
- **Study notes**: Shows OR-of-match-groups behavior (any interest match applies rule), not strict AND across all groups.

---

## `sources/multimedia/wireplumber/tests/wplua/scripts/pod.lua`

- **Purpose**: Comprehensive test of `Pod` Lua API across primitive and complex SPA POD types, including nested objects and choices.
- **Important symbols/config**:  
  - Constructors: `Pod.None/Boolean/Id/Int/Long/Float/Double/String/Bytes/Pointer/Fd/Rectangle/Fraction/...`  
  - Complex: `Pod.Struct`, `Pod.Object`, `Pod.Sequence`, `Pod.Array`, `Pod.Choice.*`.
  - `get_type_name()` and `parse()` contracts checked everywhere.
- **Dependencies**: `Pod`, SPA enum/type names (`Spa:*`), Lua bit ops (`<<`), asserts.
- **Integration role**: Validates marshalling between Lua-side declarative POD building and parsed structured output used by PipeWire/WirePlumber params.
- **Risks/edge cases**: Enum/ID coercion can differ by context (sometimes numeric IDs, sometimes symbolic strings in nested assertions); misuse can produce subtle type mismatches.
- **Study notes**: File doubles as a cookbook for constructing nested parameter objects (e.g., `PortConfig` with nested `Format` choices/arrays).

---

## `sources/multimedia/wireplumber/tests/wplua/scripts/properties.lua`

- **Purpose**: Verifies `Properties` API semantics: assignment, typed getters, copy behavior, iteration, parsing, and reference aliasing.
- **Important symbols/config**:  
  - `Properties()` and table initializer usage.  
  - `get_boolean/get_int/get_float/get_count/parse/copy`.
- **Dependencies**: `Properties`, Lua iteration via `pairs`, asserts.
- **Integration role**: Ensures key-value metadata container behavior is stable for higher-level scripts.
- **Risks/edge cases**: Implicit stringification (`false` -> `"false"`, numbers -> strings) can confuse numeric/boolean consumers unless typed getters are used.
- **Study notes**: `local properties2 = properties` confirms shared reference semantics (no implicit copy on assignment).

---

## `sources/multimedia/wireplumber/tests/wplua/scripts/require.lua`

- **Purpose**: Tests Lua module loading and stateful table exchange with a custom module (`testlib`).
- **Important symbols/config**:  
  - `require("testlib")`, `package.loaded["testlib"]` identity check.  
  - Module API calls: `test_add_ten`, `get_empty_table`, `set_table`, `get_table`.
- **Dependencies**: Lua package system, external `testlib` module.
- **Integration role**: Confirms embedded Lua runtime can load extension modules and round-trip Lua tables through module boundaries.
- **Risks/edge cases**: Assumes `testlib` exists in configured package path; failures are environment/setup-sensitive.
- **Study notes**: Demonstrates persistence/ownership expectations when module stores and returns table objects.

---

## `sources/multimedia/wireplumber/tests/wplua/scripts/settings.lua`

- **Purpose**: Tests `WpSettings` Lua API: typed getters, defaults for undefined keys, subscription callbacks, mutation via `Settings.set`, unsubscribe behavior.
- **Important symbols/config**:  
  - `Script.async_activation = true` for async callback-driven completion.  
  - Getters: `Settings.get_*` for bool/int/float/string/array/object.  
  - Metadata watcher: `ObjectManager` with `Interest` on `"sm-settings"`.  
  - Subscription: `sub_id = Settings.subscribe("test*", callback)`.
- **Dependencies**: `Settings`, `Json`, `ObjectManager`, `Interest`, `Constraint`, `Script`.
- **Integration role**: End-to-end coverage of settings backend wiring (metadata propagation + notification callbacks).
- **Risks/edge cases**: Callback variable `callback` is reused as both function and boolean flag in script scope; legal in Lua here but easy to misread/maintain incorrectly.
- **Study notes**: Behavior indicates some updates may be async (`test-setting-bool` expects no immediate callback) while others trigger during flow; timing model matters for consumers.

