# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/source/identifier.go

Source group: `group-033630-f1e358c1341a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/source/identifier.go`

**Purpose**
- Defines the minimal source identifier contract used by BuildKit source handlers.
- Establishes shared sentinel errors for invalid input and unknown resources.

**Important symbols / configuration**
- `errInvalid`, `errNotFound`: package-level sentinel errors used for wrapped error classification.
- `type Identifier interface`:
  - `Scheme() string`: routing key to select the correct `Source` implementation.
  - `Capture(dest *provenance.Capture, pin string) error`: records provenance metadata for the resolved source plus optional pin.

**Dependencies**
- `github.com/moby/buildkit/solver/llbsolver/provenance`: provenance capture target type.
- `github.com/pkg/errors`: error creation/wrapping style used across package.

**Integration role**
- Serves as the bridge type between parsing (`manager.Identifier`) and runtime resolution (`manager.Resolve`).
- Enables source-specific provenance recording without manager-level knowledge of source internals.

**Risks**
- Interface is intentionally small; provenance correctness depends entirely on each concrete implementation of `Capture`.
- Reliance on wrapped sentinel errors means inconsistent wrapping by callers could weaken error matching.

**Study notes**
- Track where concrete `Identifier` implementations live to understand source-specific parsing and provenance behavior.
- Check how `errInvalid`/`errNotFound` are matched upstream (string vs error unwrapping).

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/source/manager.go`

**Purpose**
- Defines source plugin contracts (`Source`, `SourceInstance`) and a registry/router (`Manager`) that maps URI schemes to source handlers.
- Converts `pb.Op_Source` descriptors into typed `Identifier`s and then into executable `SourceInstance`s.

**Important symbols / configuration**
- `type Source`:
  - `Schemes() []string`: declares handled schemes.
  - `Identifier(...)`: parses scheme/ref/attrs/platform into a typed identifier.
  - `Resolve(...)`: turns identifier into a concrete source instance.
- `type SourceInstance`:
  - `CacheKey(...)`: computes cache key/pin/opts and completion flag.
  - `Snapshot(...)`: materializes immutable source snapshot.
- `type Manager`:
  - Fields: `mu sync.Mutex`, `schemes map[string]Source`.
  - `Register(src Source)`: installs handlers per scheme (last registration wins on duplicates).
  - `Identifier(op, platform)`: parses `op.Source.Identifier` via `strings.Cut("://")`, validates scheme, dispatches to source parser.
  - `Resolve(ctx, id, sessM, vtx)`: scheme-based source lookup and instance resolution.

**Dependencies**
- Core BuildKit subsystems:
  - `cache` (snapshot refs),
  - `session` (session manager),
  - `solver` and `solver/pb` (job context, vertices, source op/platform metadata).
- `github.com/pkg/errors` for wrapped errors.
- Standard `context`, `strings`, `sync`.

**Integration role**
- Central dispatch point for all source operations in BuildKit’s graph construction/execution path.
- Connects protobuf-encoded LLB source ops to source-specific logic and cacheable execution units.

**Risks**
- `Register` silently overwrites existing handlers for duplicate schemes; potential accidental shadowing.
- URI parsing requires exact `://` delimiter; malformed identifiers fail early with `errInvalid`.
- Locking uses a plain mutex for both reads/writes; correctness is clear, but read-heavy paths may contend.
- `Resolve` error path uses formatted string (not sentinel), reducing structured error handling consistency versus `Identifier`.

**Study notes**
- Inspect concrete `Source` implementations to see expected identifier formats and attr keys per scheme.
- Follow `CacheKey`/`Snapshot` call sites to understand caching guarantees and when `done` short-circuits work.
- Verify how `platform` is used by different sources; it is passed through at identifier-construction time only.

