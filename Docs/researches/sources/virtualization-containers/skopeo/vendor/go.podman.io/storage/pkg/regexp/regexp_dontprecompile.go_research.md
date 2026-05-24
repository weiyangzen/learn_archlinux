# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/regexp/regexp_dontprecompile.go

Source group: `group-037586-c5eff3a9b53e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [regexp.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/regexp/regexp.go)

- **Purpose**
  - Provides a lazy-compiling wrapper around Go’s `regexp.Regexp` for package-level/global regex values, so regex compilation can be deferred to first use instead of process startup.

- **Important symbols / configuration**
  - `type Regexp struct { *regexpStruct }`: public wrapper type.
  - `type regexpStruct`: internal state holder with:
    - `once sync.Once` for one-time lazy compilation.
    - `regexp *regexp.Regexp` compiled instance.
    - `val string` source pattern.
    - `_ noCopy` to make `go vet -copylocks` catch accidental post-use copies.
  - `Delayed(val string) Regexp`: constructor; compiles immediately only when `precompile == true`.
  - `compile()`: lazy path (`sync.Once` + `regexp.MustCompile`) unless precompiled.
  - Most methods of `regexp.Regexp` are mirrored and delegated after `compile()`.

- **Dependencies**
  - Standard library: `regexp`, `sync`, `io`.
  - Build-time constant `precompile` from companion files with build tags.

- **Integration role**
  - Drop-in-ish substitute where callers want global regex declarations without eager init cost.
  - Maintains familiar method surface so existing regexp call sites can switch with minimal changes.

- **Risks / caveats**
  - Uses `regexp.MustCompile`: invalid pattern panics, but panic timing shifts from init-time to first-use-time in lazy mode.
  - Zero-value/manual construction is unsafe (`regexp` pointer nil unless created via `Delayed`).
  - `noCopy` is advisory (`go vet`), not runtime enforcement.
  - Wrapper preserves underlying regexp behavior; state-mutating calls like `Longest()` keep original concurrency caveats.

- **Study notes**
  - Core design is startup-latency vs first-hit-latency tradeoff, selectable at build time.
  - Method-by-method delegation suggests compatibility priority over abstraction minimalism.

---

### [regexp_dontprecompile.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/regexp/regexp_dontprecompile.go)

- **Purpose**
  - Default build variant (`//go:build !regexp_precompile`) setting `precompile = false`.

- **Important symbols / configuration**
  - `const precompile = false`: enables lazy compilation path via `compile()` and `sync.Once`.

- **Dependencies**
  - No imports; tied to Go build tags.

- **Integration role**
  - Active unless build includes `regexp_precompile` tag.
  - Optimizes startup by deferring regex compilation.

- **Risks / caveats**
  - First access to each regex incurs compile cost.
  - Pattern errors surface later at runtime (first use), not necessarily during startup.

- **Study notes**
  - This is the likely default behavior for normal builds.

---

### [regexp_precompile.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/regexp/regexp_precompile.go)

- **Purpose**
  - Alternate build variant (`//go:build regexp_precompile`) setting `precompile = true`.

- **Important symbols / configuration**
  - `const precompile = true`: `Delayed()` compiles immediately; `compile()` becomes a no-op.

- **Dependencies**
  - No imports; selected purely by build tag.

- **Integration role**
  - Opt-in mode for environments preferring deterministic early compilation over deferred work.

- **Risks / caveats**
  - Reintroduces startup compilation overhead.
  - Invalid patterns panic during initialization/creation path rather than on first match use.

- **Study notes**
  - Build tag creates a clean, compile-time switch without runtime branching complexity beyond constant folding.

