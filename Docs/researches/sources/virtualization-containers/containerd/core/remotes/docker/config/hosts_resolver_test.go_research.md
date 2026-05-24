# Research: sources/virtualization-containers/containerd/core/remotes/docker/config/hosts_resolver_test.go

Source group: `group-028402-9b9eb7ecfdfe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/core/remotes/docker/config/config_unix.go`
- **Purpose**: Unix-specific host-directory lookup order for registry host configs/certs.
- **Important symbols/config**:
  - `hostPaths(root, host)` builds candidate directories in priority order:
    1. `root/hostDirectory(host)` (only if transformed form differs),
    2. `root/host`,
    3. `root/_default`.
- **Dependencies**: `filepath.Join`, `hostDirectory` (defined in `hosts.go`).
- **Integration role**: Used by `HostDirFromRoot` to locate per-registry config directories and fallback defaults.
- **Risks**:
  - Path precedence is behavior-critical; changing order can silently alter which registry config is selected.
- **Study notes**:
  - `hostDirectory` converts `:port` into `_port_`; this file ensures both transformed and raw names are checked on Unix.

### `sources/virtualization-containers/containerd/core/remotes/docker/config/config_windows.go`
- **Purpose**: Windows-specific variant of host-directory candidate generation.
- **Important symbols/config**:
  - `hostPaths(root, host)` mirrors Unix logic but strips `:` via `strings.ReplaceAll(..., ":", "")` before `filepath.Join`.
- **Dependencies**: `filepath`, `strings`, `hostDirectory`.
- **Integration role**: Prevents invalid/problematic Windows path names while preserving registry host fallback behavior.
- **Risks**:
  - Colon removal can cause naming collisions between different host representations.
- **Study notes**:
  - Windows behavior differs from Unix beyond separators: it normalizes away colons on both transformed and raw host directory candidates.

### `sources/virtualization-containers/containerd/core/remotes/docker/config/docker_fuzzer_test.go`
- **Purpose**: Fuzz target for robustness of `parseHostsFile`.
- **Important symbols/config**:
  - `FuzzParseHostsFile`: creates random files in temp dir (`CreateFiles`), gets random bytes (`GetBytes`), calls `parseHostsFile(dir, b)`.
- **Dependencies**: Go fuzzing (`testing.F`), `github.com/AdaLogics/go-fuzz-headers`.
- **Integration role**: Guards parser against panics/crashes with malformed TOML and random filesystem states.
- **Risks**:
  - Ignores returned errors intentionally; catches crash-class issues, not semantic correctness.
- **Study notes**:
  - Coverage emphasis is parser safety + path handling under adversarial inputs.

### `sources/virtualization-containers/containerd/core/remotes/docker/config/hosts.go`
- **Purpose**: Core registry host configuration pipeline for containerd Docker resolver (hosts.toml + cert directory fallback + defaults).
- **Important symbols/config**:
  - `HostOptions`: extension points (`HostDir`, `Credentials`, `DefaultTLS`, `DefaultScheme`, `UpdateClient`, `AuthorizerOpts`).
  - `ConfigureHosts(ctx, options) docker.RegistryHosts`: builds runtime `[]docker.RegistryHost` with TLS, auth, headers, timeouts, and fallback transport behavior.
  - `parseHostsFile` / `parseHostConfig`: decode TOML into internal `hostConfig`, including `capabilities`, `ca`, `client`, `skip_verify`, `header`, `override_path`, `dial_timeout`.
  - `getSortedHosts`: preserves TOML host-table order using `toml/v2/unstable` parser.
  - `HostDirFromRoot` + `hostPaths` + `hostDirectory`: resolve registry directory by host naming conventions.
  - `loadHostDir` / `loadCertFiles`: prefer `hosts.toml`; fallback to Docker cert layout (`.crt`, `.cert`, `.key`).
  - `updateTLSConfigFromHost`: merges host-level TLS settings into transport.
