# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/subrequests/convertllb/convertllb.go

Source group: `group-033594-085c7188db23`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/subrequests/convertllb/convertllb.go`

**Purpose**
- Defines the `frontend.convertllb` subrequest contract and serialization logic for returning converted LLB data from BuildKit frontend code.
- Packages conversion output (`Def`, `Metadata`, `Source`) into gateway `client.Result` metadata.

**Important symbols / configuration**
- `RequestConvertLLB = "frontend.convertllb"`: RPC name.
- `SubrequestConvertLLBDefinition`:
  - `Version: "0.1.0"`
  - `Type: subrequests.TypeRPC`
  - `Description: "Convert Dockerfile to LLB"`
  - Metadata key advertised: `"result.json"`.
- `Result` struct:
  - `Def map[digest.Digest]*pb.Op`
  - `Metadata map[digest.Digest]llb.OpMetadata`
  - `Source *pb.Source`
- `(*Result).ToResult()`:
  - Marshals full result (indented JSON) and stores under `result.json`.
  - Adds `version` metadata entry.
- `(*Result).MarshalJSON()`:
  - Custom JSON encoding that proto-JSON marshals protobuf fields (`pb.Op`, `pb.Source`) via `protojson.Marshal`.

**Dependencies**
- BuildKit packages: `llb`, `frontend/gateway/client`, `frontend/subrequests`, `solver/pb`.
- OCI digest key type: `github.com/opencontainers/go-digest`.
- Serialization: stdlib `encoding/json` + protobuf `protojson`.

**Integration role**
- Bridge between a frontend subrequest handler and generic gateway result transport.
- Ensures protobuf-heavy LLB structures are emitted as JSON-compatible payload in metadata, with explicit subrequest versioning for consumers.

**Risks / edge cases**
- `protojson.Marshal` can fail on invalid/nil protobuf messages (`*pb.Op`, `*pb.Source`), causing request failure.
- Map iteration order (`Def`, `Metadata`) is not stable; output key ordering in JSON objects may vary across runs.
- Payload can become large (`Def` map of ops), increasing metadata size and transfer/parsing cost.
- Version is duplicated in code (`SubrequestConvertLLBDefinition.Version` and emitted `version` meta); consumers must handle compatibility explicitly.

**Study notes**
- Check where `"frontend.convertllb"` is registered/handled to understand request inputs and lifecycle.
- Trace consumers of `result.json`/`version` metadata to confirm schema expectations and compatibility behavior.
- Compare with other BuildKit subrequests for consistent metadata conventions and error handling.

