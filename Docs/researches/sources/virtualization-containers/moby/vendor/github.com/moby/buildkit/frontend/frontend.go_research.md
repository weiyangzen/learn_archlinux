# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/frontend.go

Source group: `group-033574-c9c325e61cc7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/frontend.go`

### Purpose
Defines the core frontend-facing contract used by BuildKit’s gateway/frontend pipeline. This file is mostly type/interface glue: it establishes how a frontend implementation receives solve inputs, calls into the LLB bridge, and returns typed results/attestations.

### Important symbols and configuration
- `KeySource = "source"`
  - Option key for gateway frontends to indicate the external frontend source.
- `KeyDevelDeprecated = "gateway-devel"`
  - Legacy/deprecated option key retained for compatibility.
- `type Result = result.Result[solver.ResultProxy]`
  - Generic alias fixing result payload type to `solver.ResultProxy`.
- `type Attestation = result.Attestation[solver.ResultProxy]`
  - Typed alias for attestations bound to same proxy type.
- `type Frontend interface`
  - Main contract:  
    `Solve(ctx, llb, exec, opt, inputs, sid, sm) (*Result, error)`
  - Inputs include runtime options (`opt`), pre-parsed definitions (`inputs`), session id (`sid`), and session manager (`sm`).
- `type FrontendLLBBridge interface`
  - Extends `sourceresolver.MetaResolver`.
  - Core methods:
    - `Solve(ctx, req, sid) (*Result, error)` for delegated LLB solve.
    - `Warn(ctx, dgst, msg, opts)` for structured warning reporting tied to digest.
- Type aliases to gateway client types:
  - `SolveRequest = gw.SolveRequest`
  - `CacheOptionsEntry = gw.CacheOptionsEntry`
  - `WarnOpts = gw.WarnOpts`

### Dependencies
- BuildKit internal packages: executor, session, solver, protobuf definition (`solver/pb`), typed result.
- Frontend gateway client (`frontend/gateway/client`) provides canonical request/options types.
- Source resolution via `client/llb/sourceresolver`.
- OCI digest type from `opencontainers/go-digest`.

### Integration role
Acts as a stable boundary layer between:
- Frontend implementations (e.g., Dockerfile or external gateway frontends),
- Solver/LLB execution infrastructure,
- Session/executor plumbing.
It centralizes the expected method signatures and typed aliases so frontend implementations and callers align without duplicating type wiring.

### Risks and caveats
- `opt map[string]string` is loosely typed and key-driven; typo/compatibility risk is high (not compile-time safe).
- Deprecated key (`KeyDevelDeprecated`) suggests compatibility surface that may linger and cause confusion.
- Heavy use of type aliases to external packages means upstream API changes can ripple through vendored integrations.
- `Warn` path depends on digest correctness; poor digest mapping could reduce warning traceability.

### Study notes
- Treat this file as API contract, not behavior implementation.
- To understand runtime behavior, follow:
  1. concrete `Frontend` implementations,
  2. `gw.SolveRequest` definition and usage,
  3. implementations of `FrontendLLBBridge` and warning emission flow.
- Good anchor points for deeper tracing: callers passing `KeySource`, and session lifecycle around `sid`/`session.Manager`.

