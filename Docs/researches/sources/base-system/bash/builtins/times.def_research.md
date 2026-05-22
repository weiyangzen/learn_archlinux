# times.def research

## Purpose
Implements `times` builtin to report accumulated user/system CPU times for shell and child processes.

## Important symbols and behavior
- `times_builtin`: no-argument command; rejects options via `no_options`.
- Preferred path uses `getrusage(RUSAGE_SELF/RUSAGE_CHILDREN)` with `print_timeval`.
- Fallback path uses `times(2)` with `struct tms` and `print_clock_t`.
- Minimal fallback prints zeros when neither interface exists.

## Dependencies
- Time/resource system interfaces selected by feature macros (`HAVE_GETRUSAGE`, `HAVE_TIMES`, etc.).
- Internal print helpers from shell common utilities.

## Integration role
- Diagnostics/observability builtin for script performance and process accounting.

## Risks
- Output precision and behavior differ by platform capabilities and compile-time detection.

## Study notes
- Cross-platform test snapshots should account for alternate code paths and formatting differences.
