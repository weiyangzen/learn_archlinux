# Research: sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/check/validate/scenarios/bundle_local_max_compat_remote_max_bundle/bundle_policy.scenario

Source group: `group-024064-eae6a2c9e52d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/check/validate/scenarios/bundle_local_max_compat_remote_max_bundle/bundle_policy.scenario`

**Purpose**
- Defines a minimal WebRTC validation scenario that sets endpoint bundle policies for a compatibility test case.
- Encodes the case: local peer uses `max-compat`, remote peer uses `max-bundle`.

**Important symbols / configuration**
- `set-vars`: scenario directive to assign test variables.
- `local_bundle_policy=max-compat`: local side should prefer compatibility behavior (typically less aggressive bundling).
- `remote_bundle_policy=max-bundle`: remote side should prefer full bundling behavior (single transport where possible).

**Dependencies**
- Scenario runner/parser that understands `set-vars` syntax.
- Downstream validation logic that consumes `local_bundle_policy` and `remote_bundle_policy` variables.
- WebRTC test harness in GStreamer `gst-examples/webrtc/check/validate`.

**Integration role**
- Serves as an input fixture for a specific policy-interop matrix point (`max-compat` vs `max-bundle`).
- Likely paired with other scenario files to cover bundle policy combinations systematically.

**Risks / edge cases**
- File is declarative and tiny; main risk is semantic drift if policy names or accepted values change in harness code.
- No assertions are present here; correctness depends entirely on external scenario execution and checks.
- If parser behavior changes (delimiter/format expectations), this scenario may silently stop applying variables.

**Study notes**
- Useful as a canonical example of variable-only scenario setup.
- To understand runtime effect, inspect where these vars are read in the validate framework and how bundle-policy outcomes are asserted.

