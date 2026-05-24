# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/client/diskusage.go

Source group: `group-033546-39bfdb766f76`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/client/build.go`
- **Purpose**: Implements gateway-based builds (`Client.Build`) on top of generic `solve`, wiring worker metadata, frontend attrs, and a build-scoped gateway client.
- **Important symbols/config**
  - `Client.Build(...)`: resets `opt.Frontend`, defaults `product` to `apicaps.ExportedProduct`, lists workers, creates gateway callback.
  - `gatewayClientForBuild`: wrapper around `gatewayapi.LLBBridgeClient` that injects build ID into outgoing gRPC metadata.
  - Capability-gated methods: `ReadDir`, `StatFile`, `Evaluate`, `Inputs`, container/exec methods check `apicaps.CapSet`.
  - `Evaluate` fallback: if `CapGatewayEvaluate` missing but `CapStatFile` exists, probes with `StatFile`.
- **Dependencies**
  - `grpcclient.New(...)` gateway frontend client.
  - `buildid.AppendToOutgoingContext` for request scoping.
  - `ListWorkers`, `session.Session`, `apicaps`.
- **Integration role**: Bridge between high-level client solve flow and frontend gateway execution callback, ensuring per-build RPC routing and feature compatibility.
- **Risks**
  - `feOpts` map is mutated via `maps.Copy`; shared map reuse by caller can cause unintended side effects.
  - `statusChan` is always closed by defer; callers must not reuse or close it.
  - Capability checks are partial compatibility shims; behavior differs by daemon version.
- **Study notes**
  - Track how `runGateway` in `solve.go` executes concurrently with controller `Solve`.
  - Compare `Evaluate` fallback semantics with consumers expecting real evaluation results.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/client/client.go`
- **Purpose**: Core client construction, transport setup, TLS/auth, tracing, dialer resolution, and connection lifecycle utilities.
- **Important symbols/config**
  - `New(ctx, address, opts...)`: builds gRPC dial options, credentials, authority, interceptors, optional tracing handlers.
  - Option types: `WithContextDialer`, `WithCredentials`, `WithServerConfig`, `WithServerConfigSystem`, `WithTracerProvider`, `WithTracerDelegate`, `WithSessionDialer`, `WithGRPCDialOption`.
  - `Wait(ctx)`: polls `Info`, tolerates `Unimplemented` for older BuildKit.
  - `loadCredentials`: builds `tls.Config` (root CAs, optional mTLS cert/key, server name).
- **Dependencies**
  - BuildKit control/content APIs, connhelper, grpc hijack dialer.
  - OTel (`otelgrpc`, OTLP exporter), grpc error interceptors.
- **Integration role**: Foundational bootstrap for all other client operations (`ControlClient`, `ContentClient`, session dialing).
- **Risks**
  - Default is insecure transport when no credentials provided.
  - `setupDelegatedTracing` intentionally swallows exporter init errors (returns `nil` on error), making tracing failures silent.
  - Authority selection and TLS serverName coupling can misconfigure custom endpoints.
- **Study notes**
  - Verify which callers rely on `sessionDialer` override vs default hijack.
  - Review option merge order for credentials/tracing when multiple opts passed.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/client/diskusage.go`
- **Purpose**: Calls `Control.DiskUsage` and maps API records to client `UsageInfo`.
- **Important symbols/config**
  - `Client.DiskUsage(ctx, opts...)`
  - `DiskUsageOption`, `DiskUsageInfo` (`Filter`, `AgeLimit`)
  - `WithAgeLimit(duration)`
  - Sort order: ascending by `Size`, then `ID`.
- **Dependencies**
  - `controlapi.DiskUsageRequest`
  - Go 1.21+ helpers `cmp`, `slices`.
- **Integration role**: Read-only cache/storage introspection, shared schema with prune flows.
- **Risks**
  - Sorted ascending may surprise UIs expecting largest-first.
  - `AgeLimit` cast to `int64` duration units; interpretation depends on server API contract.
- **Study notes**
  - Compare `UsageRecordType` values with prune/list behavior for consistent filtering.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/client/exporters.go`
- **Purpose**: Defines exporter type constants used in solve/export config.
- **Important symbols/config**
  - `ExporterImage`, `ExporterLocal`, `ExporterTar`, `ExporterOCI`, `ExporterDocker`.
- **Dependencies**: None beyond string matching elsewhere.
- **Integration role**: Shared canonical type keys for `SolveOpt.Exports`.
- **Risks**
  - Raw string constants mean typos in external callers are only caught at runtime.
- **Study notes**
  - Cross-check with server-supported exporter list for version compatibility.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/client/filter.go`
- **Purpose**: Reusable filter option type across multiple APIs.
- **Important symbols/config**
  - `type Filter []string`
  - `WithFilter(f []string) Filter`
  - Implements `SetDiskUsageOption`, `SetPruneOption`, `SetListWorkersOption`.
- **Dependencies**: Option interfaces from disk/prune/workers modules.
- **Integration role**: Unifies filter wiring for three client operations.
- **Risks**
  - Shared slice reference: caller mutation after passing can affect request content.
- **Study notes**
  - Consider whether defensive cloning is needed for safer API ergonomics.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/client/graph.go`
- **Purpose**: Declares public progress/result data model for solve/build status.
- **Important symbols/config**
  - Graph entities: `Vertex`, `VertexStatus`, `VertexLog`, `VertexWarning`.
  - Top-level: `SolveStatus`, `SolveResponse{ExporterResponse map[string]string}`.
- **Dependencies**
  - `solver/pb` for progress/source metadata.
  - OCI digest type.