- **Dependencies**:
  - Internal: `core/remotes/docker` (capabilities, resolver host model, transport/authorizer helpers), `errdefs`, `log`.
  - External: `pelletier/go-toml/v2` (+ unstable parser), stdlib networking/TLS/x509/http/url/time/fs.
- **Integration role**:
  - This is the adapter from disk config and defaults into resolver-ready host endpoints and auth clients.
  - Handles nuanced HTTP/HTTPS behavior (e.g., TLS-configured HTTP endpoints switched to HTTPS + `NewHTTPFallback`).
- **Risks**:
  - Security-sensitive knobs (`skip_verify`, custom CAs, client cert loading); misconfig can weaken trust model.
  - Fallback from bad `hosts.toml` to cert-file mode may mask config syntax issues while changing behavior.
  - Host ordering impacts mirror/server priority; wrong ordering can redirect pull traffic unexpectedly.
  - `OverridePath` and path normalization can break non-standard registries if misused.
- **Study notes**:
  - Default behavior is intentionally opinionated: Docker Hub remap to `registry-1.docker.io`, `/v2` path defaults, full capabilities default.
  - Explicit TLS on an `http` host is treated as ambiguous and converted to HTTPS-first with fallback, to avoid double-send/body-consumption issues.

### `sources/virtualization-containers/containerd/core/remotes/docker/config/hosts_resolver_test.go`
- **Purpose**: End-to-end resolver behavior tests around `hosts.toml` mirror/server selection, auth flow, and header propagation.
- **Important symbols/config**:
  - `TestResolverWithHostsDir` + `testResolverWithHostsDir`: matrix for mirror/server enabled states.
  - `runBasicTest`: executes real `docker.NewResolver(...).Resolve(...)` against test registries.
  - TLS test infra via `newTLSServer`, custom token challenge flow, atomic flags for which server handled traffic.
- **Dependencies**:
  - `net/http/httptest`, `crypto/x509`, OCI digest/spec packages, `testify/assert`, containerd `docker` resolver.
- **Integration role**:
  - Validates wiring between parsed host config and actual resolver request routing/auth header behavior.
  - Confirms per-host header overrides apply correctly to both registry and token endpoints.
- **Risks**:
  - Test copies helper types from another package (noted TODO); drift risk if upstream helper logic changes.
- **Study notes**:
  - Strongly verifies “no upstream hit when `server` configured,” mirror precedence, and header isolation between mirror/server entries.

### `sources/virtualization-containers/containerd/core/remotes/docker/config/hosts_test.go`
- **Purpose**: Unit-style validation of default host generation, TOML parsing semantics, cert-dir fallback, and HTTP fallback transport decisions.
- **Important symbols/config**:
  - `TestDefaultHosts`: baseline `docker.io -> https://registry-1.docker.io/v2`.
  - `TestParseHostFile`: large fixture covering capabilities, CA/client forms, override path, headers, dial timeout.
  - `TestLoadCertFiles`: Docker-compatible `.crt`/`.cert`/`.key` discovery via `loadHostDir`.
  - `TestHTTPFallback`: matrix validating scheme/fallback wrapper decisions for localhost/IP/domain + default scheme/TLS combos.
  - Comparators: `compareRegistryHost`, `compareHostConfig`; debug printer `printHostConfig`.
- **Dependencies**:
  - containerd log test context, stdlib `tls/http/time/path`, containerd `docker`.
- **Integration role**:
  - Locks down compatibility contracts for config parsing and resolver host construction decisions.
- **Risks**:
  - Tests intentionally do not compare full auth/TLS runtime objects in registry-host comparator; some regressions could escape if only those internals change.
- **Study notes**:
  - `allCaps` includes referrers by default, showing modern OCI behavior expectation.
  - HTTP fallback logic is heavily case-tested; this is a key behavior surface for mixed HTTP/TLS environments.

