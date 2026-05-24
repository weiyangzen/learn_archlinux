# Research: sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/regexp/regexp_dontprecompile.go

Source group: `group-035778-9d600e248b11`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/regexp/regexp.go`

**Purpose**
- Provides a lazy-compiling wrapper around Go `regexp.MustCompile` for global regex variables.
- Shifts compile cost from process startup to first actual use (unless precompile build tag is enabled).

**Important symbols / configuration**
- `type Regexp struct { *regexpStruct }`: exported wrapper with promoted methods.
- `type regexpStruct`: holds `sync.Once`, compiled `*regexp.Regexp`, and source pattern `val`.
- `Delayed(val string) Regexp`: constructor; compiles immediately only when `precompile == true`.
- `compile()`: one-time lazy compile path using `once.Do`.
- `noCopy`: vet hint type to catch accidental copying of lock-containing structs.
- Full method forwarding layer mirrors most `*regexp.Regexp` API and ensures `compile()` before use.

**Dependencies**
- Standard library only: `regexp`, `sync`, `io`.
- Compile behavior depends on package-level constant `precompile` from build-tag-selected files.

**Integration role**
- Intended for package-level/global regex declarations in `go.podman.io/storage` code.
- Keeps call sites regex-compatible while avoiding eager initialization in hot startup paths.
- As vendored code under Podman storage, this is infrastructure utility used indirectly by higher-level parsing/matching logic.

**Risks / caveats**
- Invalid patterns still panic (`MustCompile`), but panic may be deferred to first runtime use instead of startup.
- Zero-value `Regexp` (without `Delayed`) is unsafe and can nil-deref on method call.
- `Longest()` preserves underlying `regexp.Regexp` semantics; concurrent use caveats of stdlib still apply.
- Large forwarding surface can drift from upstream stdlib API over time (maintenance risk).

**Study notes**
- Build-tag switch is the key performance toggle: runtime-lazy vs startup-eager.
- `sync.Once` guarantees thread-safe one-time compilation under concurrent first access.
- `noCopy` is static-analysis guidance, not runtime enforcement.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/regexp/regexp_dontprecompile.go`

**Purpose**
- Default build variant (`//go:build !regexp_precompile`) sets lazy behavior.

**Important symbols / configuration**
- `const precompile = false`.

**Dependencies**
- No imports; selected by Go build tags.

**Integration role**
- Governs `Delayed()` and `compile()` path in `regexp.go` so regexes compile on first method call.

**Risks / caveats**
- First-use latency and deferred panic timing for invalid regex patterns.

**Study notes**
- This is the likely default in normal builds unless `-tags regexp_precompile` is explicitly set.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/regexp/regexp_precompile.go`

**Purpose**
- Alternate build variant (`//go:build regexp_precompile`) enabling eager compilation.

**Important symbols / configuration**
- `const precompile = true`.

**Dependencies**
- No imports; enabled only via build tag.

**Integration role**
- Causes `Delayed()` to compile immediately and makes `compile()` a no-op.

**Risks / caveats**
- Higher startup/init cost, but avoids first-use latency and shifts invalid-pattern panics earlier.

**Study notes**
- Useful for environments preferring deterministic startup validation over deferred cost.

