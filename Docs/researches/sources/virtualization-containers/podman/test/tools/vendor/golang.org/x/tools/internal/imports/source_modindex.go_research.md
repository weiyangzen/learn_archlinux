# Research: sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/tools/internal/imports/source_modindex.go

Source group: `group-035088-fd3a38e7d953`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `fix.go`
- **Purpose:** Core goimports engine that computes `ImportFix` edits (add/delete/rename import specs) by analyzing AST references, existing imports, sibling files, stdlib symbols, and external package scans.
- **Important symbols/config:** `ImportFixType`, `ImportFix`, `pass` (state machine), `getFixesWithSource` (multi-pass pipeline), `Resolver` interface, `ProcessEnv`, `gopathResolver`, `symbolSearcher`, `CanUse`, `matchesPath`, `ImportPathToAssumedName`, `requiredGoEnvVars`, `MaxRelevance`.
- **Dependencies:** Heavy use of `go/ast`, `go/parser`, `go/token`, `astutil`, `gopathwalk`, `stdlib.PackageSymbols`, `gocommand`, and `Source` (`source.go`) for candidate resolution.
- **Integration role:** This is the decision core called by `imports.Process`/`FixImports`; it drives how import edits are chosen and ordered before formatting/sorting.
- **Risks:** Heuristic behavior can mis-rank candidates; mutable/lazy `ProcessEnv` can hold broken state; scan/cache behavior is intentionally eventually-consistent; some behavior depends on string/path heuristics and may be surprising in edge layouts (`vendor/internal`, nested modules, versioned import paths).
- **Study notes:** The staged algorithm matters: parse current file → include siblings/globals → stdlib candidates → real package names → external candidates; fixes for existing imports are sorted and applied before selected additions for stability.

## `imports.go`
- **Purpose:** Public formatting/fixing entrypoints (`Process`, `FixImports`, `ApplyFixes`) and source-fragment tolerant parse/format pipeline.
- **Important symbols/config:** `Options` (`LocalPrefix`, `FormatOnly`, parser/print flags), `parse`, `formatFile`, `matchSpace`, `addImportSpaces`.
- **Dependencies:** `go/parser`, `go/printer`, `go/format`, `astutil`, and internal fix/sort logic from `fix.go` + `sortimports.go`.
- **Integration role:** Top-level API layer: parse source, optionally run import fixer, then merge/sort imports and canonicalize output.
- **Risks:** Fragment parsing relies on parser error text matching (`"expected 'package'"`, `"expected declaration"`); spacing insertion scans import text heuristically; formatting can fail on malformed intermediate states.
- **Study notes:** `FormatOnly` cleanly bypasses import mutation; `formatFile` always merges + sorts imports, then runs `gofmt` for final canonical form.

## `mod.go`
- **Purpose:** Module-aware `Resolver` implementation (`ModuleResolver`) for import discovery/relevance in module and workspace modes (including vendoring).
- **Important symbols/config:** `newModuleResolver`, `initAllMods`, `scan`, `canonicalize`, `findPackage`, `findModuleByDir`, `dirIsNestedModule`, `modRelevance`, `ClearForNewScan`, `ClearModuleInfo`, `UpdateResolver`, `modCacheRegexp`.
- **Dependencies:** `gocommand` (`go list -m -json`, vendor detection), `gopathwalk`, `x/mod/module`, shared `DirInfoCache`.
- **Integration role:** Resolver backend selected by `ProcessEnv.GetResolver` when module/workspace mode is active; feeds candidate scans, package names, exports, and scoring to fix logic.
- **Risks:** Known startup/hang concerns are documented in-file; module graph/root inference is complex and partly heuristic; cache correctness assumes module cache immutability and current limited GOOS/GOARCH handling.
- **Study notes:** Root ordering is intentional for ranking/latency (mains, vendor/dep roots, then full mod cache); canonicalization reconciles filesystem-derived paths with module metadata and replace directives.

