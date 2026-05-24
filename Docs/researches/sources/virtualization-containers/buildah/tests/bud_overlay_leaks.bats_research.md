# Research: sources/virtualization-containers/buildah/tests/bud_overlay_leaks.bats

Source group: `group-027309-27ae0dfcc32b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/tests/NEW-IMAGES`
- Purpose: Tracks extra container images that must be pre-fetched in CI before VM base images are refreshed.
- Important symbols/configuration: One FQIN per line; currently `registry.access.redhat.com/ubi10`.
- Dependencies: CI image-cache mechanism referenced in comments; consumed by test infra that reads this file.
- Integration role: Bridge between test additions and slower CI VM image rebuild cadence.
- Risks: Drift/staleness if tests start using new images but this file is not updated.
- Study notes: Comments document provenance PRs and intended maintenance workflow.

### `sources/virtualization-containers/buildah/tests/add.bats`
- Purpose: End-to-end tests for `buildah add` behavior across local files, archives, URLs, wildcards, metadata, ownership/mode, layering (`--link`), retries, checksums, and timestamps.
- Important symbols/configuration: `run_buildah`, `WITH_POLICY_JSON`, `TEST_SCRATCH_DIR`, `_prefetch`, `--from`, `--ignorefile`, `--allow-wildcard`, `--allow-empty-wildcard`, `--timestamp`, `--link`.
- Dependencies: `helpers.bash` utilities, local/remote registries, HTTP test server, `jq`, filesystem tools (`tar`, `cmp`, `stat`, `getfattr`).
- Integration role: Regression coverage for semantics shared with Dockerfile `ADD`, including security and reproducibility knobs.
- Risks: Network URL dependence, time-based assertions, rootless xattr behavior variance, and potential flakiness in retry/TLS tests.
- Study notes: Good reference for expected destination path resolution rules and error messaging around invalid flag ordering.

### `sources/virtualization-containers/buildah/tests/authenticate.bats`
- Purpose: Validates `login/logout`, credential sourcing (`--password-stdin`, cached auth), TLS/cert handling, and auth propagation across `from`, `push`, and `bud`.
- Important symbols/configuration: `start_registry`, `REGISTRY_DIR`, `REGISTRY_PORT`, `--authfile`, `--compat-auth-file`, `--creds`, `--tls-verify`.
- Dependencies: Local ephemeral registry from helpers, prefetched images, BATS assertions.
- Integration role: Ensures auth paths are consistent across Buildah subcommands and failure modes.
- Risks: Certificate and auth error strings can be brittle; registry startup timing can affect stability.
- Study notes: Explicitly tests mutual exclusion of authfile flags and behavior when `XDG_RUNTIME_DIR` is unset.

### `sources/virtualization-containers/buildah/tests/basic.bats`
- Purpose: Smoke/integration tests for core lifecycle: `from`, `mount`, `commit`, `rm`, `rmi`, naming, and pull modes.
- Important symbols/configuration: `--pull` variants, `--iidfile`, commit argument ordering checks, `RELEASE_TESTING`.
- Dependencies: helpers wrappers and prefetched base images.
- Integration role: Baseline confidence for storage/container workflow correctness.
- Risks: Assumes image availability/cache state; minor risk from command-output expectations.
- Study notes: Commit test also validates alternate naming forms and cleanup behavior (`--rm`).

### `sources/virtualization-containers/buildah/tests/blobcache.bats`
- Purpose: Tests blob cache usage and reuse across `pull`, `from`, `commit`, `push`, and Dockerfile builds.
- Important symbols/configuration: `--blob-cache`, `_check_matches`, `BATS_NO_PARALLELIZE_WITHIN_FILE=true`, compression toggles.
- Dependencies: local registry, `podman`+`skopeo` in one cross-registry case, file-content comparisons.
- Integration role: Protects performance/correctness of cached layer reuse and copy-library interactions.
- Risks: High integration complexity; external tool dependence and cache state can cause flakes.
- Study notes: Includes targeted regression for containers/image reuse semantics (“Skipping blob” behavior).

### `sources/virtualization-containers/buildah/tests/bud_overlay_leaks.bats`
- Purpose: Verifies failed overlay build does not leak mount points.
- Important symbols/configuration: checks `BUILDAH_ISOLATION`, requires `fuse-overlayfs` in rootless mode, inspects `mount` output for `TEST_SCRATCH_DIR`.
- Dependencies: host mount namespace visibility and overlay support.
- Integration role: Resource-leak guard for failure path in `bud`.
- Risks: Platform/environment-sensitive; false positives if unrelated mounts match scratch path.
- Study notes: Very focused regression test for cleanup on error.

