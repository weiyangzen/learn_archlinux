# Research: sources/virtualization-containers/skopeo/integration/openshift_shell_test.go

Source group: `group-037212-833cd623a1e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/integration/blocked_test.go`
- **Purpose:** Verifies registry blocking policy enforcement for `copy`, `inspect`, and `delete`.
- **Key symbols/config:** `blockedRegistriesConf`, `blockedErrorRegex`, tests on blocked source/destination.
- **Dependencies:** `skopeoSuite` and `assertSkopeoFails` from shared test harness.
- **Integration role:** Confirms `--registries-conf` policy is applied consistently across commands.
- **Risks:** Regex-based error matching can break on wording changes.
- **Study notes:** Good smoke coverage for both source and destination paths in copy flow.

## `sources/virtualization-containers/skopeo/integration/check_test.go`
- **Purpose:** Core CLI sanity suite: binary presence, version output, auth/login/logout, invalid refs, flag behavior.
- **Key symbols/config:** `skopeoSuite`, `SetupSuite/TearDownSuite`, local registries at `127.0.0.1:5000/5001`.
- **Dependencies:** `testify/suite`, `version.Version`, `setupRegistryV2At`, helper asserts.
- **Integration role:** Base integration layer used by other files; establishes registries and auth behavior assumptions.
- **Risks:** Message regexes (`manifest unknown`, `authentication required`) are backend/version-sensitive.
- **Study notes:** Tests distinguish “auth required” vs “not found” semantics clearly, which is valuable for regression detection.

## `sources/virtualization-containers/skopeo/integration/copy_test.go`
- **Purpose:** Exhaustive `skopeo copy` integration coverage: multi-arch behavior, format conversion, signatures, encryption, mirrors, auth, storage transport, TLS mismatch errors.
- **Key symbols/config:** `copySuite`; registry constants (`5555/5556/5557`); `knownListImage`; `policyFixture`; many helper validators (`assertDirImagesAreEqual`, schema1 variant, decompression checks).
- **Dependencies:** OpenShift cluster helper, local test registries, GPG/Sequoia signing, `go.podman.io/image` manifest/signature/types APIs.
- **Integration role:** Main behavioral contract suite for copy semantics across transports (`docker`, `dir`, `oci`, `atomic`, `containers-storage`) and policy/signature pipelines.
- **Risks:** Large surface area + external network images increases flake risk; extensive regex assertion coupling; environment requirements (`SKOPEO_CONTAINER_TESTS=1`) are strict.
- **Study notes:** Important “semantic” tests are multi-arch digest/addressing and signature identity remapping; these encode subtle expected behavior and should be read first when debugging copy regressions.

## `sources/virtualization-containers/skopeo/integration/fixtures_info_test.go`
- **Purpose:** Central constants for fixture-derived digests and Sequoia test identities.
- **Key symbols/config:** `TestImageManifestDigest`, `testSequoiaHome`, two Sequoia fingerprints.
- **Dependencies:** Consumed by signing/copy tests.
- **Integration role:** Keeps fixture metadata stable and shared.
- **Risks:** Fixture file updates require digest/fingerprint updates or tests fail.
- **Study notes:** Treat as fixture contract, not logic.

## `sources/virtualization-containers/skopeo/integration/openshift_shell_test.go`
- **Purpose:** Interactive debugging hook (build-tag gated), not normal CI behavior.
- **Key symbols/config:** `//go:build openshift_shell`, `TestRunShell`.
- **Dependencies:** `copySuite` environment setup, `/dev/tty`, interactive bash.
- **Integration role:** Developer troubleshooting path using same cluster/registry setup as integration tests.
- **Risks:** Non-automatable; can hang indefinitely.
- **Study notes:** Useful for reproducing auth/signature flows manually.

## `sources/virtualization-containers/skopeo/integration/openshift_test.go`
- **Purpose:** Boots and manages local OpenShift master+registry test infrastructure.
- **Key symbols/config:** `openshiftCluster`, `startOpenshiftCluster`, `startMaster`, `startRegistry`, auth/config setup helpers.
- **Dependencies:** External binaries (`openshift`, `oc`, `oadm`, `dockerregistry`), port checks, env mutation.
- **Integration role:** Infrastructure backbone for copy/sync tests requiring OpenShift APIs and atomic signature extension behavior.
- **Risks:** Heavy process orchestration, timing/port readiness races, modifies `~/.docker`.
- **Study notes:** Teardown kills processes in reverse; config templating and role grants explain many test prerequisites.

## `sources/virtualization-containers/skopeo/integration/procutils_linux_test.go`
- **Purpose:** Linux-specific child-process lifecycle linkage.
- **Key symbols/config:** `cmdLifecycleToParentIfPossible` sets `Pdeathsig: SIGTERM`.
- **Dependencies:** `syscall.SysProcAttr`.
- **Integration role:** Prevents orphaned helper processes (notably proxy subprocess).
- **Risks:** Linux-only behavior; assumes kernel support.
- **Study notes:** Minimal but important hygiene primitive.

## `sources/virtualization-containers/skopeo/integration/procutils_test.go`
- **Purpose:** Non-Linux unix no-op counterpart for lifecycle helper.
- **Key symbols/config:** build tag `unix && !linux`; empty `cmdLifecycleToParentIfPossible`.
- **Dependencies:** none beyond `exec.Cmd`.
- **Integration role:** Keeps cross-platform build/test compiling.
- **Risks:** No parent-death cleanup on these platforms.
- **Study notes:** Explicit portability shim.

