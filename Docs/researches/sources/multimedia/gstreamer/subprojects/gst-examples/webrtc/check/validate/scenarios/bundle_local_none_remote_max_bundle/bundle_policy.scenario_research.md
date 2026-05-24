# Research: sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/check/validate/scenarios/bundle_local_none_remote_max_bundle/bundle_policy.scenario

Source group: `group-024067-67ca071762db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/check/validate/scenarios/bundle_local_none_remote_max_bundle/bundle_policy.scenario`

**Purpose**
- Defines scenario variables for a WebRTC validation case where local and remote peers use different BUNDLE policies.

**Important symbols / configuration**
- `set-vars`: Scenario directive to assign runtime variables.
- `local_bundle_policy=none`: Local side does not bundle media on a single transport (expects separate transports/m-lines behavior).
- `remote_bundle_policy=max-bundle`: Remote side prefers maximum bundling (single transport for all bundled media).

**Dependencies**
- Consumed by the GStreamer validate scenario runner for WebRTC example tests.
- Depends on surrounding scenario/test harness logic that reads `local_bundle_policy` and `remote_bundle_policy` and applies them to peer connection setup.

**Integration role**
- Serves as a minimal parameter file used by the `bundle_local_none_remote_max_bundle` scenario variant.
- Likely paired with additional scenario steps elsewhere that execute offer/answer exchange and assert negotiation outcomes under this policy mismatch.

**Risks / edge cases**
- Policy asymmetry (`none` vs `max-bundle`) can expose negotiation incompatibilities or fallback bugs.
- If harness defaults are unclear, missing explicit assertions in companion files could let regressions pass silently.
- Very small file: correctness fully depends on external scenario framework interpreting variable names exactly.

**Study notes**
- Verify where these vars are consumed (search for `local_bundle_policy` / `remote_bundle_policy`) to confirm mapping to API options.
- Cross-check sibling scenario directories to understand expected pass/fail behavior for other policy combinations.
- Confirm whether this scenario expects successful interop with downgraded bundling or a specific validation failure path.

