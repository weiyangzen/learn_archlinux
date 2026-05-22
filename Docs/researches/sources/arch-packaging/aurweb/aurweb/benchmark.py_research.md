# Research: `sources/arch-packaging/aurweb/aurweb/benchmark.py`

## Purpose
Minimal utility class for simple elapsed-time measurement.

## Important Symbols / Config
- `Benchmark.start()`: records current UTC timestamp (float seconds).
- `Benchmark.end()`: returns elapsed seconds since `start()` and resets `current` to `0.0`.
- `_timestamp()`: UTC now timestamp helper.

## Dependencies
- Standard library `datetime`.

## Integration Role
Generic helper potentially used for lightweight performance timing in internal workflows.

## Risks
- Low precision/robustness compared with monotonic clocks; susceptible to system clock adjustments.
- Reuse without calling `start()` semantics can create misleading timings.

## Study Notes
If used for sensitive metrics, consider replacing with `time.perf_counter()` semantics.
