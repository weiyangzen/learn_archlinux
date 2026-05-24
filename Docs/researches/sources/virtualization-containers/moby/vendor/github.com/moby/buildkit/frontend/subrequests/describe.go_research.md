# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/subrequests/describe.go

Source group: `group-033593-859fb71d1c2f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/subrequests/describe.go`

**Purpose**
- Implements discovery of BuildKit frontend subrequest types (`frontend.subrequests.describe`) and formatting of that discovery output for humans.

**Important symbols / configuration**
- `const RequestSubrequestsDescribe = "frontend.subrequests.describe"`: canonical request ID.
- `var SubrequestsDescribeDefinition Request`: self-description for this subrequest (`Version: "1.0.0"`, `Type: TypeRPC`, metadata keys `result.json` / `result.txt`).
- `Describe(ctx, c client.Client) ([]Request, error)`:
  - Checks gateway capability: `gwpb.CapFrontendCaps`.
  - Calls `c.Solve(...)` with:
    - `Frontend: "dockerfile.v0"`
    - `FrontendOpt["requestid"] = RequestSubrequestsDescribe`
    - `FrontendOpt["frontend.caps"] = "moby.buildkit.frontend.subrequests"`
  - Reads `res.Metadata["result.json"]`, unmarshals into `[]Request`.
  - Normalizes capability errors to `UnsupportedSubrequestError`.
- `PrintDescribe(dt []byte, w io.Writer) error`:
  - Parses JSON `[]Request`.
  - Emits tabular text: `NAME VERSION DESCRIPTION`.
  - Removes `frontend.` prefix for display only.

**Dependencies**
- BuildKit gateway client/protobuf: `frontend/gateway/client`, `frontend/gateway/pb`.
- BuildKit error definitions: `solver/errdefs`.
- Stdlib: `context`, `encoding/json`, `io`, `strings`, `text/tabwriter`, `fmt`.
- Error wrapping/type matching: `github.com/pkg/errors`.

**Integration role**
- Acts as client-side adapter for a frontend RPC-like discovery call.
- Bridges raw solve metadata (`result.json`) into typed `Request` objects.
- Provides CLI/log-friendly renderer (`PrintDescribe`) for the same payload.

**Risks / edge cases**
- Hard dependency on metadata key `result.json`; missing key is fatal.
- Coupling to `dockerfile.v0` frontend and specific `frontend.caps` value.
- Capability mismatch behavior depends on upstream error typing (`errors.As` checks).
- `PrintDescribe` assumes valid JSON schema matching `Request`.

**Study notes**
- This file defines both protocol identity and invocation shape; compare with other subrequest implementations to confirm shared conventions (`requestid`, metadata keys).
- Error normalization pattern is important for UX consistency across unsupported-feature scenarios.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/subrequests/types.go`

**Purpose**
- Defines the JSON-serializable data model for subrequest discovery and metadata exchange.

**Important symbols / configuration**
- `type Request`:
  - Core fields: `Name`, `Version`, `Type`, `Description`.
  - Structured extension points: `Opts`, `Inputs`, `Metadata`, `Refs` as `[]Named`.
- `type Named`:
  - Pair `{Name, Description}` used across option/input/metadata/ref lists.
- `type RequestType string` and `const TypeRPC RequestType = "rpc"`:
  - Minimal request kind taxonomy currently represented here.

**Dependencies**
- No imports; pure type declarations with JSON tags.

**Integration role**
- Shared contract between producer (frontend responding with `result.json`) and consumer (`Describe`/`PrintDescribe`).
- Enables stable schema for machine parsing and text rendering across BuildKit subrequest tooling.

**Risks / edge cases**
- Schema evolution risk: added/changed fields must preserve JSON compatibility.
- `RequestType` currently has one constant (`rpc`); callers should not assume exclusivity long-term.
- No validation methods in-model; correctness relies on upstream producers/consumers.

**Study notes**
- This file is the canonical shape for discovery payloads; audit any other package that marshals/unmarshals `Request` to track compatibility boundaries.
- Useful anchor for versioning analysis: per-request `Version` exists in data, but no enforcement logic appears in these types.

