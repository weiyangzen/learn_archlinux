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
