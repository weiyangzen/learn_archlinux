# Research: sources/multimedia/gstreamer/subprojects/gst-devtools/validate/data/scenarios/includes/default-seek-flags.scenario

Source group: `group-023758-f8fa23d1e1c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-devtools/validate/data/scenarios/includes/default-seek-flags.scenario`

### Purpose
Defines reusable default seek behavior variables for GStreamer validate scenarios. This include file centralizes seek flag defaults so multiple scenario scripts can reference the same setting.

### Important symbols / configuration
- `set-vars`: Scenario directive used to define variables in the validate scenario context.
- `default_flags=accurate+flush`:
  - `accurate`: Prefer precise (non-keyframe-only) seeks when possible.
  - `flush`: Flush pipeline data during seek to reduce stale buffered output and speed transition to the new position.

### Dependencies
- Relies on the GStreamer validate scenario parser understanding:
  - include-file loading
  - variable substitution
  - seek flag token parsing (`accurate`, `flush`).
- Indirectly depends on pipeline/element seek support; flags may be ignored or partially supported by some elements.

### Integration role
Acts as a shared include for other scenario files that perform seeks and want consistent default flag semantics without duplicating literals.

### Risks / caveats
- `accurate` can increase seek latency/CPU cost on some formats.
- `flush` may cause brief discontinuities (expected) and can expose timing/state bugs in fragile pipelines.
- If downstream scenarios assume different defaults, this shared value can subtly change behavior across many tests.

### Study notes
- Treat as a policy file, not a test by itself.
- When diagnosing seek-related validate failures, check whether `default_flags` is inherited from this include.
- Compare behavior with alternative flags (e.g., key-unit seeks) when investigating performance vs. precision tradeoffs.

