# Research: sources/virtualization-containers/buildah/tests/bud.bats

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/buildah/tests/bud.bats`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/buildah/tests/bud.bats/chunk-b28dbb9865b1-00001-of-00002_research.md` |
| 2 | 262144-423146 | `Docs/researches/chunks/sources/virtualization-containers/buildah/tests/bud.bats/chunk-b28dbb9865b1-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-b28dbb9865b1-00001-of-00002`

## CHUNK: `sources/virtualization-containers/buildah/tests/bud.bats` (bytes `0-262144`, part 1/2)

### Purpose
Large BATS integration/regression suite for `buildah build`/`buildah bud`.  
This chunk validates CLI behavior, image metadata semantics, multi-stage behavior, cache correctness, platform handling, mount behavior, ignorefile handling, registry/auth/push flows, and many historical bug regressions.

### Important symbols and configuration
- `run_buildah`, `expect_output`, `assert`, `skip_*`, `_prefetch`: core test harness wrappers from `load helpers`.
- Frequent env/config inputs:
  - `BUDFILES`, `TEST_SCRATCH_DIR`, `WITH_POLICY_JSON`, `TEST_SOURCES`
  - `REGISTRY_PORT`, `HTTP_SERVER_PORT`, `GITPORT`
  - `CONTAINERS_CONF`, `BUILDAH_ISOLATION`, `SOURCE_DATE_EPOCH`
- Local helper functions defined in-file:
  - `_test_http`: HTTP-served Dockerfile/context build helper.
  - `validate_instance_compression`: checks manifest instance arch+compression annotations.
  - `_setup_compression_context`, `_setup_compression_test`, `_build_with_cache`, `_inspect_cache_entry`: compression/cache-to/cache-from helpers.

### Dependencies
- Runtime tools/services: `buildah`, `jq`, `tar`, `git`, `openssl`, `skopeo`, `podman`, `timeout`, `date`, `uuidgen`.
- Network/registry fixtures: local test registry, local HTTP server, optional git daemon, external GitHub URLs in some tests.
- Test assumes helper library manages setup/teardown and many skip conditions (`skip_if_in_container`, `skip_if_no_runtime`, etc.).

### Integration role
This file is a central behavior contract for Buildah’s Dockerfile frontend:
- Protects compatibility with Dockerfile/BuildKit-like features (heredoc, `RUN --mount`, multi-stage, `--build-context`, ARG scope).
- Validates caching invariants (local cache, remote cache, cache busting rules, cache TTL, format-specific cache keys).
- Verifies metadata and policy behavior (labels/annotations inheritance/unset, signature policy, platform/arch/os fields, history omission).
- Exercises security/sandbox toggles (network/isolation constraints, secrets/cache mounts for unprivileged users, encrypted images).

### Risks and fragility observed in this chunk
- High flake surface: timing/race tests, parallel jobs, network pulls, external URLs, and environment-dependent skips.
- Broad substring assertions can miss subtle regressions or produce brittle false failures.
- A few suspicious inconsistencies in shown code:
  - Comments say “must not contain” while assertions use positive regex match in some `--output` tests.
  - Possible variable typo/scope issues (`targetArch` vs `targetarch`, `$otherarch` used where not obviously set in that test).
- Chunk ends mid-test (`"bud with undefined build arg directory"`), so full context/cleanup and later helpers are not visible yet.

### Study notes
- Best read by feature clusters, not linearly: caching, mounts, multi-stage resolution, metadata inheritance, remote contexts.
- Track repeated pattern: build → inspect/mount/run → assert output/image IDs to understand intended invariants.
- For debugging regressions, start from tests that compare `iidfile` outputs and those asserting cache messages (`Using cache`, `Cache pulled`, `Pushing cache`).

### Chunk 2: `chunk-b28dbb9865b1-00002-of-00002`

## `sources/virtualization-containers/buildah/tests/bud.bats` (chunk `...00002-of-00002`)

### Purpose
This chunk is a large BATS integration-test block for `buildah build`/`buildah bud`, focused on advanced and regression-prone behaviors: runtime flags, cgroup/cpu/memory limits, networking modes, secrets/mounts, multi-platform manifests, reproducibility (`--timestamp`/`--source-date-epoch`), cache semantics, Windows-layer handling, and intermediate-stage persistence/labeling (`--save-stages`, `--stage-labels`).

### Important symbols/configuration
- Test harness primitives: `@test`, `run_buildah`, `expect_output`, `assert`, `skip_if_*`, `_prefetch`.
- Shared env/paths: `TEST_SCRATCH_DIR`, `BUDFILES`, `WITH_POLICY_JSON`, `SAFEIMAGE`, `SAFEIMAGE_DIGEST`.
- Heavy use of temporary inline `Containerfile`/`Dockerfile` generation via heredocs.
- Feature flags and knobs under test include:
  - Runtime/isolation: `--runtime`, `--runtime-flag`, `--isolation`, `--network`, `--group-add`.
  - Resource controls: `--cgroup-parent`, `--cpu-*`, `--memory*`, `--shm-size`, `--ulimit`.
  - Build graph/caching: `--layers`, `--no-cache`, `--save-stages`, `--stage-labels`, `--inherit-*`, `--unset*`.
  - Reproducibility: `--timestamp`, `--source-date-epoch`, `--rewrite-timestamp`, created annotations.
  - Mount/secrets: Dockerfile `RUN --mount=...` variants, CLI `--secret`, `--mount`, cache mounts.
  - Multi-platform: `--platform`, `--all-platforms`, `--manifest`, platform-specific cache behavior.

### Dependencies
- External binaries/tools: `buildah`, `podman`, `jq`, `tar`, `stat`, `diff`, `curl`, `hostname`, `go`, `runc`/`crun`.
- Network/image availability: pulls images like `alpine`, `busybox`, `quay.io/...`, Windows base images.
- Helper functions likely defined in other test-support files: `oci_image_*`, `dir_image_*`, `safename`, `starthttpd`, `stophttpd`, `convert_v1_shares_to_v2_weight`.

### Integration role
- Acts as end-to-end guardrail for CLI semantics and storage/runtime interactions, not just parser-level behavior.
- Encodes security regressions and CVE checks (e.g., cache-path traversal, host write breakout, malformed mount/secret options).
- Validates compatibility with BuildKit-like Dockerfile mount semantics and cross-platform image-manifest workflows.
- Serves as behavioral contract for caching and reproducibility guarantees across storage formats (`oci`, `dir`, archives).

### Risks / fragile areas
- High flake potential due to environment sensitivity: runtime availability, rootless/rootful constraints, SELinux, architecture, network/proxy conditions, emulation.
- Several tests assert log substrings and output ordering, which can break on runtime/log-format changes.
- Some tests intentionally rely on side effects/timing (`sleep`, HTTP server, signal handling), increasing nondeterminism.
- Skips/FIXME markers indicate known unstable/broken regions (e.g., specific multi-platform cases).

### Study notes
- Read this chunk by feature clusters: secrets/mounts, multi-platform, reproducibility, stage-saving/labeling, Windows mutation.
- Pay attention to cache assertions (`Using cache`, image IDs, diff IDs) since they define expected cache keys and invalidation triggers.
- The newer `--save-stages` + `--stage-labels` matrix is especially dense and likely tied to recent behavior changes; treat it as a spec for intermediate-image lifecycle.
