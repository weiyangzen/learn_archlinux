# Research: sources/desktop/qtbase/tests/manual/corelib/time/CMakeLists.txt

Source group: `group-017076-b9414e0c136c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/manual/corelib/time/CMakeLists.txt`

### Purpose
Registers manual time-related test content under this directory by delegating build/test inclusion to a subdirectory.

### Important symbols/configuration
- `add_subdirectory(zonechange)`: the only active directive; includes the `zonechange` manual test target(s) in this scope.

### Dependencies
- CMake (Qt build system context).
- Presence of a `zonechange/` directory with its own build script.

### Integration role
Acts as a thin routing layer in QtBase manual tests: this folder itself defines no targets, but ensures `zonechange` participates in the manual test tree.

### Risks
- If `zonechange/` is missing or misconfigured, configuration fails here.
- No local guards/conditions; inclusion is unconditional.

### Study notes
- Real behavior is in `zonechange` subtree; this file is primarily structural.

---

## FILE: `sources/desktop/qtbase/tests/manual/corelib/time/foreachzone`

### Purpose
Utility shell script to execute an arbitrary command repeatedly across all detected system time zones by setting `TZ` per zone entry.

### Important symbols/configuration
- `DIR=/usr/share/zoneinfo` fallback to `/usr/lib/zoneinfo`.
- `find ... -prune` excludes `posix/` and `right/` duplicate trees.
- Includes both regular files and symlinks (`-type f -o -type l`).
- Validates candidate entries via:
  - `file -L "$f" | grep -wq 'timezone data .*, version'`
- Per-zone execution:
  - `( export TZ=${f#*/zoneinfo/}; eval "$@" )`
  - Runs in subshell to isolate environment/cwd changes.

### Dependencies
- POSIX shell (`/bin/sh`), `find`, `file`, `grep`.
- System zoneinfo database under expected paths.
- Command arguments passed by caller (often test invocations).

### Integration role
Manual test helper for broad timezone coverage (example in comments: running date tests for every zone). Useful for catching timezone-sensitive behavior in Qt corelib time/date tests.

### Risks
- Uses `eval "$@"`: shell-injection risk if arguments are untrusted.
- `while read f` lacks `-r`; uncommon path edge cases may misparse.
- `file` output format is assumed; platform/version differences could affect matching.
- Potentially very slow when command is expensive and zone list is large.

### Study notes
- Commented filter can exclude top-level symlink entries if needed.
- To skip all symlinks, adjust validation path as noted in script comment.
- Best treated as a developer/manual stress tool, not a deterministic CI primitive.

