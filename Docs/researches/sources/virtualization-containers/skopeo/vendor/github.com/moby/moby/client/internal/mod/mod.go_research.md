# Research: sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/internal/mod/mod.go

Source group: `group-037359-4511df9353da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/internal/mod/mod.go`

- **Purpose**
  - Provides a lightweight, vendorable module-version extractor from `runtime/debug.BuildInfo` without importing `golang.org/x/mod`.
  - Produces **display-oriented** version strings (not comparison-safe), mainly for things like client `User-Agent`.

- **Important symbols / behavior**
  - `Version(name string) string`
    - Entry point. Reads build info once via `readBuildInfo` and delegates to `moduleVersion`.
  - `readBuildInfo = sync.OnceValues(debug.ReadBuildInfo)`
    - Caches `debug.ReadBuildInfo()` result across calls.
  - `moduleVersion(name, bi)`
    - Checks `bi.Main`, then scans `bi.Deps` for matching module path.
  - `getVersion(name, dep)`
    - Validates module path match.
    - Prefers `dep.Replace.Version` when present.
    - Treats `""` and `"(devel)"` as unusable (returns empty).
    - Normalizes usable versions via `normalize`.
  - `normalize(v)`
    - Removes `+incompatible`.
    - Rewrites pseudo-versions to `<base>+<rev>[+meta...][+dirty]`.
    - Truncates revision hash to 12 chars.
    - Preserves other metadata and appends `+dirty` last.
  - `splitPseudo`, `isTimestamp`, `parseSemVer`
    - Detects supported pseudo-version shapes and handles patch rollback for `vX.Y.(Z+1)-0.<ts>-<rev>` style.

- **Dependencies**
  - Stdlib only: `fmt`, `runtime/debug`, `strconv`, `strings`, `sync`.
  - Uses newer Go features (`sync.OnceValues`, `strings.SplitSeq`, `for i := range len(s)`), so language/runtime version matters.

- **Integration role**
  - Internal helper in Moby client vendored under Skopeo tree; likely consumed where module version must be shown safely without pulling heavy semver/mod tooling.
  - Keeps dependency footprint minimal in client-side/internal paths.

- **Risks / edge cases**
  - Comment says replaced modules should yield empty string, but implementation may return `dep.Replace.Version` when present; behavior/comment mismatch risk.
  - Only strict `vX.Y.Z` parsed for patch rollback; unusual bases won’t be downgraded.
  - Pseudo-version parser intentionally supports select forms; other valid/novel forms may pass through as tagged-like.
  - Output is normalized for display only; misuse for ordering/comparison would be incorrect.

- **Study notes**
  - Read flow in this order: `Version` -> `moduleVersion` -> `getVersion` -> `normalize`.
  - Key normalization logic is split into metadata handling (`splitMetadata`) and pseudo parsing (`splitPseudo`), which makes test design straightforward:
    - tagged versions,
    - each pseudo form,
    - `+incompatible`, custom metadata, `+dirty`,
    - replaced module scenarios.

