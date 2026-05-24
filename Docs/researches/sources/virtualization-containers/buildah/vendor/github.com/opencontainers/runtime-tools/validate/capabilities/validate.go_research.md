# Research: sources/virtualization-containers/buildah/vendor/github.com/opencontainers/runtime-tools/validate/capabilities/validate.go

Source group: `group-027802-d60a8cacd92a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/runtime-tools/validate/capabilities/lastcap.go`

- **Purpose**
  - Provides `LastCap()` as a compatibility wrapper around `github.com/moby/sys/capability.LastCap()`.
  - Exists mainly for legacy callers in this vendored `runtime-tools` validation package.

- **Important symbols / behavior**
  - `func LastCap() capability.Cap`
    - Calls `capability.LastCap()`.
    - On error, returns `-1` (sentinel invalid capability value).
    - Marked deprecated in comment, directing users to `capability.LastCap` directly.

- **Dependencies**
  - `github.com/moby/sys/capability` for `Cap` type and `LastCap()`.

- **Integration role**
  - Transitional API surface inside OCI runtime-tools validation code; helps older code keep compiling while upstream capability logic lives in moby/sys.

- **Risks / edge cases**
  - Error is swallowed; callers only get `-1`, no diagnostic context.
  - Returning `-1` relies on callers treating negative `Cap` as invalid; misuse could hide host capability detection failures.
  - Deprecation indicates potential future removal/change in call paths.

- **Study notes**
  - Track call sites using this wrapper and prefer migrating them to `capability.LastCap()` with explicit error handling.

---

## `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/runtime-tools/validate/capabilities/validate.go`

- **Purpose**
  - Validates Linux capability strings (`CAP_*`) and optionally verifies host support.

- **Important symbols / configuration**
  - `func CapValid(c string, hostSpecific bool) error`
    - Enforces `CAP_` prefix.
    - Checks membership in `knownCaps()` (from `capability.ListKnown()`).
    - If `hostSpecific=true`, also checks membership in `supportedCaps()` (from `capability.ListSupported()`).
  - `func capSet(list []capability.Cap) map[string]struct{}`
    - Normalizes capabilities to uppercase `CAP_<name>` for fast lookup.
  - `var knownCaps = sync.OnceValue(...)`
    - Lazily computes/caches known capabilities exactly once.
  - `var supportedCaps = sync.OnceValue(...)`
    - Lazily computes/caches host-supported capabilities exactly once.

- **Dependencies**
  - Stdlib: `fmt`, `strings`, `sync`.
  - External: `github.com/moby/sys/capability` (`ListKnown`, `ListSupported`, `Cap.String`).

- **Integration role**
  - Core validation helper likely used when checking OCI/container runtime specs (capability sets in config JSON) during static and host-aware validation paths.

- **Risks / edge cases**
  - `supportedCaps` ignores error from `capability.ListSupported()` (`list, _ := ...`); failure degrades to empty/partial set semantics without explicit signal.
  - Cached once-per-process values mean no refresh if host capability view changes after initialization.
  - Strict `CAP_` + uppercase normalization expectation may reject alternate formatting even if semantically equivalent.
  - Uses `sync.OnceValue` (newer Go runtime feature); vendoring into older toolchains would be incompatible.

- **Study notes**
  - Review upstream `moby/sys/capability` error conditions for `ListSupported()` to assess false-negative host checks.
  - Confirm all callers choose `hostSpecific` intentionally (portable spec validation vs. node-specific admission).