## `sources/virtualization-containers/skopeo/integration/proxy_test.go`
- **Purpose:** Validates experimental image proxy protocol (JSON RPC-ish + SCM_RIGHTS FDs), metadata APIs, and raw blob retrieval.
- **Key symbols/config:** copied `request/reply` structs, `expectedProxySemverMajor = "0.2"`, `proxy.call*` methods, `newProxy`, `runTestMetadataAPIs`, `runTestGetBlob`.
- **Dependencies:** Unix domain sockets, `syscall.Socketpair`, spawned `skopeo experimental-image-proxy`.
- **Integration role:** Contract test for proxy wire compatibility and FD transfer semantics.
- **Risks:** Intentionally duplicates protocol structs; any API drift breaks tests by design. Uses panics in some paths (hard failure style).
- **Study notes:** `FinishPipe` handshake and dual-fd error/data path in `GetRawBlob` are core protocol details.

## `sources/virtualization-containers/skopeo/integration/registry_test.go`
- **Purpose:** Creates disposable distribution registries (modern/schema1-only/schema1-supported), optional htpasswd auth, health checks.
- **Key symbols/config:** `registryVersion` enum, `setupRegistryV2At`, `newTestRegistryV2At`, `Ping`.
- **Dependencies:** local registry binaries (`registry`, `registry-v2-*`), generated YAML config.
- **Integration role:** Shared registry fixture used by `check`, `copy`, `sync` tests.
- **Risks:** Binary availability/version skew; relies on HTTP behavior/status codes.
- **Study notes:** `Ping` accepts `200` and `401`, enabling auth and non-auth setups with same readiness probe.

## `sources/virtualization-containers/skopeo/integration/signing_test.go`
- **Purpose:** Standalone sign/verify smoke test against static manifest fixture.
- **Key symbols/config:** `signingSuite`, generated GPG key fingerprint, `TestImageManifestDigest`.
- **Dependencies:** `gpg`, signature mechanism support, `standalone-sign`/`standalone-verify` CLI commands.
- **Integration role:** Minimal correctness gate for detached signature tooling.
- **Risks:** Environment signing backend support may vary; test is skipped when unsupported.
- **Study notes:** Useful baseline before debugging complex policy/signature copy tests.

## `sources/virtualization-containers/skopeo/integration/sync_test.go`
- **Purpose:** End-to-end coverage for `skopeo sync` across `docker`, `dir`, `yaml` sources/destinations, scoped layout, digest/tag selection, format output, failure cases.
- **Key symbols/config:** `syncSuite`, pullable repo constants, `assertNumberOfManifestsInSubdirs`.
- **Dependencies:** OpenShift/local registry setup, `docker` package tag listing APIs, YAML config files.
- **Integration role:** Defines sync semantics and compatibility with copy outputs.
- **Risks:** Heavy network dependence for public registries; expected error strings may drift.
- **Study notes:** `--scoped` behavior and overwrite refusal tests are key for data safety expectations.

## `sources/virtualization-containers/skopeo/integration/tls_test.go`
- **Purpose:** Validates `--tls-details` behavior across TLS versions and PQC/non-PQC groups for multiple transports.
- **Key symbols/config:** `tlsSuite`, four test servers (`default`, `tls12`, `nonPQC`, `pqc`), expected matrix of regex outcomes.
- **Dependencies:** `httptest` TLS servers, generated cert material, OCI layout writer.
- **Integration role:** Cross-transport TLS negotiation regression matrix (`docker-daemon`, `docker://`, `oci:`, `atomic:`).
- **Risks:** Crypto stack/version changes can alter handshake error text.
- **Study notes:** Uses HTTP 418 as successful post-handshake sentinel; clever separation of TLS negotiation from protocol correctness.

## `sources/virtualization-containers/skopeo/integration/user_agent_test.go`
- **Purpose:** Confirms User-Agent formatting and custom prefix behavior.
- **Key symbols/config:** `mockRegistryHandler`, table tests for default/custom/prefix-with-spaces.
- **Dependencies:** `httptest` mock Docker V2 endpoints, `inspect --raw`.
- **Integration role:** Guards externally visible request identity string contract.
- **Risks:** Assumes at least one request path includes target UA; multiple requests may include different UAs.
- **Study notes:** Minimal in-proc registry simulation is sufficient because only header capture matters.

## `sources/virtualization-containers/skopeo/integration/utils_test.go`
- **Purpose:** Shared integration test utilities: command runners, assertion helpers, fixture templating, port polling, manifest/layer normalization.
- **Key symbols/config:** `skopeoBinary` env override, `assertSkopeoSucceeds/Fails`, `fileFromFixture`, `decompressDir`, `verifyManifestMIMEType`, `findFingerprint`.
- **Dependencies:** shell binaries via `exec`, `go-digest`, `manifest` package.
- **Integration role:** Core test harness used across almost all integration suites.
- **Risks:** Utility bugs can invalidate many tests; verbose async logging can obscure failures.
- **Study notes:** `decompressDir` intentionally reimplements behavior “dumbly” to avoid sharing production code paths under test.

