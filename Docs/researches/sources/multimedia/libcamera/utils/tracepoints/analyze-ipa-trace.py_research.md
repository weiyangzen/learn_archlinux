# Research: sources/multimedia/libcamera/utils/tracepoints/analyze-ipa-trace.py

Source group: `group-025506-214e3ab27c0f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/libcamera/utils/tracepoints/analyze-ipa-trace.py`

### Purpose
Utility script for post-processing `libcamera` LTTng traces to measure IPA call durations. It extracts `ipa_call_begin`/`ipa_call_end` events, pairs them, computes per `pipeline:function` latency samples, then prints a small stats table (`min/max/mean/stddev` in nanoseconds).

### Important symbols / configuration
- `timestamps` (global): nested map `pipeline -> function -> stack[list of begin timestamps]`.
- `samples` (global): map `pipeline:function -> list[duration_ns]`.
- CLI arguments:
  - `trace_path` (positional): path to LTTng trace directory.
  - `-p/--pipeline`: optional filter on `payload_field['pipeline_name']`.
- Event fields assumed present:
  - `pipeline_name`
  - `function_name`
  - event names `libcamera:ipa_call_begin` and `libcamera:ipa_call_end`
  - `default_clock_snapshot.ns_from_origin` for timestamp.

### Dependencies
- `bt2` (Babeltrace 2 Python bindings) for iterating trace messages.
- Python stdlib: `argparse`, `statistics`, `sys`.
- Runtime dependency on traces containing expected libcamera tracepoint schema.

### Integration role
Located under `utils/tracepoints`, this is an analysis-side helper (not runtime camera pipeline code). It supports performance investigation/debugging of IPA call latency from recorded traces, likely used manually by developers during profiling/regression checks.

### Risks / edge cases
- Unmatched end events: `timestamps[pipeline][func].pop()` can raise if stack is empty/missing.
- Unmatched begin events are silently ignored at script end (no validation/report).
- `statistics.stdev(v)` raises for sample size `< 2`; single-call functions will fail.
- Uses internal type `bt2._EventMessageConst` (private-ish API surface; may be brittle across versions).
- No sorting of output rows; ordering depends on dict insertion/traversal.
- Global mutable state makes reuse/import less safe (fine for script usage).

### Study notes
- Timestamp stack per function implies support for nested/reentrant begin/end pairs.
- Units are nanoseconds from trace clock origin; printed values are raw ns.
- Output formatting computes column widths dynamically for a fixed 5-column table.
- If extending: add guardrails for missing pairs and small sample sets, plus optional percentile metrics.

