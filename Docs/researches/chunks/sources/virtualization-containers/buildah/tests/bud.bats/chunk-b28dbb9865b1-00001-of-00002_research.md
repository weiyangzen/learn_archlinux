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
