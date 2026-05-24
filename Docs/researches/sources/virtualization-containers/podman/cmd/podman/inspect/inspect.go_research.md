# Research: sources/virtualization-containers/podman/cmd/podman/inspect/inspect.go

Source group: `group-034572-5f8c4ec272d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/cmd/podman/inspect/inspect.go`

**Purpose**
- Implements shared `podman inspect` command logic: flag wiring, option validation, dispatch to object-specific inspect backends, output formatting, and aggregated error behavior.
- Supports inspect targets across container/image/pod/network/volume/artifact plus `--type=all` fallback probing.

**Important symbols and configuration**
- `AddInspectFlagSet(cmd)`: binds CLI flags into `entities.InspectOptions`:
  - `--size/-s`
  - `--format/-f` (default `json`)
  - `--type/-t` (default `all`)
  - `--latest` via `validate.AddLatestFlag`.
- `Inspect(namesOrIDs, options)`: entrypoint; constructs inspector and runs.
- `newInspector(options)`: validates unsupported option combos:
  - image: disallow `--latest`, `--size`
  - pod: disallow `--size`.
- `inspector.inspect(...)`: main dispatcher by effective type (`tmpType`), including special `--latest` behavior when `--type=all` (forced to container path).
- Output path:
  - JSON/empty format => `utils.PrintGenericJSON(data)`
  - custom format => `report.New(...).Parse(...).Execute(data)` after `InspectNormalize`.
- `InspectNormalize(row, inspectType)`: template compatibility rewrites (`.Id` -> `.ID`, `.Src`/`.Dst`/`.ImageID`; image-specific `.Config.Healthcheck` -> `.HealthCheck`).

**Dependencies**
- CLI/runtime: `cobra`, `context`, `os`, `fmt`, `errors`, `regexp`, `strings`.
- Podman command stack:
  - `common` (type constants, completion)
  - `registry` (engine singletons)
  - `validate` (latest flag)
  - `utils` (JSON output)
  - `report` (templated output)
  - `entities` (options and engine interfaces).

**Integration role**
- Acts as a central inspect orchestrator in `cmd/podman`, abstracting engine-specific APIs behind a unified CLI UX.
- Bridges option parsing with domain engines (`ContainerEngine`, `ImageEngine`) and harmonizes output shape/templating behavior.

**Risks / edge cases**
- In `inspectAll`, network probe uses `NetworkInspect(ctx, namesOrIDs, ...)` instead of `[]string{name}` unlike other probes; this can inspect wrong scope/order for per-name loop.
- `inspectAll` appends `networkData[0]`/other `[0]` assuming non-empty success payloads; relies on backend guarantees.
- Multi-error behavior returns only first error and prints remaining to stderr; downstream automation only gets primary error object.
- `InspectNormalize` uses textual replacements; template rewrites may have unintended substitutions in unusual custom formats.

**Study notes**
- `--type=all` is intentionally “expensive” and does sequential per-name probing in order: container -> image -> volume -> network -> pod -> artifact.
- `--latest` only works for container semantics; code explicitly coerces `all` to container when latest is set.
- Comment explains `InspectNormalize` is exported temporarily to avoid duplication around `artifact inspect` behavior and can be revisited later.

