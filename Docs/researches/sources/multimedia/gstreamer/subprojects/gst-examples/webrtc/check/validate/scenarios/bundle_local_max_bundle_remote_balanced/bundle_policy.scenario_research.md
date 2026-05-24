# Research: sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/check/validate/scenarios/bundle_local_max_bundle_remote_balanced/bundle_policy.scenario

Source group: `group-024060-373312da2379`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/check/validate/scenarios/bundle_local_max_bundle_remote_balanced/bundle_policy.scenario`

**Purpose**  
Defines a WebRTC validation scenario input that sets bundle policy variables for two peers before scenario execution.

**Important symbols / configuration**  
- `set-vars`: Scenario directive to initialize test variables.
- `local_bundle_policy=max-bundle`: Local side should aggressively bundle media on minimal transports.
- `remote_bundle_policy=balanced`: Remote side should use a less aggressive, compatibility-oriented bundling mode.

**Dependencies**  
- GStreamer validate scenario runner/parser (must understand `set-vars` syntax).
- WebRTC test harness logic that reads `local_bundle_policy` and `remote_bundle_policy` and applies them to peer connection setup.

**Integration role**  
Acts as a parameter fixture for a specific interoperability case: asymmetric bundling policy (`max-bundle` vs `balanced`) to verify negotiation behavior.

**Risks / edge cases**  
- If variable names drift from harness expectations, scenario may silently not test intended behavior.
- Asymmetric policies can expose negotiation fallback bugs (e.g., m-line/transport mapping mismatches).

**Study notes**  
- This file is configuration-only; behavior is defined by the shared scenario engine and WebRTC setup code elsewhere.
- Useful follow-up is locating where these vars are consumed to confirm exact mapping to peer connection options.

