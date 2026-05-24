# Research: sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/check/validate/scenarios/bundle_local_none_remote_max_compat/bundle_policy.scenario

Source group: `group-024068-3dd7fca09ab7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/check/validate/scenarios/bundle_local_none_remote_max_compat/bundle_policy.scenario`

**Purpose**
- Defines a WebRTC validation scenario input that sets bundle policy variables for a test case where local and remote peers use different policies.

**Important symbols / configuration**
- `set-vars`: Scenario directive to inject variables into the test runtime.
- `local_bundle_policy=none`: Local peer is configured to avoid media bundling (separate transports per media section).
- `remote_bundle_policy=max-compat`: Remote peer is configured for maximum compatibility bundling behavior.

**Dependencies**
- Consumed by GStreamer validate/webrtc scenario runner infrastructure (not shown in this snippet).
- Relies on scenario parser understanding `set-vars` and downstream test logic that reads `local_bundle_policy` / `remote_bundle_policy`.

**Integration role**
- Acts as a parameter-only fixture for a broader WebRTC interoperability test matrix.
- Likely paired with signaling/session-negotiation checks to verify behavior when peers advertise mismatched bundling strategies.

**Risks / edge cases**
- If variable names drift from expected keys in test harness code, this scenario silently loses effect.
- Asymmetric policy combinations can expose negotiation fallback bugs; failures may be environment-sensitive (stack/browser/version differences).
- Minimal file content means intent is implicit; misinterpretation is possible without companion scenario docs.

**Study notes**
- Treat this as a matrix cell in bundle-policy compatibility coverage.
- To understand expected outcome, inspect sibling scenarios and the validator that maps these vars into offer/answer constraints.