## `mod_cache.go`
- **Purpose:** Concurrency-safe incremental cache for per-directory package metadata used by resolvers/scanners.
- **Important symbols/config:** `directoryPackageInfo`, `directoryPackageStatus` (`directoryScanned`, `nameLoaded`, `exportsLoaded`), `DirInfoCache`, `ScanAndListen`, `CachePackageName`, `CacheExports`, `ScanModuleCache`.
- **Dependencies:** `gopathwalk`, `module.UnescapePath`, export loading via `loadExportsFromFiles`.
- **Integration role:** Shared state layer under module/gopath resolvers; enables reuse of scanned directories and lazily upgraded metadata.
- **Risks:** Cache assumes underlying files don’t change during lifetime; overwrite semantics in `Store` are flagged as TODO; listeners/callback concurrency is bounded but still requires careful client assumptions.
- **Study notes:** `ScanAndListen` supports streaming existing + new entries; module-cache scan path is specialized to avoid full resolver initialization.

## `sortimports.go`
- **Purpose:** Deterministic import block normalization: merge declarations, sort/group imports, deduplicate safe duplicates, and preserve/fix comment/position metadata.
- **Important symbols/config:** `sortImports`, `mergeImports`, `sortSpecs`, `byImportSpec`, `collapse`, `updateBasicLitPos`.
- **Dependencies:** AST/token manipulation plus `importGroup` policy from `fix.go`.
- **Integration role:** Formatting-stage cleanup called by `formatFile` after import fixes are applied.
- **Risks:** Uses `token.File.MergeLine` side effects (with guarded panic-avoidance logging); comment reassignment and positional rewrites are subtle and can regress if AST/token invariants change.
- **Study notes:** Dedup is conservative (won’t drop spec if older one carries comment); grouping respects local-prefix buckets and stable lexical ordering within group.

## `source.go`
- **Purpose:** Defines abstraction boundary for import candidate providers.
- **Important symbols/config:** Type aliases (`ImportPath`, `PackageName`, `Symbol`, `References`), DTOs (`Result`, `ImportInfo`, `PackageInfo`), `Source` interface (`LoadPackageNames`, `ResolveReferences`).
- **Dependencies:** `context` only; implemented by adapters in sibling files.
- **Integration role:** Decouples fix algorithm from concrete environment/resolver strategy.
- **Risks:** Alias types (not defined types) reduce type-safety at compile time; provider quality directly affects fix quality.
- **Study notes:** `ResolveReferences` contract is “best result per missing package identifier,” not exhaustive candidate enumeration.

## `source_env.go`
- **Purpose:** `Source` adapter that uses legacy `ProcessEnv` + `Resolver` scan/load APIs.
- **Important symbols/config:** `ProcessEnvSource`, `NewProcessEnvSource`, `LoadPackageNames`, `ResolveReferences`.
- **Dependencies:** `errgroup`, `gopathwalk`, plus fix-side helpers (`pkgIsCandidate`, `CanUse`, `symbolSearcher`, `distance`).
- **Integration role:** Default source path used by `getFixes` in `fix.go`.
- **Risks:** Candidate selection combines lexical filtering then symbol verification, so false negatives/positives can occur around unusual package naming/layout; result map iteration order is nondeterministic (acceptable for this API).
- **Study notes:** It intentionally defers expensive export loading until after distance-based candidate ranking via `symbolSearcher`.

## `source_modindex.go`
- **Purpose:** Alternative `Source` backed by `modindex` (module-cache index), currently noted as test-oriented.
- **Important symbols/config:** `IndexSource`, `NewIndexSource`, `ResolveReferences`, `getIndex` (15-minute refresh window).
- **Dependencies:** `golang.org/x/tools/internal/modindex`, `sync`, `time`.
- **Integration role:** Optional source strategy for fast module-cache lookups without full resolver scan.
- **Risks:** `LoadPackageNames` is effectively a no-op; index refresh is periodic (may be stale between refreshes); TODO notes uncertainty about production usage.
- **Study notes:** Aggregates candidates by import path and unions exported symbols seen in lookup results.

