# Research: sources/base-system/btrfs-progs/tests/scan-results.sh

## Purpose
Post-run log scanner for common failure signatures in test result text files.

## Important symbols/config
- `scan_log()` tracks last `=== START TEST` marker and flags matching patterns:
- assertion failures,
- sanitizer runtime errors/leaks,
- command-not-found,
- extent buffer leak messages.
- Exit code reflects whether any signature was found.
- Optional positional arg scans a single log; otherwise scans `*.txt` in cwd.

## Dependencies
- Shell pattern matching and readable log files.

## Integration role
Lightweight triage helper to quickly identify serious regressions from bulky logs.

## Risks
- Pattern-based detection can miss novel failure formats or produce false positives on unrelated text.

## Study notes
- Designed for convenience; not a replacement for full log review.
