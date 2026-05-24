# Research: sources/virtualization-containers/moby/client/internal/mod/mod_test.go

Source group: `group-032359-a893e95a07d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/client/internal/mod/mod.go`

**Purpose**
- Provides a lightweight module-version extractor from `runtime/debug.BuildInfo` for display use (for example User-Agent), avoiding dependency on `golang.org/x/mod`.

**Important symbols / behavior**
- `readBuildInfo = sync.OnceValues(debug.ReadBuildInfo)`: memoizes build-info read once.
- `Version(name string)`: public entrypoint; returns `""` when build info is unavailable.
- `moduleVersion(name, bi)`: resolves version from main module first, then dependencies.
- `getVersion(name, dep)`: matches module path, prefers `dep.Replace.Version` when present, drops empty/`(devel)`, normalizes output.
- `normalize(v)`: removes `+incompatible`, converts pseudo versions to `<base>+<rev>` (12-char rev), preserves other metadata, appends `+dirty` last.
- `splitPseudo(v)`: recognizes pseudo-version layouts and marks whether release pseudo patch rollback is needed.
- `parseSemVer(vX.Y.Z)`: strict numeric parse used for patch decrement in `(Z+1)-0.<ts>-<rev>` pseudo form.

**Dependencies**
- Standard library only: `runtime/debug`, `sync`, `strings`, `strconv`, `fmt`.

**Integration role**
- Client-side internal helper to produce stable, human-readable module version text consistent with daemon-side semantics.

**Risks / edge cases**
- Doc/implementation tension: comment says replaced modules should return empty when unusable, but code may still return `dep.Version` if `dep.Replace` exists without version.
- Pseudo parsing is intentionally pattern-based; unusual-but-valid future forms could bypass normalization.
- Strict semver parser only handles `vX.Y.Z`; non-core bases skip patch rollback.
- Uses `strings.SplitSeq`; this ties behavior to newer Go toolchains.

**Study notes**
- Good example of “display normalization” vs “semantic comparison.”
- The patch rollback logic mirrors Go pseudo-version semantics for release pseudo versions and is the key correctness detail.

---

### FILE: `sources/virtualization-containers/moby/client/internal/mod/mod_test.go`

**Purpose**
- Validates `moduleVersion` normalization and lookup logic across main-module, dependency, replacement, pseudo-version, and dirty/devel cases.

**Important symbols / coverage**
- Single table-driven test: `TestModuleVersion`.
- Uses `debug.ParseBuildInfo` with synthetic build-info text to simulate realistic module metadata.
- Covers:
  - main module `(devel)` -> empty
  - tagged main module
  - pseudo main module -> base+rev
  - pseudo + `+dirty`
  - missing target dep -> empty
  - dependency tagged version
  - dependency replaced version
  - dependency pseudo rollback (`v0.10.7-0...` -> `v0.10.6+<rev>`)

**Dependencies**
- Standard library: `testing`, `runtime/debug`.

**Integration role**
- Regression guard for display-version formatting; protects user-facing version strings and daemon/client consistency assumptions.

**Risks / gaps**
- No direct tests for:
  - `+incompatible` stripping
  - preservation of extra metadata (`+meta`)
  - replace-without-version behavior
  - revision truncation (>12 chars)
  - unsupported/invalid pseudo formats fallback
- Tests call `moduleVersion` directly, not `Version`; `sync.OnceValues`/`debug.ReadBuildInfo` path is not exercised.

**Study notes**
- Build-info text fixtures are compact and high-signal; useful pattern for testing module parsing without runtime environment coupling.

