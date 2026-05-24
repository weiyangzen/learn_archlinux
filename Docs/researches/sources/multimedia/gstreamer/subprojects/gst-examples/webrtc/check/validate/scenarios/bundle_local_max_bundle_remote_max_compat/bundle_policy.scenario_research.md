# Research: sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/check/validate/scenarios/bundle_local_max_bundle_remote_max_compat/bundle_policy.scenario

Source group: `group-024062-5f8c7575d94c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/check/validate/scenarios/bundle_local_max_bundle_remote_max_compat/bundle_policy.scenario`

**Purpose**
- Defines scenario variables for a WebRTC validation case where local and remote peers use different BUNDLE policies.
- Encodes a compatibility matrix point: `local=max-bundle` vs `remote=max-compat`.

**Important symbols / configuration**
- `set-vars`: Scenario directive to assign runtime variables for the validation framework.
- `local_bundle_policy=max-bundle`: Local endpoint is constrained to a single bundled transport group where possible.
- `remote_bundle_policy=max-compat`: Remote endpoint prefers compatibility behavior (typically less strict bundling assumptions than max-bundle).

**Dependencies**
- Depends on the surrounding GStreamer validate scenario engine that parses `set-vars`.
- Depends on other scenario scripts/templates in the same test case that consume `local_bundle_policy` and `remote_bundle_policy` variables (not shown in this snippet).

**Integration role**
- Acts as a parameterization fragment for the specific scenario directory `bundle_local_max_bundle_remote_max_compat`.
- Likely selected by automated WebRTC validation runs to test signaling/SDP negotiation behavior under asymmetric BUNDLE policy settings.

**Risks / edge cases**
- Minimal file content means behavior is entirely implicit in downstream consumers; misnamed variable keys would silently break intent if parser/consumer does not validate strictly.
- Asymmetric policy combinations can expose negotiation fallback issues (e.g., transport allocation mismatches) if handling logic assumes symmetric policy.

**Study notes**
- Treat this as data-only test configuration, not logic.
- To understand actual pass/fail criteria, inspect the scenario steps and the code path that maps these vars into peer connection configuration.

