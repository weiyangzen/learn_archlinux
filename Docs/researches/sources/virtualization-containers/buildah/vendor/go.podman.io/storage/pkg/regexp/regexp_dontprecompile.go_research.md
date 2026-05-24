# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/regexp/regexp_dontprecompile.go

Source group: `group-028049-1969ac3d6d06`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/regexp/regexp.go`

**Purpose**
- Implements a lazy-compiling wrapper around Go’s `regexp.Regexp` for global/static regex definitions.
- Shifts compile cost from process startup to first actual regex use (unless precompile build tag is enabled).

**Important symbols / configuration**
- `type Regexp struct { *regexpStruct }`: exported wrapper embedding internal implementation.
- `type regexpStruct`: stores:
  - `once sync.Once` for thread-safe one-time compile,
  - `regexp *regexp.Regexp` compiled object,
  - `val string` source pattern,
  - `_ noCopy` guard for `go vet -copylocks`.
- `Delayed(val string) Regexp`: constructor; optionally precompiles based on `precompile`.
- `compile()`: no-op if `precompile==true`; otherwise `once.Do(MustCompile(...))`.
- Full forwarding surface mirrors standard `*regexp.Regexp` methods (`Find*`, `Match*`, `Replace*`, `Split`, etc.), each calling `compile()` first.
- `noCopy` with `Lock/Unlock` no-ops: static-analysis hint to prevent accidental copying after use.

**Dependencies**
- Standard library only: `regexp`, `sync`, `io`.
- Build-time dependency on package constant `precompile` from tag-specific files.

**Integration role**
- Likely used for package-level regex vars in storage/buildah/podman vendored code where startup latency matters.
- API parity with `regexp.Regexp` minimizes migration cost: callers can use wrapper mostly transparently.

**Risks / caveats**
- Uses `regexp.MustCompile`: invalid patterns still panic, but panic occurs at first call (lazy mode) rather than startup; failure timing changes operational behavior.
- Copying `Regexp`/`regexpStruct` after first use can break `sync.Once` assumptions; `noCopy` only warns via vet, not runtime enforcement.
- Small per-call overhead from `compile()` check (usually negligible).
- `Longest()` mutates regexp matching mode; first-call compile sequencing could matter in races if callers expect specific initialization order.

**Study notes**
- This is a startup-optimization pattern toggled by build tags, not a custom regex engine.
- Good candidate to inspect call sites for global vars initialized with `Delayed(...)` to quantify startup-vs-first-hit tradeoff.
- Verify whether any consumers depend on eager panic behavior of invalid regex patterns.

---

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/regexp/regexp_dontprecompile.go`

**Purpose**
- Build-tag variant for default/non-`regexp_precompile` builds.

**Important symbols / configuration**
- `//go:build !regexp_precompile`
- `const precompile = false`

**Dependencies**
- No imports; only compile-time constant definition.

**Integration role**
- Drives lazy behavior in `Delayed()` and `compile()` from `regexp.go`.
- Default path unless build explicitly enables `regexp_precompile`.

**Risks / caveats**
- Defers regex validation/panic to runtime first-use points, which may surface errors later and less predictably.

**Study notes**
- Confirms lazy compile is the baseline behavior for this vendored package.

---

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/regexp/regexp_precompile.go`

**Purpose**
- Build-tag variant enabling eager regex compilation.

**Important symbols / configuration**
- `//go:build regexp_precompile`
- `const precompile = true`

**Dependencies**
- No imports; compile-time switch only.

**Integration role**
- Causes `Delayed()` to compile immediately and `compile()` to become a no-op.
- Useful for builds preferring early failure and predictable runtime latency at first use.

**Risks / caveats**
- Increases startup/init work, potentially regressing cold-start performance.
- Panics from invalid regex move back to initialization-time behavior.

**Study notes**
- This file and `regexp_dontprecompile.go` form a clean two-mode policy switch via Go build tags.

