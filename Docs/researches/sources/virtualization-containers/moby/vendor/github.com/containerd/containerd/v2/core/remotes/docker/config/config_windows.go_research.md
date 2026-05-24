# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/remotes/docker/config/config_windows.go

Source group: `group-033157-d7c1e50fb5f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config_unix.go` (non-Windows)

**Purpose**
- Unix-specific helpers for registry host directory lookup and TLS root CA pool initialization.

**Important symbols / configuration**
- `hostPaths(root, host) []string`
  - Builds candidate directories in priority order:
    1. `root/<hostDirectory(host)>` when transformed form differs.
    2. `root/<host>`
    3. `root/_default`
- `rootSystemPool()`
  - Returns `x509.SystemCertPool()` (system trust store).

**Dependencies**
- `crypto/x509` for CA pool.
- `path/filepath` for portable path joining.
- Relies on shared `hostDirectory()` from `hosts.go`.

**Integration role**
- Used by `HostDirFromRoot`/TLS setup path in `hosts.go` to find per-registry config and extend trust roots with system CAs.

**Risks**
- Trust behavior depends on host OS/system cert store correctness.
- Directory resolution priority may surprise operators if both transformed and raw host dirs exist.

**Study notes**
- Compare with Windows file for colon handling and CA pool behavior differences; this is key to cross-platform registry auth/TLS behavior.

---

### `config_windows.go` (Windows)

**Purpose**
- Windows-specific variants of host path resolution and root CA pool behavior.

**Important symbols / configuration**
- `hostPaths(root, host) []string`
  - Same lookup order as Unix, but strips `:` from directory names via `strings.ReplaceAll(..., ":", "")`.
- `rootSystemPool()`
  - Returns `x509.NewCertPool(), nil` (empty pool), not system pool.

**Dependencies**
- `crypto/x509`, `path/filepath`, `strings`.
- Uses shared `hostDirectory()` contract from `hosts.go`.

**Integration role**
- Adapts registry config directory naming to Windows path constraints and controls TLS root initialization semantics used by `updateTLSConfigFromHost`.

**Risks**
- Empty pool means behavior differs from Unix when custom `ca` certs are provided: only explicitly appended certs are trusted (no inherited system roots in this code path).
- Colon stripping may cause edge-case collisions in host directory names.

**Study notes**
- This file is central for explaining platform-specific TLS trust discrepancies during registry access debugging.

---

### `hosts.go`

**Purpose**
- Core Docker/OCI registry host configuration loader and builder for containerd resolver clients.
- Converts host directory/TOML/cert-file config into runtime `[]docker.RegistryHost` with HTTP client, TLS, auth, headers, and capabilities.

**Important symbols / configuration**
- Types:
  - `hostConfig`: internal normalized host settings (scheme/host/path/caps/TLS/header/dial timeout).
  - `HostOptions`: external inputs (`HostDir`, `Credentials`, `DefaultTLS`, `DefaultScheme`, `UpdateClient`, `AuthorizerOpts`).
  - `hostFileConfig`: TOML schema (`capabilities`, `ca`, `client`, `skip_verify`, `header`, `override_path`, `dial_timeout`).
- Main entrypoint:
  - `ConfigureHosts(ctx, options) docker.RegistryHosts`
    - Loads host config dir (`HostDir`), defaults unresolved hosts, applies docker.io special case and localhost heuristics.
    - Creates default HTTP client + authorizer, then per-host clones transport/client if TLS/header/timeout overrides exist.
    - Supports HTTP→HTTPS-first fallback using `docker.NewHTTPFallback` when TLS is configured but scheme is `http` on non-80 ports.
- TLS handling:
  - `updateTLSConfigFromHost`: applies `skip_verify`, CA bundle files, and client cert/key pairs.
- Host-dir and parsing:
  - `HostDirFromRoot`, `hostDirectory`, `hostPaths` (OS-specific companion files).
  - `loadHostDir`: prefers `hosts.toml`, falls back to Docker-style cert file discovery.
  - `parseHostsFile`, `parseHostConfig`, `getSortedHosts`, `makeStringSlice`, `makeAbsPath`.
  - `loadCertFiles`: `.crt` as CA, `.cert` (+ optional `.key`) as client creds.

**Dependencies**
- Stdlib: `context`, `crypto/tls`, `net/http`, `net/url`, `net`, `os`, `path/filepath`, `time`, `strings`.
- External:
  - `github.com/containerd/containerd/v2/core/remotes/docker` (transport/authorizer/host capability primitives).
  - `github.com/containerd/errdefs` (not-found semantics).
  - `github.com/containerd/log` (debug/info/error).
  - `github.com/pelletier/go-toml/v2` and `unstable` parser (decode + preserve host table order).

**Integration role**
- This is the resolver-config bridge between filesystem/operator config and live registry communication behavior across pull/push/resolve/referrers.
- Influences auth flow, TLS verification model, endpoint selection, timeout behavior, and request headers.

**Risks**
- Security:
  - `skip_verify` and localhost auto-skip logic can weaken TLS validation.
  - Misconfigured CA/client cert files produce runtime failures.
- Behavior complexity:
  - HTTPS fallback wrapping for nominal `http` hosts may confuse troubleshooting.
  - TOML type flexibility (`interface{}` fields) increases parse-time error surface.
- Compatibility:
  - `OverridePath` and `/v2` path normalization are critical for non-compliant registries; wrong settings break API routing.
- Operational:
  - If `hosts.toml` parse fails, silent fallback to cert-file mode changes semantics unexpectedly (logged, but still fallback).

**Study notes**
- Highest-value paths to trace: `ConfigureHosts` (defaulting + per-host client clone), `parseHostConfig` (TOML normalization), `updateTLSConfigFromHost` (trust/auth materialization).
- For incident analysis, inspect: selected host dir, resulting scheme/host/path, whether fallback transport was installed, and effective TLS roots/certs.

