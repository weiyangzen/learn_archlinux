# Research: sources/virtualization-containers/podman/test/registries-cached.conf

Source group: `group-034792-2eeb8f0de8e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/test/NEW-IMAGES`
- **Purpose:** Staging list of container images that must be pre-fetched in CI when VM base images lag behind test needs.
- **Important symbols/config:** One FQIN per line; currently only comments/documentation and no active image entries.
- **Dependencies:** CI image prefetch logic (external to this file) and the local CI registry workflow referenced in comments.
- **Integration role:** Acts as a temporary override list bridging test changes and VM image refresh cycles.
- **Risks:** If tests start using new images and this file is not updated, CI may fail due to missing images.
- **Study notes:** Treat as operational debt tracker; entries should be removed once baked into CI VM images.

### `sources/virtualization-containers/podman/test/README.md`
- **Purpose:** Canonical guide for Podman test utilities, integration tests (Ginkgo), and system tests (BATS).
- **Important symbols/config:** Core structs `PodmanTest`, `PodmanSession`, `PodmanTestIntegration`, `PodmanSessionIntegration`; make targets (`localunit`, `localintegration`, `remoteintegration`, `localsystem`); env vars such as `PODMAN_BINARY`, `OCI_RUNTIME`, `PODMAN_DB`, `FOCUS`, `FOCUS_FILE`, `TESTFLAGS`, `GINKGO_*`.
- **Dependencies:** Go/Ginkgo test stack, BATS, podman runtime dependencies, and assorted CLI tools (`coreutils`, `ncat`, `docker`, `systemd`, `jq`, etc.).
- **Integration role:** Developer/operator entry point for running and filtering test suites; documents expected runtime matrix (root/rootless, local/remote).
- **Risks:** Dependency drift or stale docs can cause false troubleshooting paths; focused tests (`FIt`) can accidentally mask broader regressions if committed.
- **Study notes:** This file defines test execution contracts and knobs; read before changing test harness behavior.

### `sources/virtualization-containers/podman/test/deny.json`
- **Purpose:** Minimal signature policy that rejects everything by default.
- **Important symbols/config:** `default: [{ "type": "reject" }]`.
- **Dependencies:** Consumed by container image policy/signature verification logic.
- **Integration role:** Negative-test fixture to validate failure paths when pulls are disallowed.
- **Risks:** If accidentally used outside intended tests, all image pulls/imports will fail.
- **Study notes:** Useful baseline for asserting policy enforcement and error messaging.

### `sources/virtualization-containers/podman/test/policy.json`
- **Purpose:** Test signature policy combining permissive default behavior with targeted deny/verify rules.
- **Important symbols/config:**  
  - Global default: `insecureAcceptAnything`.  
  - `docker.io/library/hello-world`: explicit `reject`.  
  - `registry.access.redhat.com`: `signedBy` with embedded `GPGKeys` (`keyData`).
- **Dependencies:** containers policy engine and GPG signature verification path.
- **Integration role:** Enables mixed-policy tests (allow-all baseline plus scoped rejection/signature checks).
- **Risks:** Permissive default can hide policy issues unless tests explicitly target strict paths; embedded key material can become outdated.
- **Study notes:** Key fixture for validating precedence/order of policy scopes under `transports.docker`.

### `sources/virtualization-containers/podman/test/redhat_sigstore.yaml`
- **Purpose:** Sigstore mapping for Red Hat registry signatures.
- **Important symbols/config:** `docker.registry.access.redhat.com.sigstore` URL.
- **Dependencies:** Sigstore-aware image verification flow.
- **Integration role:** Supports tests that need external sigstore metadata location for Red Hat content.
- **Risks:** External URL availability/content changes can make tests flaky if networked.
- **Study notes:** Pairs conceptually with `policy.json` signed-by behavior for trust-path testing.

### `sources/virtualization-containers/podman/test/registries-cached.conf`
- **Purpose:** Registry rewrite config for test environments using a local cached registry endpoint.
- **Important symbols/config:**  
  - `unqualified-search-registries` order-sensitive list.  
  - Rewrites: `docker.io` and `quay.io` to `127.0.0.1:60333` (`insecure=true`).  
  - `docker.io/library` to `127.0.0.1:60333/libpod`.  
  - Local insecure registry `localhost:5000`.  
  - Alias `podman-desktop-test123`.
- **Dependencies:** containers/image registries.conf parser and a running local mirror/cache service.
- **Integration role:** Makes CI/offline-ish tests deterministic and less exposed to public registry throttling/outages.
- **Risks:** Comment warns it must stay mirrored with `registries.conf`; drift can create local-vs-CI behavior differences.
- **Study notes:** `insecure=true` settings are test-only assumptions and should not leak into production config.

### `sources/virtualization-containers/podman/test/registries.conf`
- **Purpose:** Baseline registry mapping for developer test runs without local cache endpoint rewrites.
- **Important symbols/config:**  
  - `docker.io` -> `mirror.gcr.io`.  
  - `docker.io/library` -> `quay.io/libpod`.  
  - `localhost:5000` insecure test registry.  
  - Same alias `podman-desktop-test123`.
- **Dependencies:** Public mirror availability and registries.conf resolution logic.
- **Integration role:** Reduces Docker Hub rate-limit exposure in local/dev test execution while preserving expected image names.
- **Risks:** Must be kept in sync with `registries-cached.conf`; order changes may break tests per comment.
- **Study notes:** Together with the cached variant, this file encodes environment-specific registry indirection strategy for reproducible tests.