- **Integration role**: Contract consumed by status streaming (`status.go`, `solve.go`) and users rendering progress.
- **Risks**
  - `ExporterResponse` is stringly-typed key/value protocol; schema depends on exporter conventions.
- **Study notes**
  - Map key usage (`cache.manifest`, image descriptor/name keys) is handled later in `solve.go`.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/client/info.go`
- **Purpose**: Fetches daemon info and maps version/CDI device structures from API types.
- **Important symbols/config**
  - `Client.Info(ctx)` -> `Info{BuildkitVersion}`
  - Mappers: `fromAPIBuildkitVersion`, `fromAPICDIDevices`.
- **Dependencies**
  - `controlapi.Info`, `apitypes.BuildkitVersion`, `apitypes.CDIDevice`.
- **Integration role**: Capability/version visibility for clients; reused by worker listing conversions.
- **Risks**
  - Only exposes buildkit version in `Info`; additional server fields (if any) are not surfaced here.
- **Study notes**
  - CDI mapping suggests GPU/device orchestration features; inspect where `CDIDevice` is consumed.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/client/prune.go`
- **Purpose**: Runs streaming prune RPC and emits removed records via channel.
- **Important symbols/config**
  - `Client.Prune(ctx, ch, opts...)`
  - `PruneInfo`: `All`, `Filter`, `KeepDuration`, storage bounds (`ReservedSpace`, `MaxUsedSpace`, `MinFreeSpace`)
  - Options: `PruneAll`, `WithKeepOpt(...)`.
- **Dependencies**
  - `controlapi.Prune` streaming API.
  - `UsageInfo` shared with disk usage.
- **Integration role**: Active GC/cleanup endpoint with progress reporting.
- **Risks**
  - If `ch` is unbuffered/slow and receiver stalls, prune loop blocks.
  - Channel is not closed by this method; lifecycle managed by caller.
- **Study notes**
  - Compare prune filter syntax and semantics with disk usage/list workers `Filter`.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/client/solve.go`
- **Purpose**: Main build execution pipeline for LLB solve and frontend/gateway solve, including sessions, sync mounts, exports, cache import/export, status streaming, and post-export OCI index updates.
- **Important symbols/config**
  - `SolveOpt`: central configuration surface (exports, mounts, caches, frontend attrs/inputs, session attachables, entitlements, source policy, ref).
  - `Client.Solve(...)` validation: exactly one of `def` or `opt.Frontend`.
  - Internal `solve(...)`: orchestrates errgroup goroutines for session run, solve RPC, optional gateway callback, status stream.
  - `prepareSyncedFiles`: discovers/filters local mounts, resets UID/GID to 0.
  - `parseCacheOptions`: validates and materializes cache entries, local content stores, frontend cache-import attrs.
  - Post-processing of `ExporterResponse`: updates `index.json` for cache/image manifests.
- **Dependencies**
  - BuildKit control API, LLB/pb, session/filesync/content attachables.
  - Containerd local content store, OCI index helpers, OTel tracing context.
  - `errgroup`, filesystem utilities.
- **Integration role**: Central execution path used directly by users and indirectly by `Build` gateway mode.
- **Risks**
  - Concurrency complexity: multiple contexts (`ctx`, `solveCtx`, `statusContext`) and cancellation paths can be subtle.
  - `statusChan` closed by caller-facing methods; senders must not outlive closure.
  - Export/cache behavior depends on string keys and attrs (`dest/src/ref/tag/digest`), easy to misconfigure.
  - `prepareSyncedFiles` only enables local mounts present in LLB sources; missing mount names hard-fail.
- **Study notes**
  - Read with a sequence diagram: session setup -> solve request -> status stream -> cleanup/index updates.
  - Pay attention to gateway callback failure fallback (wait up to 5s for solve failure propagation).

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/client/status.go`
- **Purpose**: Converts between protobuf status messages and client graph structs; chunks marshaled logs to control payload size.
- **Important symbols/config**
  - `NewSolveStatus(resp)` mapping from `controlapi.StatusResponse`.
  - `(*SolveStatus).Marshal()` splits output when logs exceed ~1 MiB (`emptyLogVertexSize` + log bytes accounting).
  - Helpers: digest and timestamp conversion functions.
- **Dependencies**
  - `controlapi` protobuf types, `timestamppb`, OCI digest.
- **Integration role**: Serialization boundary for status streaming and potential replay/transport.
- **Risks**
  - `Marshal()` mutates receiver (`ss.Vertexes=nil`, trims logs) during chunking; callers must treat `SolveStatus` as consumable, not immutable.
  - Size heuristic uses protobuf VT size baseline; actual wire size can still vary.
- **Study notes**
  - Mutation behavior is easy to miss and can cause reuse bugs in callers caching `SolveStatus`.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/client/workers.go`
- **Purpose**: Lists active workers and maps API worker metadata to client-facing structs.
- **Important symbols/config**
  - `Client.ListWorkers(ctx, opts...)`
  - `WorkerInfo`: ID, labels, platforms, GC policy, BuildKit version, CDI devices.
  - `ListWorkersOption/ListWorkersInfo`, mapper `fromAPIGCPolicy`.
- **Dependencies**
  - `controlapi.ListWorkers`, `apitypes.GCPolicy`, platform conversion via `pb.ToSpecPlatforms`.
  - Reuses mappers from `info.go`.
- **Integration role**: Runtime inventory for scheduling/capability awareness; consumed by gateway build path.
- **Risks**
  - Filter semantics delegated to server; client does no validation.
  - GC policy duration conversion relies on server unit correctness.
- **Study notes**
  - Worker platform and label data likely drive frontend/build dispatch decisions upstream.

