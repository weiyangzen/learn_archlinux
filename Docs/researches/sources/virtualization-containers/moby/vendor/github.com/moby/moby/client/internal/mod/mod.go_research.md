# Research: sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/internal/mod/mod.go

Source group: `group-033749-050c19e37af6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/internal/mod/mod.go`

### Purpose
Provides a lightweight, display-oriented module version extractor for the Moby client, using `runtime/debug.BuildInfo` and avoiding a dependency on `golang.org/x/mod`.

### Important symbols / configuration
- `Version(name string) string`: public entrypoint; reads build info once and returns best-effort normalized version for a module path.
- `readBuildInfo = sync.OnceValues(debug.ReadBuildInfo)`: caches `debug.ReadBuildInfo()` result for repeated lookups.
- `moduleVersion(name, bi)`: searches `bi.Main` then `bi.Deps`.
- `getVersion(name, dep)`: matches module path, handles replaced modules, filters empty/`(devel)`, normalizes output.
- `normalize(v)`: key formatter:
  - strips `+incompatible`
  - converts pseudo-versions into `base+revision` style
  - preserves other metadata
  - forces `+dirty` last
- `splitMetadata`, `splitPseudo`, `isTimestamp`, `parseSemVer`: helpers for pseudo-version parsing and patch rollback logic.

### Dependencies
- Standard library only: `fmt`, `runtime/debug`, `strconv`, `strings`, `sync`.
- Uses newer stdlib APIs (`sync.OnceValues`, `strings.SplitSeq`), implying a modern Go toolchain baseline.

### Integration role
- Intended for presentation (e.g., User-Agent/version strings), not semantic version comparison.
- Lives in client internals and mirrors daemon-side behavior (`mod.Version`) closely enough for UX consistency.

### Risks / edge cases
- Doc/code tension: top-level comment says replaced modules should return empty, but `getVersion` uses `dep.Replace.Version` when present.
- Pseudo-version support is intentionally pattern-based; unexpected/non-standard forms fall back to tagged behavior and may not normalize as intended.
- Semver downgrade logic only applies to strict `vX.Y.Z` core and only when patch > 0.
- Truncates revision to 12 chars; display-friendly but lossy by design.

### Study notes
- This module is explicitly “best effort,” optimized for stable display output rather than canonical module math.
- Normalization order matters: metadata split first, pseudo transform second, metadata re-append last (`+dirty` forced to tail).
- Good file to compare with daemon equivalent for drift detection over time (especially replacement handling semantics).