### `sources/virtualization-containers/buildah/tests/byid.bats`
- Purpose: Confirms image operations by full/truncated image ID (`from`, `inspect`, `push`, `rmi`).
- Important symbols/configuration: `images -q`, substring ID usage (`${iid:0:6}`), dir transport pushes.
- Dependencies: image prefetch and local storage.
- Integration role: Verifies ID-resolution UX and backward compatibility with truncated identifiers.
- Risks: Assumes truncation uniqueness in test scope.
- Study notes: Good coverage of both local reference and export path behavior by ID.

### `sources/virtualization-containers/buildah/tests/cdi.bats`
- Purpose: Tests CDI device injection in `build`, `from`, and `run`.
- Important symbols/configuration: `--cdi-config-dir`, `--device=containers.github.io/sample=all`, generated `containers-cdi.yaml`.
- Dependencies: non-chroot runtime paths, busybox, helper skip logic.
- Integration role: Ensures Buildah wiring for CDI config and device mapping is functional.
- Risks: CDI feature availability/environment compatibility can vary.
- Study notes: Uses file materialization under `/dev` to prove device mapping took effect.

### `sources/virtualization-containers/buildah/tests/chroot.bats`
- Purpose: Stress-tests chroot isolation with nested namespaces, mount flags, uid/gid mappings, and overlay-on-overlay scenarios.
- Important symbols/configuration: extensive scripted `unshare` flows, custom storage roots, generated scripts (`script.sh`, `script1`, `script2`), mount option matrix.
- Dependencies: Linux-specific namespace/mount tooling, `copy` and `buildah` binaries, permissions setup, prefetched `ubi10`/`busybox`.
- Integration role: High-value coverage for complex chroot/rootless edge cases and storage/mount correctness.
- Risks: Very environment-sensitive; high flake potential from kernel/runtime differences and permission assumptions.
- Study notes: Key reference for Buildah behavior under constrained namespace/mount topologies.

### `sources/virtualization-containers/buildah/tests/commit.bats`
- Purpose: Comprehensive validation of `buildah commit` flags, output formats, metadata, timestamps, auth, encryption, compression, annotations, and error paths.
- Important symbols/configuration: `--identity-label`, `--source-date-epoch`, `--rewrite-timestamp`, `--omit-timestamp`, `--annotation`, `--compression-format zstd`, `--disable-compression`, `--add-file`.
- Dependencies: helpers OCI/dir digest helpers, `jq`, `skopeo`, OpenSSL, local registry.
- Integration role: Central regression suite for image finalization semantics and reproducibility/security controls.
- Risks: Complex assertions tied to manifest/config structure, time values, and external tools; potential brittleness across implementation changes.
- Study notes: Especially valuable for understanding timestamp/annotation interplay and compression precedence with `containers.conf`.

### `sources/virtualization-containers/buildah/tests/config.bats`
- Purpose: Tests `buildah config` field-setting/removal across Docker and OCI outputs, including healthchecks, env expansion, metadata, and validation errors.
- Important symbols/configuration: `check_matrix` helper across `.Docker.*` and `.OCIv1.*`; removal syntax (`-` and `key-`); entrypoint/cmd forms.
- Dependencies: commit/inspect behavior, BATS assertions, test images.
- Integration role: Ensures config mutations are reflected consistently in image metadata formats.
- Risks: Format-specific differences can cause brittle expectations if upstream specs/mappings shift.
- Study notes: Strong map of how CLI config flags translate into manifest/config fields.

### `sources/virtualization-containers/buildah/tests/containers.bats`
- Purpose: Verifies `buildah containers` listing modes (`--filter`, `--format`, `--json`, `--noheading`, `--quiet`, `--notruncate`, `-a`).
- Important symbols/configuration: line-count assertions and ID regex checks.
- Dependencies: local container state; optional `podman` for cross-tool visibility test.
- Integration role: CLI UX/observability regression coverage for container inventory.
- Risks: Output-format coupling may break with formatting changes.
- Study notes: Includes mixed Buildah/Podman storage visibility behavior.

### `sources/virtualization-containers/buildah/tests/containers.conf`
- Purpose: Test fixture configuration file for default container engine behavior.
- Important symbols/configuration: `default_ulimits`, `env`, `label=true`, `shm_size=200k`, `default_capabilities`, `default_sysctls`.
- Dependencies: Consumed by `run_buildah` via `CONTAINERS_CONF` default in helpers.
- Integration role: Baseline config used by many tests, plus source for mutation in `containers_conf.bats`.
- Risks: Fixture changes can silently shift many test expectations.
- Study notes: Encodes expected defaults used for SELinux, limits, shm sizing, and caps tests.

