# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/subrequests/lint/lint.go

Source group: `group-033595-92e87a3fb389`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/subrequests/lint/lint.go`

**Purpose**
- Implements BuildKit’s `frontend.lint` subrequest payload model and formatting pipeline.
- Collects lint warnings + source mappings, serializes them to metadata (`result.json`, `result.txt`, `result.statuscode`), and renders human-readable diagnostics with source ranges.

**Important symbols / configuration**
- `RequestLint = "frontend.lint"` and `SubrequestLintDefinition`:
  - Declares RPC subrequest contract (`Version: 1.0.0`) and expected output metadata keys.
- `type Warning`:
  - Lint diagnostic unit (`RuleName`, `Detail`, optional `URL`, `Location`).
  - `PrintTo(...)` prints a warning and source excerpt via `errdefs.Source`.
- `type BuildError`:
  - Represents build failure info for lint output (`Message`, `Location`).
- `type LintResults`:
  - Aggregates `Warnings`, deduplicated `Sources`, optional `Error`.
  - Core methods:
    - `AddSource(...)`: dedupe by filename/language/data.
    - `AddWarning(...)`: converts parser ranges to protobuf ranges.
    - `ToResult(...)`: emits BuildKit `client.Result` metadata + status code.
    - `PrintTo(...)`: validates and sorts warnings, then prints.
    - `PrintErrorTo(...)`: prints build error in warning-like source format.
- `SourceInfoMap` callback:
  - Optional source-rewrite hook before display/serialization output.

**Dependencies**
- BuildKit internals: `client/llb`, Dockerfile `parser`, gateway `client`, `subrequests`, `errdefs`, protobuf `pb`.
- Standard libs: `bytes`, `encoding/json`, `fmt`, `io`, `sort`.
- `github.com/pkg/errors` for formatted validation errors.

**Integration role**
- Sits at the lint frontend boundary: transforms lint engine findings into stable subrequest artifacts consumed by clients/CI tooling.
- Bridges parser locations (`parser.Range`) to protobuf diagnostic locations (`pb.Location` / `pb.Range`) and downstream source pretty-printing (`errdefs.Source.Print`).

**Risks / edge cases**
- `Warning.PrintTo` dereferences `w.Location` without nil guard; malformed inputs can panic.
- `PrintErrorTo` indexes `results.Sources[results.Error.Location.SourceIndex]` without bounds checks; malformed data can panic.
- `validateWarnings` checks `warning.Location.SourceIndex > 0` before nil-source check, so index `0` nil entry is not validated.
- Sorting comparator only keys by filename and first range line (plus partial fallbacks); equal-line ties may produce non-deterministic order with `sort.Slice`.
- `sourceInfoEqual` ignores `Definition`; dedupe may merge distinct source definitions with same filename/language/data.

**Study notes**
- Treat this file as the lint result contract layer, not lint-rule logic.
- To trace full lint flow, follow:
  1. where `LintResults` is populated,
  2. where `frontend.lint` subrequests are dispatched/handled,
  3. who consumes `result.statuscode` and `result.txt/json`.
- Good hardening targets: nil/bounds guards around `Location` and `SourceIndex`, plus stricter validation parity between warnings and errors.

