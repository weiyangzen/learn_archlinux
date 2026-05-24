# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/subrequests/targets/targets.go

Source group: `group-033597-377a2042f019`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/subrequests/targets/targets.go`

**Purpose**
- Defines the BuildKit frontend subrequest contract for listing supported build targets (`frontend.targets`).
- Provides data structures and formatting helpers to return target info in both machine-readable (`result.json`) and human-readable (`result.txt`) forms.

**Important symbols / configuration**
- `const RequestTargets = "frontend.targets"`: stable request identifier.
- `SubrequestsTargetsDefinition` (`Version: "1.0.0"`, `TypeRPC`):
  - Declares subrequest metadata and output keys (`result.json`, `result.txt`).
- `type List`:
  - `Targets []Target`: main payload.
  - `Sources [][]byte`: included in JSON schema, not directly used by formatter here.
- `type Target`:
  - Fields include `Name`, `Default`, `Description`, `Base`, `Platform`, `Location *pb.Location`.
- `func (l List) ToResult()`:
  - Marshals `List` to pretty JSON.
  - Builds `result.txt` via `PrintTargets`.
  - Adds `version` metadata from definition.
- `func PrintTargets(dt []byte, w io.Writer)`:
  - Unmarshals JSON into `List`.
  - Prints tabular `TARGET` / `DESCRIPTION`.
  - Marks default target name as `(default)` or `<name> (default)`.

**Dependencies**
- BuildKit internals:
  - `frontend/gateway/client` for `client.Result`.
  - `frontend/subrequests` for request schema.
  - `solver/pb` for `pb.Location`.
- Stdlib:
  - `encoding/json`, `bytes`, `fmt`, `io`, `text/tabwriter`.

**Integration role**
- Acts as the serialization/presentation layer for a frontend RPC subrequest response.
- Bridges internal target discovery output into gateway metadata consumed by clients/UI/CLI tooling.

**Risks / caveats**
- `ToResult` round-trips through JSON (`MarshalIndent` then `Unmarshal` in `PrintTargets`), adding overhead and another failure point.
- `PrintTargets` only exposes target name + description; other fields (`Platform`, `Base`, `Location`) are omitted from text output.
- If a target has empty `Name` and is not `Default`, rendered name can be blank in `result.txt`.

**Study notes**
- This file is contract-centric: request identity/version + output schema are key compatibility points.
- `result.json` is the authoritative full payload; `result.txt` is a convenience projection.

