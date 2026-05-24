# Research: sources/virtualization-containers/podman/vendor/golang.org/x/tools/cover/profile.go

Source group: `group-035901-556c8cda19db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/tools/cover/profile.go`

### Purpose
Parses Go coverage profile text (`go test -coverprofile`) into structured per-file data, deduplicates/merges block samples, and converts block coordinates into byte-offset boundaries for source highlighting (e.g., HTML heatmaps).

### Important symbols and configuration
- `type Profile`: coverage for one source file (`FileName`, `Mode`, `Blocks`).
- `type ProfileBlock`: one covered region with start/end line+column, statement count (`NumStmt`), execution count (`Count`).
- `ParseProfiles(fileName string)`: file-based entrypoint.
- `ParseProfilesFromReader(rd io.Reader)`: core parser.
  - Expects first line: `mode: set|count|atomic`.
  - Parses subsequent lines via `parseLine`.
  - Groups by filename, sorts blocks by start, merges identical block ranges.
  - Merge rule:
    - `set` mode: bitwise OR count (`|=`).
    - others (`count`, `atomic`): sum counts.
- `parseLine` + `seekBack`: high-performance manual parser replacing regex; parses fields from right-to-left and validates non-negative ints and non-empty filename.
- `Profile.Boundaries(src []byte)`: maps line/column block ranges to byte offsets and computes normalized intensity (`Norm`) for starts.
  - Uses log scaling (`math.Log`) against max count.
  - Special-case `max <= 1`: fixed `Norm=0.8` for set-like heatmap behavior.

### Dependencies
- Stdlib only: `bufio`, `errors`, `fmt`, `io`, `math`, `os`, `sort`, `strconv`, `strings`.
- No project-local dependencies in this file.

### Integration role
- Vendor copy of `golang.org/x/tools/cover` used by tooling that reads/visualizes coverage.
- Provides foundational parsing and boundary ordering guarantees likely consumed by higher-level report/render code (outside this file).

### Risks and edge cases
- Strict format expectations: malformed mode line or profile rows fail fast.
- Duplicate block merge enforces identical `NumStmt`; mismatch errors out.
- Column tracking in `Boundaries` starts at `col := 2` with explicit TODO (`Why is this 2?`), signaling potential historical quirk/off-by-one sensitivity.
- Boundary scan stops when either source or block list ends; malformed coordinates beyond source length may drop expected boundaries.
- Sorting by original `Index` for same-offset boundaries is intentional; changing this can break nested/open-close span ordering.

### Study notes
- Parsing strategy is optimized for speed (manual backward field extraction instead of regex).
- Two-phase normalization model:
  - structural merge (by coordinate),
  - visual scaling (log-based heatmap intensity).
- If extending behavior, preserve:
  - merge semantics by mode,
  - stable boundary ordering at identical offsets,
  - strict non-negative integer validation.

