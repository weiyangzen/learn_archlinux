# Research: sources/virtualization-containers/podman/vendor/github.com/opencontainers/runtime-tools/validate/capabilities/validate.go

Source group: `group-035431-0b272bbdfb7a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/opencontainers/runtime-tools/validate/capabilities/lastcap.go`

- **Purpose**: Thin compatibility wrapper around `github.com/moby/sys/capability.LastCap()`, exposing the last Linux capability index from this vendored `capabilities` package.
- **Important symbols/config**:
  - `LastCap() capability.Cap`: calls `capability.LastCap()`.
  - On error, returns `-1` (sentinel invalid capability value).
  - Marked deprecated in doc comment; directs callers to use `moby/sys/capability.LastCap` directly.
- **Dependencies**:
  - `github.com/moby/sys/capability` for capability type and host capability query.
- **Integration role**:
  - Backward-compat API shim for older runtime-tools call sites that still import this package.
  - Keeps older validators compiling while upstream dependency API is used underneath.
- **Risks / caveats**:
  - Error is swallowed; callers only see `-1`, losing diagnostics.
  - Sentinel `-1` requires downstream checks; misuse can mask capability-detection failures.
  - Deprecation indicates future removal risk for consumers relying on this wrapper.
- **Study notes**:
  - If auditing behavior, track where `LastCap()` return is compared/validated.
  - Prefer migrating call sites to `capability.LastCap()` to preserve full error handling.

---

### FILE: `sources/virtualization-containers/podman/vendor/github.com/opencontainers/runtime-tools/validate/capabilities/validate.go`

- **Purpose**: Validate capability names (`CAP_*`) against known Linux capabilities, and optionally against capabilities supported by the current host kernel.
- **Important symbols/config**:
  - `CapValid(c string, hostSpecific bool) error`:
    - Enforces `CAP_` prefix.
    - Checks membership in `knownCaps()`.
    - If `hostSpecific == true`, also checks `supportedCaps()`.
  - `capSet(list []capability.Cap) map[string]struct{}`:
    - Normalizes `capability.Cap` values to uppercase `CAP_<NAME>` keys.
  - `knownCaps` and `supportedCaps`:
    - `sync.OnceValue` memoized maps.
    - `knownCaps` from `capability.ListKnown()`.
    - `supportedCaps` from `capability.ListSupported()` (error ignored).
- **Dependencies**:
  - Stdlib: `fmt`, `strings`, `sync`.
  - External: `github.com/moby/sys/capability`.
- **Integration role**:
  - Used by OCI/runtime validation paths to reject malformed/unsupported capability entries in configs/specs.
  - Distinguishes schema-level validity (`known`) from runtime host compatibility (`supported`).
- **Risks / caveats**:
  - `ListSupported()` error is ignored; failures may degrade to empty/partial support map without explicit signal.
  - `sync.OnceValue` caches first computed result for process lifetime; runtime capability changes after startup will not be reflected.
  - Strict `CAP_` + uppercase-normalized comparison may reject unexpected formatting from callers.
- **Study notes**:
  - Check `moby/sys/capability` semantics for `String()`, `ListKnown`, and `ListSupported` to confirm normalization assumptions.
  - Review callers’ use of `hostSpecific`; portability checks should usually pass `false`, deployment-time checks `true`.


