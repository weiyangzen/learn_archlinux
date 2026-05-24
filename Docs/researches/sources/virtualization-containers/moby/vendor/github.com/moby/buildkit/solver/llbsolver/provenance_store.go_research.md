# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/provenance_store.go

Source group: `group-033615-96c94c3988bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/bridge.go`
- **Purpose:** Implements `llbBridge`, the core bridge between frontend/gateway requests and solver execution, including source metadata resolution, cache importer wiring, entitlement checks, and executor access.
- **Important symbols/configuration:** `llbBridge.loadResult`, `ResolveSourceMetadata`, `Run`/`Exec`, `policy(...)`, `loadExecutor`, `newLazyCacheManager`, `cmKey`; builder-scoped values are consumed via `loadEntitlements` and `loadSourcePolicy`.
- **Dependencies:** Uses worker resolution (`worker.Worker`), session manager, source policy engine, progress reporting, remote cache importer funcs, and LLB loader (`Load(...)` in `vertex.go`).
- **Integration role:** Entry point for frontend `Solve` paths and policy-aware source resolution; composes `Load(...)` options (`WithCacheSources`, `NormalizeRuntimePlatforms`, `ValidateEntitlements`, `WithValidateCaps`) before calling `builder.Build`.
- **Risks:** Lazy cache managers resolve in background goroutines and `wait()` is unbounded; cache importer errors are logged and deferred until first real use; policy-driven source rewrites depend on consistent source identity/attrs checks.
- **Study notes:** Read alongside `policy.go` and `vertex.go`; `loadResult` is where policy, entitlements, cache sources, and graph loading converge.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/entitlements.go`
- **Purpose:** Provides entitlement filtering/aggregation helpers for jobs.
- **Important symbols/configuration:** `keyEntitlements`, `supportedEntitlements`, `loadEntitlements`.
- **Dependencies:** `solver.Builder.EachValue`, `entitlements.Set` merge semantics.
- **Integration role:** `solver.go` writes whitelist into job values; `bridge.go` and `vertex.go` read and enforce it for exec/network/security/device access.
- **Risks:** Unsupported entitlement strings are silently dropped; type assertion failures from builder values hard-fail solve.
- **Study notes:** Short but critical for security boundaries; pair with `ValidateEntitlements(...)` in `vertex.go`.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/export.go`
- **Purpose:** Handles exporter execution flow, session-provided exporters, cache export, and inline cache generation.
- **Important symbols/configuration:** `getSessionExporters`, `runExporters`, `runCacheExporters`, `runInlineCacheExporter`, `splitCacheExporters`, `inlineCache`, `withDescHandlerCacheOpts`.
- **Dependencies:** `exporter.ExporterInstance`, remote cache exporters, session gRPC exporter API, progress/tracing, result conversion utilities.
- **Integration role:** Called from `Solver.Solve` after refs are materialized; produces exporter response metadata and finalize callbacks, then runs finalization/cache export in parallel.
- **Risks:** `IgnoreError` on cache exporters can hide cache publication failures; inline cache creation is serialized by mutex (intentional but throughput-limiting); descriptor handler context plumbing is subtle and easy to break.
- **Study notes:** Focus on two phases: export (`Export`) then `Finalize`; cache export path reuses produced blobs through shared leases from `solver.go`.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/history.go`
- **Purpose:** Records build history lifecycle (start/complete), logs, provenance attestations, output descriptors, errors, and trace blobs.
- **Important symbols/configuration:** `recordBuildHistory`, `makeProvenance`, `attrs` defaults (`mode=max`, `capture-usage=true`), `history.ImportStatus`, `AcquireFinalizer`.
- **Dependencies:** Control API history queue, attestation parsing, provenance creator, tracing recorder, job status stream.
- **Integration role:** `Solver.Solve` wraps non-internal builds with this recorder closure; completion path enriches history with exporter outputs, logs, descriptors, errors, and optional OTLP trace.
- **Risks:** Many async branches under timeout; partial history data possible when sub-steps fail; trace persistence is best-effort and decoupled via goroutine.
- **Study notes:** This file is observability glue; useful to map user-visible build history fields back to runtime data sources.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/policy.go`
- **Purpose:** Implements source policy evaluation, including optional interactive verification via policy session RPC.
- **Important symbols/configuration:** `SourcePolicyEvaluator`, `policyEvaluator.evaluate`, `validateSourcePolicy`, `loadSourcePolicy`, `loadSourcePolicySession`, `mapsEqual`, platform/checksum conversion helpers.
- **Dependencies:** `sourcepolicy.Engine`, gateway policy session client, source metadata resolver, protobuf policy/session messages.
- **Integration role:** Used in two places: pre-load source-op checks in `vertex.go/loadLLB` and metadata resolution gatekeeping in `bridge.go`.
- **Risks:** Recursive/iterative policy exchanges capped by `max` (10) to avoid loops; `CONVERT` mutates source op and triggers reevaluation; strict attr matching may reject benign policy-side normalization.
- **Study notes:** Key behavior is “policy may request metadata, then decide allow/deny/convert”; read with `resolveSourceMetadata` in `bridge.go`.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/provenance.go`
- **Purpose:** Captures build provenance from executed graph/results and produces SLSA predicates (v1 or v0.2 conversion).
- **Important symbols/configuration:** `provenanceBridge`, `captureProvenance`, `NewProvenanceCreator`, `scrubMinRequest`, `Predicate`, `addProvenanceToResult`, `getProvenance`.
- **Dependencies:** LLB ops provenance providers (`SourceOp`, `ExecOp`, `BuildOp`), exporter metadata/platforms, worker refs/remotes, provenance type model.
- **Integration role:** `provenanceBridge` wraps solve calls to collect image sources and nested solve context; final `Result` includes provenance captures, later used by history/export paths.
- **Risks:** Provenance completeness differs by mode (`min` scrubs args/secrets/ssh, `max` performs deeper layer mapping); nested bridge/result matching relies on ref IDs; unsupported provenance types hard-fail.
- **Study notes:** Follow data flow: `resultProxy.Result` captures raw provenance, then `addProvenanceToResult` merges/transforms it with request context and image source normalization.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/provenance_store.go`
- **Purpose:** Stores request-level provenance keyed by LLB definition head digest so frontend inputs can inherit provenance context.
- **Important symbols/configuration:** `provenanceStore.register/lookup/unregister`, `definitionHeadDigest`, bridge helpers `registerProvenanceRefs`, `inputProvenance`, `rootRequestProvenance`.
- **Dependencies:** `identity.NewID`, protobuf `pb.Definition` parsing, provenance request cloning/equality.
- **Integration role:** During solve, refs are registered and later released; subsequent input definitions can recover matching request provenance for nested provenance trees.
- **Risks:** Digest keying uses only head input digest and requires structural equivalence checks; parse errors in definition head disable lookup.
- **Study notes:** This is cross-build provenance correlation state, not artifact provenance capture itself.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/result.go`
- **Purpose:** Defines solver-facing `Result` wrapper and lazy, deduplicated evaluation proxy (`resultProxy`) for definition-backed solves.
- **Important symbols/configuration:** `resultProxy.Result`, `Release`, `wrapError`, `loadResult`, `workerRefResolver`.
- **Dependencies:** flightcontrol group for single-flight execution, llb exec error type handling, provenance capture.
- **Integration role:** Used by `provenanceBridge.Solve` for direct-definition requests; bridges raw solver execution into frontend result proxy semantics.
- **Risks:** Released-state races are guarded but still produce runtime errors if accessed after release; on failure paths, borrowed error refs must be released correctly.
- **Study notes:** `wrapError` enriches vertex errors with source locations from definition source maps, important for UX/debugging.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/solver.go`
- **Purpose:** Top-level orchestrator for BuildKit LLB solve lifecycle: job setup, frontend/gateway execution, provenance, export/cache export, leases, and status.
- **Important symbols/configuration:** `Solver` struct, `New`, `Solve`, `Status`, `bridge`, `inBuilderContext`, `notifyStarted`; job keys include entitlements, source policy/session, compatibility version.
- **Dependencies:** core solver engine, worker controller, session manager, history queue, resource sampler, exporter and cache exporter flows.
- **Integration role:** Central coordinator connecting all other files in this group; controls ordering from request normalization through result export and response assembly.
- **Risks:** Complex deferred cleanup/finalization ordering; metadata merging rules (`frontend.*`, `cache.*`) can overwrite keys; forwarding/history timing constraints are explicitly managed.
- **Study notes:** Best entry file for understanding end-to-end control flow; then drill into `bridge.go`, `export.go`, `history.go`, `provenance.go`.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/vertex.go`
- **Purpose:** Parses LLB definitions into solver vertices/edges with validation, normalization, entitlement checks, policy checks, and digest recomputation after mutations.
- **Important symbols/configuration:** `Load`, `loadLLB`, `newVertex`, `WithValidateCaps`, `WithCacheSources`, `NormalizeRuntimePlatforms`, `ValidateEntitlements`, `detectPrunedCacheID`.
- **Dependencies:** protobuf ops, op validator (`opsutils.Validate`), platform normalization, CDI manager for device filtering, source policy evaluator.
- **Integration role:** Called by `bridge.loadResult` to transform `pb.Definition` into executable graph edge for `builder.Build`.
- **Risks:** Mutating source ops (policy convert) requires digest recomputation correctness; strict structural validity checks reject malformed graphs (`<2` vertices, missing final input); device entitlement aliasing/autogrant logic is security-sensitive.
- **Study notes:** `loadLLB` pipeline is: parse ops -> policy evaluate sources -> recompute digests -> build vertex graph recursively -> return final edge index.

