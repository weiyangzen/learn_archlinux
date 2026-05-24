# Research: sources/virtualization-containers/moby/daemon/internal/builder-next/worker/containerdworker.go

Source group: `group-032441-b292322d8fcd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/daemon/internal/builder-next/worker/containerdworker.go`
- **Purpose:** Defines `ContainerdWorker`, a thin wrapper over BuildKit `base.Worker` that injects Moby-specific exporter behavior while retaining base worker behavior.
- **Important symbols/config:**
  - `ContainerdWorker{ *base.Worker, callbacks exporter.BuildkitCallbacks }`
  - `NewContainerdWorker(...)` creates `base.NewWorker`, then tries to register HTTP source (`source/http`) with provided `RoundTripper`.
  - `Exporter(name, sm)` intercepts `exporter.Moby` and wraps BuildKit image exporter via `exporter.NewWrapper(...)`.
- **Dependencies:** BuildKit worker/base, session manager, HTTP source, Moby internal exporter wrapper/callbacks, containerd log.
- **Integration role:** Adapter layer between generic BuildKit worker and Docker daemon image-export pipeline (callbacks + content store aware wrapper).
- **Risks/edge cases:**
  - HTTP source registration failure is only logged; worker still starts with reduced source capability.
  - Export path assumes underlying `client.ExporterImage` is available from base worker.
- **Study notes:** This file is primarily composition and exporter routing logic, not lifecycle-heavy logic.

---

### FILE: `sources/virtualization-containers/moby/daemon/internal/builder-next/worker/gc.go`
- **Purpose:** Provides default BuildKit cache GC policy generation for the worker.
- **Important symbols/config:**
  - Defaults: `defaultReservedSpaceBytes=2GB`, reserve/use/free percentages (10/80/20).
  - `tempCachePercent = e*pi*phi` (~13.8%) used to size short-lived cache budget.
  - `DefaultGCPolicy(...)` returns 4-tier prune policy (`client.PruneInfo`) with escalating aggressiveness.
  - `diskPercentage(...)` rounds up by GiB then converts to decimal bytes (`*1e9`).
- **Dependencies:** BuildKit client prune structures, BuildKit disk stat utility.
- **Integration role:** Supplies GC defaults when daemon/worker config does not fully specify storage thresholds.
- **Risks/edge cases:**
  - Mixed binary/decimal math (`1<<30` with `1e9`) can produce non-intuitive thresholds.
  - If disk stats unavailable, only reserved space gets fallback; max-used/min-free remain as passed.
  - Minimum temp cache reserve hard floor `512MB` may be large on tiny disks.
- **Study notes:** Policy ordering matters: reproducible sources first, then age-based cleanup, then unshared cap, then `All=true` internal-data cleanup.

---

### FILE: `sources/virtualization-containers/moby/daemon/internal/builder-next/worker/worker.go`
- **Purpose:** Core Moby BuildKit worker implementation: source resolution, op resolution, cache/remote translation, exporters, and download/layer integration.
- **Important symbols/config:**
  - `Opt` aggregates all runtime wiring: cache/snapshot/content/leases/executor/layer services/exporter/platforms/CDI.
  - `Worker` embeds `Opt` and owns `SourceManager`, plus optional `GitSource`/`HTTPSource`.
  - `NewWorker(opt)` registers image/git/http/local sources (best-effort with warnings).
  - `Platforms(noCache)` optionally augments configured platforms via `archutil.SupportedPlatforms`.
  - `ResolveSourceMetadata(...)` handles container image, git, and HTTP metadata paths; explicitly rejects source policies and image attestation chain for this mode.
  - `ResolveOp(...)` maps protobuf LLB ops (`Source/Exec/File/Build/Merge/Diff`) to BuildKit op implementations.
  - `Exporter(...)` supports Moby, local, tar exporters.
  - `GetRemotes`/`FromRemote` bridge local cache refs and remote layer descriptors through Moby layer/download subsystems.
  - `PruneCacheMounts(...)` resets cache mount policies and attempts async mutable ref release.
  - `layerDescriptor` implements download descriptor interface and writes V2 metadata mapping.
- **Dependencies:** Extensive coupling to BuildKit solver/cache/source/executor/exporters, containerd content/images/rootfs/gc, Moby distribution/layer/xfer/metadata internals, OCI descriptors/digests.
- **Integration role:** Main boundary object connecting BuildKit execution graph to Docker daemon storage, image pull/push metadata, and cache lifecycle.
- **Risks/edge cases:**
  - `Platforms(noCache)` mutates `w.Opt.Platforms` when `noCache=true`; repeated calls can accumulate merged state.
  - Source registration failures degrade features silently (warn-only).
  - `ResolveSourceMetadata` returns explicit unsupported errors for some BuildKit features (attestation chain).
  - `GetRemotes` returns descriptors with `Size:-1`; downstream must tolerate unknown sizes.
  - `FromRemote` assumes descriptor annotations include `"containerd.io/uncompressed"`; missing annotation is hard error.
  - Uses `context.TODO()` in multiple cleanup paths and async `go mref.Release(...)`, making shutdown/error attribution less deterministic.
  - `emptyProvider` intentionally unimplemented; safe only when not used for actual blob reads.
- **Study notes:** This file is the key for understanding Moby’s BuildKit integration contracts; follow `Opt` construction sites elsewhere to see actual runtime behavior.

---

### FILE: `sources/virtualization-containers/moby/daemon/internal/builder-next/worker/worker_test.go`
- **Purpose:** Unit tests for `mergePlatforms`.
- **Important symbols/config:**
  - `TestMergePlatforms` table-tests six scenarios: unique, partial overlap, full overlap, empty supported, empty defined, both empty.
  - Uses `gotest.tools` `assert` + `cmp.Contains`.
- **Dependencies:** OCI platform type and gotest.tools assertions.
- **Integration role:** Guards platform dedup behavior used by `Worker.Platforms`.
- **Risks/coverage gaps:**
  - Does not test ordering guarantees explicitly beyond presence/length.
  - No tests for platform variant/OSVersion matching subtleties in `platforms.Only`.
- **Study notes:** Useful as behavioral spec for dedup semantics; extend if platform normalization logic changes.