### `sources/virtualization-containers/buildah/tests/containers_conf.bats`
- Purpose: Validates runtime effects of `containers.conf` settings (SELinux label, ulimit, devices, capabilities, shm, runtime selection, sysctls, retry defaults).
- Important symbols/configuration: dynamic `CONTAINERS_CONF` overrides; minimal generated conf snippets.
- Dependencies: system capabilities (`selinuxenabled`, `mknod`, `crun`), isolation mode checks.
- Integration role: Ensures config-file defaults are honored and overridable by flags.
- Risks: Highly host-dependent behavior (SELinux, page size, rootless/chroot constraints).
- Study notes: Good source for precedence/propagation of config values into command help defaults.

### `sources/virtualization-containers/buildah/tests/copy.bats`
- Purpose: Extensive integration tests for `buildah copy` behavior: local/url sources, ownership/mode, links, ignore/exclude rules, contextdir semantics, `--from`, wildcard controls, xattrs, and layering with `--link`.
- Important symbols/configuration: `--contextdir`, `--ignorefile`, `--exclude`, `--parents`, `--from`, `--allow-wildcard`, `--allow-empty-wildcard`, `--chown`, `--chmod`, `--link`.
- Dependencies: helpers, prefetched images, HTTP server, filesystem/xattr tooling, optional `nc`.
- Integration role: Core coverage for Buildah’s copy semantics and Dockerfile-analogous behavior.
- Risks: Environment dependencies (xattr/fs support, tooling availability), nondeterminism in full-root copies.
- Study notes: Complements `add.bats`; useful for exact rule differences between copy/add behaviors.

### `sources/virtualization-containers/buildah/tests/deny.json`
- Purpose: Minimal signature policy that rejects all images by default.
- Important symbols/configuration: `"default": [{"type":"reject"}]`.
- Dependencies: Used as policy fixture for tests expecting strict denial unless overridden.
- Integration role: Negative-control policy input.
- Risks: None beyond intended hard-fail behavior.
- Study notes: Paired with `docker.json` to test transport-scoped exceptions.

### `sources/virtualization-containers/buildah/tests/digest.bats`
- Purpose: Exercises pulling by digest/tag/repo and schema-version compatibility via `fromreftest`.
- Important symbols/configuration: schema check through image name pattern `_v2sN`; pushes/commits through multiple paths.
- Dependencies: remote quay test images, `imgtype`, `jq`, non-rootless requirement for some cases.
- Integration role: Guards against regressions in digest resolution and old manifest schema handling.
- Risks: External registry/network reliance; skipped under local-cache CI mode for some tests.
- Study notes: Includes duplicate-layer schema-1 edge case assertions.

### `sources/virtualization-containers/buildah/tests/docker.json`
- Purpose: Signature policy fixture that rejects by default but allows all `docker` transport sources.
- Important symbols/configuration: `transports.docker."" -> insecureAcceptAnything`.
- Dependencies: Referenced via policy flags in tests.
- Integration role: Allows selective trust for transport-specific scenarios.
- Risks: Intentionally insecure policy; should remain test-only.
- Study notes: Useful contrast with strict `deny.json`.

### `sources/virtualization-containers/buildah/tests/formats.bats`
- Purpose: Verifies image manifest format selection (OCI vs Docker) for `commit` and `build-using-dockerfile`.
- Important symbols/configuration: `check_imgtype` helper around `imgtype -expected-manifest-type`.
- Dependencies: `imgtype` binary, rootful environment for tests.
- Integration role: Confirms format flags map to expected media types.
- Risks: Depends on exact error text from `imgtype`.
- Study notes: Compact, clear format regression harness.

### `sources/virtualization-containers/buildah/tests/from.bats`
- Purpose: Broad tests for `buildah from`: pull policies, transports, resources/cgroups, namespaces, volumes, auth, platform/arch selection, encryption/decryption, naming, and annotations.
- Important symbols/configuration: `--pull*`, `--arch`, `--platform`, `--authfile`, `--decryption-key`, resource flags, `--cap-add/--cap-drop`, `--isolation`.
- Dependencies: runtime/cgroup support, local registry helpers, OpenSSL, optional podman, multiple remote images.
- Integration role: One of the central suites for container creation semantics and runtime-option propagation.
- Risks: High environment and kernel/runtime variability; many tests sensitive to host capabilities.
- Study notes: Strong reference for expected CLI behavior across transport and isolation modes.

### `sources/virtualization-containers/buildah/tests/help.bats`
- Purpose: Meta-test ensuring command help tree consistency and usage/flags coherence.
- Important symbols/configuration: recursive `check_help`, parsing “Available Commands”, usage validation, behavior for missing subcommands.
- Dependencies: stable CLI help formatting.
- Integration role: Protects command parser UX contract.
- Risks: Fragile if help text structure changes.
- Study notes: Good pattern for validating CLI self-documentation completeness.

