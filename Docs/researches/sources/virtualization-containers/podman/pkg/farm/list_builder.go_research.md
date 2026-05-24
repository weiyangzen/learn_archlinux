# Research: sources/virtualization-containers/podman/pkg/farm/list_builder.go

Source group: `group-034715-493a83c19414`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/pkg/farm/farm.go`

**Purpose**
- Implements multi-node image build orchestration (“farm”) across local and remote Podman image engines.
- Discovers builders, computes platform scheduling, runs parallel per-platform builds, then delegates manifest assembly.

**Important symbols / configuration**
- `type Farm`: core runtime state (`name`, `localEngine`, `builders` map).
- `type Schedule`: map of target platform -> builder node (`platformBuilders`).
- `NewFarm` / `newFarmWithBuilders`: resolves configured connections and initializes `entities.ImageEngine` instances (tunnel mode for remotes).
- `NativePlatforms`: unions all builders’ native platforms via `FarmNodeInspect`.
- `Schedule`: chooses native builder first, emulated fallback, optional local-priority override.
- `Build`: normalizes output format, prepares per-platform jobs, runs concurrent builds, then calls `newManifestListBuilder(...).build(...)`.
- `getFarmDestinations`: config resolution order:
  1. explicit farm name
  2. default farm
  3. all connections

**Dependencies**
- Podman domain APIs: `entities.ImageEngine`, `infra.NewImageEngine`, build/manifest structs.
- Config layer: `go.podman.io/common/pkg/config`.
- Build format/constants: `buildah/define`.
- Platform normalization: `libimage/platform`.
- Concurrency/error aggregation: `sync`, `go-multierror`.
- Logging/output: `logrus`, `fmt`, stdio pipes.

**Integration role**
- This is the control-plane for distributed builds: it bridges config-defined connections with image build execution and hands off artifact collation to `list_builder.go`.

**Risks / edge cases**
- Job keying bug risk: `jobs.Store(builderName, job)` means multiple platforms assigned to the same builder overwrite each other; later `jobs.Load(builder)` can retrieve the wrong platform job.
- Local-priority override can replace an earlier assignment for `localPlatform`, which may alter intended balancing.
- Goroutine loop-variable capture patterns appear in several `range` loops; safety depends on Go language version semantics.
- Output pipe readers only emit newline-terminated lines; trailing partial lines may be dropped.
- Builder selection among capable nodes is “first seen” (non-deterministic map iteration), so scheduling can vary run-to-run.

**Study notes**
- Verify expected Go version semantics for loop capture in this repo.
- Confirm intended behavior when one builder handles multiple target platforms; current job map shape suggests a correctness issue.
- Examine where `Schedule.platformBuilders` is persisted/used to assess determinism requirements.

---

### `sources/virtualization-containers/podman/pkg/farm/list_builder.go`

**Purpose**
- Implements manifest-list assembly on the local engine from per-platform build outputs.
- Pushes built images, collects immutable refs by digest, rebuilds/updates manifest list, optionally cleans intermediates, writes IID files.

**Important symbols / configuration**
- `type listBuilderOptions`: carries `cleanup`, `iidFile`, `iidFileRaw`, `authfile`, `skipTLSVerify`.
- `type listLocal`: concrete manifest-list builder bound to local engine and target list name.
- `newManifestListBuilder`: constructor used by `Farm.Build`.
- `(*listLocal).build(...)` flow:
  1. resolve `skipTLSVerify` optional bool
  2. ensure manifest list exists (create if missing)
  3. parallel push each built image to `listName + docker.UnknownDigestSuffix`
  4. optionally remove remote intermediate images
  5. clear existing local manifest list entries if pre-existing
  6. `ManifestAdd` with pushed digest refs, then `ManifestPush`
  7. write IID files if requested

**Dependencies**
- Podman image-engine manifest/push/remove APIs (`entities.ImageEngine` methods).
- `go.podman.io/image/v5/docker` (`UnknownDigestSuffix`) and `types.OptionalBool`.
- `go-multierror` + `sync.Mutex` for concurrent push/remove coordination.
- `os.WriteFile` for IID outputs.

**Integration role**
- Acts as the post-build artifact combiner invoked by farm orchestration; converts per-node image IDs into a final multi-arch manifest reference.

**Risks / edge cases**
- Assumes `l.listName` is usable as a push target (registry-style reference); invalid/non-pushable references will fail late during push/add/push.
- Cleanup removes only first error from `ImageRemoveOptions` error slice, potentially hiding additional failures.
- Goroutine loop-variable capture appears in map `range` loops; correctness depends on Go version semantics.
- If manifest exists, it is cleared before re-add; partial failures after clear can leave list in degraded state.

**Study notes**
- Review expected reference format contracts for `listName` from CLI/API call path.
- Check if cleanup semantics should aggregate all removal errors.
- Consider transactional behavior expectations around “clear then add/push” when failures occur mid-flight.

