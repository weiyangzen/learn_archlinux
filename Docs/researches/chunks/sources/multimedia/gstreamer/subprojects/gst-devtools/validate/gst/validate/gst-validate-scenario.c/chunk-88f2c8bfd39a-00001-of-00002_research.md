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