### `sources/virtualization-containers/buildah/tests/helpers.bash`
- Purpose: Shared test harness defining environment setup/teardown, command wrappers, assertions, skip guards, registry/http/git fixtures, and OCI/dir inspection helpers.
- Important symbols/configuration: `run_buildah`, `_prefetch`, `start_registry`, `WITH_POLICY_JSON`, `ROOTDIR_OPTS`, `BUILDAH_REGISTRY_OPTS`, assertion helpers.
- Dependencies: BATS, buildah/copy/imgtype binaries, system tools (`timeout`, `unshare`, `openssl`, `jq`, etc.).
- Integration role: Foundation layer for almost all tests in this directory.
- Risks: Any behavioral change here has suite-wide impact; wrappers hide complexity but can mask root causes.
- Study notes: Critical file to understand execution context, caching model, and rootless handling.

### `sources/virtualization-containers/buildah/tests/helpers.bash.t`
- Purpose: Self-test script for `assert` behavior in helpers.
- Important symbols/configuration: `t`/`f` mini TAP-like harness; checks operators `=`, `==`, `!=`, `=~`, `!~`.
- Dependencies: sources `helpers.bash`.
- Integration role: Sanity-checks core assertion utility used by all BATS tests.
- Risks: Limited scope; does not cover broader helper behaviors.
- Study notes: Useful for understanding `assert` semantics and regex escaping expectations.

### `sources/virtualization-containers/buildah/tests/history.bats`
- Purpose: Verifies image history entries produced by `config`, `add`, `copy`, `run`, and build-arg handling.
- Important symbols/configuration: `--add-history`, `--omit-history`, `testconfighistory` helper, Docker vs OCI history checks.
- Dependencies: inspect output formatting and busybox-based build/run tests.
- Integration role: Ensures provenance/history metadata is correctly emitted and sensitive values are controlled.
- Risks: History-string formatting changes can cause brittle failures.
- Study notes: Includes privacy-oriented checks for proxy vars unless declared via `ARG`.

### `sources/virtualization-containers/buildah/tests/images.bats`
- Purpose: Tests `buildah images` listing, filtering, JSON output validity, dangling logic, digests, and edge cases (no creation date).
- Important symbols/configuration: `--all`, `--filter`, `--json`, `--no-trunc`, `--digests`; manual OCI layout fixture generation.
- Dependencies: prefetched images, `jq`, `python3`, HTTP server in one layered-build case.
- Integration role: CLI image inventory correctness and robustness against unusual metadata.
- Risks: Output-shape coupling; some tests depend on specific image set/cardinality.
- Study notes: Notable robustness test verifies no crash on OCI image missing config `created`.

### `sources/virtualization-containers/buildah/tests/info.bats`
- Purpose: Confirms `buildah info` basic output and accepted log levels.
- Important symbols/configuration: formatted output check for store keys; invalid log level failure message.
- Dependencies: stable `info` schema keys in output map.
- Integration role: Quick health check for runtime introspection command and logging parser.
- Risks: Minor brittleness to message text changes.
- Study notes: Lightweight but useful smoke tests for diagnostics path.

### `sources/virtualization-containers/buildah/tests/inspect.bats`
- Purpose: Validates `inspect` behavior for container/image objects, JSON validity, format projections, and manifest annotation visibility.
- Important symbols/configuration: checks `.Config/.Manifest/.OCIv1/.Docker` JSON fields; type-specific expectations; architecture normalization (`armhf` -> `arm/v7`).
- Dependencies: prefetched images, `jq`, manifest subcommands.
- Integration role: Ensures inspect API contract for tooling and tests depending on structured output.
- Risks: Sensitive to inspect schema evolution and formatting.
- Study notes: Explicitly distinguishes container vs committed-image label differences.

### `sources/virtualization-containers/buildah/tests/lists.bats`
- Purpose: Comprehensive tests for manifest list lifecycle: create/amend/replace, add/remove/annotate, artifacts, push modes, platform selection, existence checks, and all-platform workflows.
- Important symbols/configuration: fixed pause digests, `manifest create --amend/--replace`, `manifest add --all/--artifact`, `manifest annotate`, `manifest push --all/--purge/--rm`.
- Dependencies: remote multi-arch images, local registry, build flows, `jq`, architecture detection.
- Integration role: Primary regression suite for multi-arch and artifact-manifest handling.
- Risks: External digest/tag dependence and architecture-specific branching; higher complexity increases maintenance burden.
- Study notes: Includes strong negative/edge coverage (mutually exclusive flags, missing authfile, no matching instance).

### `sources/virtualization-containers/buildah/tests/loglevel.bats`
- Purpose: Checks effect of global `--log-level` values on output verbosity and invalid-level errors.
- Important symbols/configuration: `debug` should emit log lines; `info/warn/error` expected quiet for tested command.
- Dependencies: `images -q` command behavior.
- Integration role: Verifies logging control surface for CLI users/tests.
- Risks: Slightly brittle if default output/log routing changes.
- Study notes: Complements `info.bats` log-level parser checks.

