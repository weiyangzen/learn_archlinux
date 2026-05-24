# Research: sources/virtualization-containers/moby/vendor/github.com/opencontainers/runtime-tools/validate/capabilities/validate.go

Source group: `group-033870-0e1d5f7863ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/opencontainers/runtime-tools/validate/capabilities/lastcap.go`

**Purpose**
- Provides a compatibility wrapper `LastCap()` in `capabilities` package to fetch the host’s highest Linux capability number.
- Marked deprecated in favor of `github.com/moby/sys/capability.LastCap`.

**Important symbols / configuration**
- `func LastCap() capability.Cap`
- Fallback behavior: returns `-1` on error from upstream `capability.LastCap()`.

**Dependencies**
- `github.com/moby/sys/capability` for capability type and host query.

**Integration role**
- Likely used by older validation paths expecting runtime-tools-local helper API.
- Shields callers from handling an error by collapsing error into sentinel return value.

**Risks**
- Silent error handling (`-1` without context) can hide root cause and make diagnostics weak.
- Deprecated wrapper may drift from upstream expectations if callers keep using it.
- Sentinel `-1` relies on callers correctly treating it as invalid.

**Study notes**
- Track call sites to confirm `-1` is always handled safely.
- Prefer migrating consumers to `capability.LastCap()` for explicit error propagation.


## `sources/virtualization-containers/moby/vendor/github.com/opencontainers/runtime-tools/validate/capabilities/validate.go`

**Purpose**
- Validates capability strings (OCI-style names like `CAP_NET_ADMIN`) and optionally host support.
- Separates “syntactically/known valid” vs “actually supported on this host”.

**Important symbols / configuration**
- `CapValid(c string, hostSpecific bool) error`
  - Enforces prefix `CAP_`.
  - Checks against `knownCaps()` map (from `capability.ListKnown()`).
  - If `hostSpecific == true`, also checks `supportedCaps()` (from `capability.ListSupported()`).
- `capSet(list []capability.Cap) map[string]struct{}`
  - Normalizes capability names to `CAP_` + uppercase.
- Cached single-init maps:
  - `knownCaps = sync.OnceValue(...)`
  - `supportedCaps = sync.OnceValue(...)`

**Dependencies**
- `github.com/moby/sys/capability` for known/supported capability discovery.
- `sync.OnceValue` for lazy thread-safe caching.
- `strings`, `fmt` for normalization and error messaging.

**Integration role**
- Validation utility used in config/runtime checks where capability lists are parsed and vetted.
- Host-specific mode enables environment-aware validation (important for portability/runtime admission).

**Risks**
- `supportedCaps()` ignores error from `capability.ListSupported()` (`list, _ := ...`), potentially yielding misleading “not supported” results when probing fails.
- Cache is process-lifetime; if host capability view changed during runtime, map won’t refresh (usually acceptable, but worth noting).
- Strict prefix/known-list check rejects nonstandard or future naming until upstream library updates.

**Study notes**
- If diagnostics quality matters, propagate/record errors from `ListSupported()`.
- Confirm expected behavior in cross-host tests: same config may pass known-cap checks but fail host-specific checks.
- Check Go/toolchain compatibility for `sync.OnceValue` in vendored context.

