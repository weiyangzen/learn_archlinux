# Research: sources/multimedia/gstreamer/subprojects/gst-devtools/validate/gst/validate/gst-validate-scenario.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/multimedia/gstreamer/subprojects/gst-devtools/validate/gst/validate/gst-validate-scenario.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gst-devtools/validate/gst/validate/gst-validate-scenario.c/chunk-88f2c8bfd39a-00001-of-00002_research.md` |
| 2 | 262144-300322 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gst-devtools/validate/gst/validate/gst-validate-scenario.c/chunk-88f2c8bfd39a-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-88f2c8bfd39a-00001-of-00002`

## Chunk Notes: `gst-validate-scenario.c` (bytes 0–262144, chunk 1/2)

### Purpose
This chunk implements most of the **GstValidateScenario runtime engine**: action definition/registration, action scheduling, bus-driven state transitions, scenario loading, and many built-in action executors (`seek`, `set/check property`, `wait`, `switch-track`, `appsrc-push`, `request-key-unit`, `stop`, etc.).

### Important symbols and configuration
- `GstValidateScenarioPrivate`: core mutable state for execution (`actions`, `non_blocking_running_actions`, seek tracking, wait state, bus/context, overrides, clock, HTTP servers, QoS/latency limits).
- `GstValidateAction` / `GstValidateActionType`: miniobject-based action instances plus type registry and dispatch (`prepare`, `execute`, `flags`, `parameters`, `rank`, call counters).
- Scheduling/flow:
  - `execute_next_action_full()`
  - `_should_execute_action()`
  - `gst_validate_execute_action()`
  - `gst_validate_action_set_done()` + `_action_set_done()`
- Bus integration:
  - `message_cb()` -> `handle_bus_message()`
  - handles `ASYNC_DONE`, `STATE_CHANGED`, `EOS`, `ERROR`, `BUFFERING`, `STREAMS_SELECTED`, `LATENCY`, `QOS`, app messages.
- Seek validation:
  - `GstValidateSeekInformation`, `GstValidateSinkInformation`
  - `_validate_sink_information()` correlates sink segments and seek seqnums.
- Scenario/action loading:
  - `gst_validate_scenario_load_structures()`
  - `gst_validate_scenario_load()`
  - include path resolution via `GST_VALIDATE_SCENARIOS_PATH`, user data dir, system data dir.
- Config/env knobs seen in this chunk:
  - `scenario-action-execution-interval`
  - `GST_VALIDATE_SCENARIO_WAIT_MULTIPLIER`
  - `GST_VALIDATE_LAUNCHER_HTTP_SERVER_PATH`
  - scenario meta fields (`handles-states`, `ignore-eos`, `allow-errors`, `max-latency`, `max-dropped`, `pipeline-name`, clock options, etc.).

### Dependencies
- GStreamer core + validation stack (`gst/gst.h`, `gst-validate-*`, monitors/reporting/overrides).
- GLib/GObject/GIO (`GMainContext`, `GSubprocess`, `GFile`, `GKeyFile`, locks, weak refs).
- Optional subsystems: controller (`timed value`), appsrc/appsink, test clock, stream selection.
- External hook: `run_http_request(...)` defined elsewhere.

### Integration role
- This file is the **control plane** for scenario-driven validation runs.
- It binds a scenario to a pipeline, tracks lifecycle through bus messages, executes typed actions at timing/message triggers, and reports validation outcomes through the reporter interface.
- Other validate components feed it config, monitor data, overrides, and scenario files; it emits scenario/action completion signals used by runners/monitors.

### Risks and edge cases
- Threading model is explicitly “not really thread safe”; many paths assume main-context affinity.
- Action lifecycle is subtle: async/non-blocking completion relies on deferred `_action_set_done()` via main context; mis-ordering can create hard-to-debug races.
- Multiple manual `gst_object_unref()` paths on objects fetched from dynamic queries/signals increase risk of null/unbalanced refs if upstream behavior changes.
- Relative index math for track switching uses `%` directly and may behave poorly for negative values.
- `wait`/message/signal actions can stall execution if expected events never occur and no timeout is set.
- EOS/error handling force-generates a `stop` action; behavior depends on flags like `ignore-eos`/`allow-errors`, so scenario semantics can shift significantly via config.

### Study notes
- For understanding behavior, trace in this order:
  1. `gst_validate_scenario_new()` setup
  2. `execute_next_action_full()` dispatch rules
  3. `handle_bus_message()` transitions
  4. `gst_validate_action_set_done()` completion path
- Distinguish three action queues: `actions`, `on_addition_actions`, `non_blocking_running_actions`.
- This chunk ends mid-`register_action_types()`; full action catalog/parameter docs continue in chunk 2.

### Chunk 2: `chunk-88f2c8bfd39a-00002-of-00002`

## `sources/multimedia/gstreamer/subprojects/gst-devtools/validate/gst/validate/gst-validate-scenario.c` (chunk 2/2)

- **Purpose (this chunk):** Registers most of the scenario DSL action types (names, parameters, docs, execution flags, optional prepare hooks), then exposes teardown via `gst_validate_scenario_deinit()`.

- **Important symbols/configuration:**
  - `REGISTER_ACTION_TYPE(...)`: central registration macro linking action name -> executor callback -> parameter schema -> help text -> behavior flags.
  - Parameter schema uses `GstValidateActionParameter` fields like `.name`, `.mandatory`, `.types`, `.def`, `.possible_variables`.
  - Flags drive runtime behavior: e.g. `GST_VALIDATE_ACTION_TYPE_NEEDS_CLOCK`, `ASYNC`, `NON_BLOCKING`, `CHECK`, `CONFIG`, `CAN_BE_OPTIONAL`, `CAN_EXECUTE_ON_ADDITION`, `HANDLED_IN_CONFIG`, `DOESNT_NEED_PIPELINE`.
  - Prepare hooks set after registration:
    - `type->prepare = gst_validate_set_property_prepare_func;` for `set-property`
    - `type->prepare = gst_validate_foreach_prepare;` for `foreach`
  - Type init side effects: `GST_TYPE_INTERPOLATION_CONTROL_SOURCE;`, `GST_TYPE_TRIGGER_CONTROL_SOURCE;` before timed-value property action registration.
  - Shutdown path: `gst_validate_scenario_deinit()` calls `_free_action_types(action_types)` and nulls global registry pointer.

- **Action families added in this chunk:**
  - Playback/state/timing: `pause`, `play`, `stop`, `eos`, `wait`, `set-state`, `seek` continuation, `crank-clock`.
  - Stream/track selection: `select-streams`, `switch-track`, `video-request-key-unit`.
  - Property/caps/position checks and mutation: `set-properties`, `check-properties`, `set-property`, `check-property`, `check-position`, `check-current-pad-caps`.
  - Appsrc/appsink data flow: `appsrc-push`, `appsrc-eos`, `appsink-forward-to-appsrc`, `flush`.
  - Plugin/feature/debug config: `set-rank`, `remove-feature`, `set-feature-rank`, `disable-plugin`, `set-debug-threshold`.
  - Control and orchestration: `emit-signal`, `run-command`, `foreach`, `create-sub-pipeline`, `run-on-sub-pipeline`.
  - Network test helpers: `start-http-server`, `http-request`.
  - Internal self-test actions: `priv_check-action-type-calls`, `priv_check-subaction-level`.

- **Dependencies/integration role:**
  - Integrates with GstValidate scenario engine as the action-type catalog for parsing/executing scenario files.
  - Depends on many executor functions (`_execute_*`, `_run_command`, `_create_sub_pipeline`, etc.) defined elsewhere in the file/module.
  - Couples to broader GStreamer APIs: pipeline state/events, pads/caps, control bindings, `GstTestClock`, plugin registry, and external process/network helpers.
  - Uses env-based integration for HTTP test server (`GST_VALIDATE_LAUNCHER_HTTP_SERVER_PATH`) and dot dumps (`GST_DEBUG_DUMP_DOT_DIR`).

- **Risks/edge concerns visible from this chunk:**
  - **Large DSL surface** increases maintenance and parser/validation complexity.
  - **Potential flag bug:** `set-state` uses `GST_VALIDATE_ACTION_TYPE_ASYNC & GST_VALIDATE_ACTION_TYPE_NEEDS_CLOCK` (bitwise AND) unlike other registrations that combine flags with `|`; could unintentionally clear flags.
  - External side effects (`run-command`, `start-http-server`, plugin disabling/removal) can make tests environment-dependent.
  - Non-blocking wait/signal patterns can introduce ordering/race sensitivity in scenarios.
  - Some parameter docs/strings appear typo-prone (`postion`, “synthax”, “usebale”), which can mislead scenario authors even if runtime is correct.

- **Study notes:**
  - Read this chunk as the authoritative DSL index: action name, expected fields, and semantics are encoded here.
  - To understand behavior, follow each registered callback implementation and its flag handling path.
  - Prioritize tracing `wait`, `set-property`, `foreach`, `sub-pipeline`, and `appsrc/appsink` actions; they are high-leverage for complex test orchestration.
