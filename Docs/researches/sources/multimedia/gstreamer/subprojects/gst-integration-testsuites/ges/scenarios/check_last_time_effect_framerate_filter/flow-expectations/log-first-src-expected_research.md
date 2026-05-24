# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/scenarios/check_last_time_effect_framerate_filter/flow-expectations/log-first-src-expected

Source group: `group-024107-42e318be25bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/scenarios/check_last_time_effect_framerate_filter/flow-expectations/log-first-src-expected`

- **Purpose**: Defines the expected caps event for the “first src” point in this GES integration scenario.
- **Important symbols/configuration**:  
  - `event caps:` indicates this line is an expected pipeline event record.  
  - `video/x-raw` constrains media type to raw video.  
  - `framerate=(fraction)60/1` expects 60 FPS.
- **Dependencies**: Relies on GStreamer caps semantics and the test harness/parser that compares runtime logs against `flow-expectations`.
- **Integration role**: Acts as a golden expectation file for scenario validation; likely paired with other expected logs in the same scenario to verify temporal/filter behavior across pipeline stages.
- **Risks**:  
  - Brittle exact-string matching if caps formatting/order changes.  
  - Platform/plugin negotiation differences may cause false negatives if framerate is represented differently.
- **Study notes**: Compare with adjacent scenario files to confirm where “first src” is captured and how the matcher treats whitespace/order in caps fields.

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/scenarios/check_last_time_effect_framerate_filter/flow-expectations/log-last-src-expected`

- **Purpose**: Defines the expected caps event for the “last src” point in the same scenario.
- **Important symbols/configuration**:  
  - `event caps:` expected event type.  
  - `video/x-raw` raw video caps.  
  - `framerate=(fraction)30/1` expects 30 FPS.
- **Dependencies**: Same as above: GStreamer caps/event model plus integration-test log comparison logic.
- **Integration role**: Provides the downstream/ending expectation to validate that framerate is transformed or filtered from earlier stage(s) (here, contrasting with 60/1 in first-src expectation).
- **Risks**:  
  - Test fragility from strict textual caps expectations.  
  - Behavioral drift if pipeline defaults or filter behavior changes across GStreamer versions.
- **Study notes**: The 60→30 contrast is the key assertion signal in this work item; confirm the scenario name (`check_last_time_effect_framerate_filter`) and related pipeline definition to understand why 30 FPS is expected at the last source.

